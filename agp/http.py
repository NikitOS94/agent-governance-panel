"""A small, polite HTTP client shared by the collectors.

Features
--------
- per-host minimum interval between requests (rate limiting);
- retries with exponential backoff on 429/5xx and connection errors,
  honouring ``Retry-After`` when the server sends it;
- an on-disk cache of successful (HTTP 200) responses, so re-running a
  collection never re-downloads what is already stored;
- an optional robots.txt check for selected hosts (used for the archive
  itself, see :mod:`agp.wayback`).

The client wraps a ``requests.Session``-like object. Tests inject a fake
session and a no-op ``sleep`` so that nothing touches the network.
"""

from __future__ import annotations

import hashlib
import json
import logging
import time
import urllib.robotparser
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping
from urllib.parse import urlencode, urlsplit

import requests

from agp import __version__

log = logging.getLogger(__name__)

DEFAULT_USER_AGENT = (
    f"agent-governance-panel/{__version__} "
    "(academic research; +https://github.com/NikitOS94/agent-governance-panel)"
)
RETRY_STATUSES = frozenset({429, 500, 502, 503, 504})


class FetchError(RuntimeError):
    """Raised when a URL cannot be fetched after all retries."""


class DisallowedByRobots(RuntimeError):
    """Raised when a host's robots.txt disallows the requested URL."""


@dataclass
class Response:
    """Minimal response object returned by :class:`PoliteClient`."""

    url: str
    status_code: int
    content: bytes
    headers: dict[str, str] = field(default_factory=dict)
    from_cache: bool = False

    @property
    def text(self) -> str:
        charset = "utf-8"
        ctype = self.headers.get("Content-Type") or self.headers.get("content-type") or ""
        if "charset=" in ctype:
            charset = ctype.split("charset=", 1)[1].split(";")[0].strip() or "utf-8"
        try:
            return self.content.decode(charset, errors="replace")
        except LookupError:
            return self.content.decode("utf-8", errors="replace")

    def json(self) -> Any:
        return json.loads(self.text)

    @property
    def ok(self) -> bool:
        return 200 <= self.status_code < 300


def build_url(url: str, params: Mapping[str, Any] | None = None) -> str:
    """Return ``url`` with ``params`` appended in a stable (sorted) order."""
    if not params:
        return url
    items = sorted((k, v) for k, v in params.items() if v is not None)
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}{urlencode(items, doseq=True)}"


class DiskCache:
    """Content-addressed cache: one ``.body`` and one ``.json`` file per URL."""

    def __init__(self, root: str | Path):
        self.root = Path(root)

    def _paths(self, key: str) -> tuple[Path, Path]:
        digest = hashlib.sha256(key.encode("utf-8")).hexdigest()
        folder = self.root / digest[:2]
        return folder / f"{digest}.body", folder / f"{digest}.json"

    def get(self, key: str) -> Response | None:
        body, meta = self._paths(key)
        if not (body.exists() and meta.exists()):
            return None
        info = json.loads(meta.read_text("utf-8"))
        return Response(
            url=info["url"],
            status_code=info["status_code"],
            content=body.read_bytes(),
            headers=info.get("headers", {}),
            from_cache=True,
        )

    def put(self, key: str, response: Response) -> None:
        body, meta = self._paths(key)
        body.parent.mkdir(parents=True, exist_ok=True)
        body.write_bytes(response.content)
        meta.write_text(
            json.dumps(
                {
                    "url": response.url,
                    "status_code": response.status_code,
                    "headers": dict(response.headers),
                    "cached_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                },
                indent=2,
            ),
            "utf-8",
        )


class PoliteClient:
    """Rate-limited, retrying, caching HTTP GET client.

    Parameters
    ----------
    min_interval:
        Minimum seconds between two requests to the same host.
    max_retries:
        Number of retries after the first attempt.
    backoff:
        Base delay in seconds; attempt *i* waits ``backoff * 2**i``.
    cache_dir:
        Directory for the disk cache; ``None`` disables caching.
    robots_hosts:
        Hosts whose robots.txt is checked before every request.
    session, sleep, clock:
        Injection points for testing.
    """

    def __init__(
        self,
        *,
        user_agent: str = DEFAULT_USER_AGENT,
        min_interval: float = 1.5,
        max_retries: int = 4,
        backoff: float = 2.0,
        timeout: float = 30.0,
        cache_dir: str | Path | None = ".agp_cache",
        robots_hosts: Iterable[str] = (),
        extra_headers: Mapping[str, str] | None = None,
        session: Any | None = None,
        sleep: Callable[[float], None] = time.sleep,
        clock: Callable[[], float] = time.monotonic,
    ):
        self.user_agent = user_agent
        self.min_interval = min_interval
        self.max_retries = max_retries
        self.backoff = backoff
        self.timeout = timeout
        self.cache = DiskCache(cache_dir) if cache_dir else None
        self.robots_hosts = {h.lower() for h in robots_hosts}
        self.extra_headers = dict(extra_headers or {})
        self.session = session if session is not None else requests.Session()
        self._sleep = sleep
        self._clock = clock
        self._last_request: dict[str, float] = {}
        self._robots: dict[str, urllib.robotparser.RobotFileParser | None] = {}
        self.request_count = 0

    # -- politeness ---------------------------------------------------------
    def _wait_for_slot(self, host: str) -> None:
        last = self._last_request.get(host)
        if last is not None:
            elapsed = self._clock() - last
            if elapsed < self.min_interval:
                self._sleep(self.min_interval - elapsed)
        self._last_request[host] = self._clock()

    def _robots_for(self, scheme: str, host: str) -> urllib.robotparser.RobotFileParser | None:
        if host in self._robots:
            return self._robots[host]
        robots_url = f"{scheme}://{host}/robots.txt"
        parser: urllib.robotparser.RobotFileParser | None
        try:
            resp = self._raw_get(robots_url, headers={})
        except FetchError as exc:
            log.warning("could not read %s (%s); proceeding without it", robots_url, exc)
            parser = None
        else:
            if resp.status_code == 200:
                parser = urllib.robotparser.RobotFileParser()
                parser.parse(resp.text.splitlines())
            else:  # 4xx: no restrictions (RFC 9309, section 2.3.1.3)
                parser = None
        self._robots[host] = parser
        return parser

    def check_robots(self, url: str) -> None:
        parts = urlsplit(url)
        host = parts.netloc.lower()
        if host not in self.robots_hosts:
            return
        parser = self._robots_for(parts.scheme, host)
        if parser is not None and not parser.can_fetch(self.user_agent, url):
            raise DisallowedByRobots(
                f"{host}/robots.txt disallows {url} for this user agent; "
                "not fetching (see README, 'Ethics')."
            )

    # -- requests -----------------------------------------------------------
    def _raw_get(self, url: str, headers: Mapping[str, str]) -> Response:
        host = urlsplit(url).netloc.lower()
        all_headers = {"User-Agent": self.user_agent, **self.extra_headers, **headers}
        last_error: str = ""
        for attempt in range(self.max_retries + 1):
            self._wait_for_slot(host)
            self.request_count += 1
            try:
                raw = self.session.get(url, headers=all_headers, timeout=self.timeout)
            except (requests.ConnectionError, requests.Timeout) as exc:
                last_error = f"{type(exc).__name__}: {exc}"
                delay = self.backoff * (2**attempt)
            else:
                resp = Response(
                    url=url,
                    status_code=raw.status_code,
                    content=raw.content,
                    headers=dict(raw.headers or {}),
                )
                if resp.status_code not in RETRY_STATUSES:
                    return resp
                last_error = f"HTTP {resp.status_code}"
                delay = self.backoff * (2**attempt)
                retry_after = resp.headers.get("Retry-After") or resp.headers.get("retry-after")
                if retry_after and str(retry_after).strip().isdigit():
                    delay = max(delay, float(retry_after))
            if attempt < self.max_retries:
                log.info("retrying %s in %.1fs (%s)", url, delay, last_error)
                self._sleep(delay)
        raise FetchError(f"giving up on {url} after {self.max_retries + 1} attempts: {last_error}")

    def get(
        self,
        url: str,
        params: Mapping[str, Any] | None = None,
        *,
        headers: Mapping[str, str] | None = None,
        use_cache: bool = True,
    ) -> Response:
        """GET ``url`` (with ``params``), using the cache when possible."""
        full_url = build_url(url, params)
        if use_cache and self.cache is not None:
            cached = self.cache.get(full_url)
            if cached is not None:
                return cached
        self.check_robots(full_url)
        resp = self._raw_get(full_url, headers=headers or {})
        if use_cache and self.cache is not None and resp.status_code == 200:
            self.cache.put(full_url, resp)
        return resp
