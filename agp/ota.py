"""Retrieve historical versions of a service's terms from Open Terms Archive.

Open Terms Archive (OTA, https://opentermsarchive.org) tracks terms of
service for thousands of services and publishes every recorded *version*
(a cleaned Markdown rendering of the document) as a commit in a public Git
repository per collection.

Endpoints used
--------------
1. **Declarations** (which services and terms types a collection tracks)::

       GET https://api.github.com/repos/OpenTermsArchive/<collection>-declarations/contents/declarations
       GET https://raw.githubusercontent.com/OpenTermsArchive/<collection>-declarations/main/declarations/<Service>.json

2. **Version history of one document** (one commit per recorded change)::

       GET https://api.github.com/repos/OpenTermsArchive/<collection>-versions/commits
           ?path=<Service>/<Terms type>.md&since=<ISO>&until=<ISO>&per_page=100&page=<n>

3. **Version content at a commit**::

       GET https://raw.githubusercontent.com/OpenTermsArchive/<collection>-versions/<sha>/<Service>/<Terms type>.md

4. **Collection API** (optional; only if a collection exposes one, base URL
   supplied by the user, e.g. via ``--ota-api``)::

       GET <base>/services
       GET <base>/version/<Service>/<Terms type>/<ISO date>

``collection`` is the repository prefix, e.g. ``contrib`` (general services),
``pga`` or ``france``. Repository and path conventions follow the OTA engine
documentation; verify them against https://docs.opentermsarchive.org before a
large run, because collections are occasionally reorganised.

The GitHub REST API allows 60 unauthenticated requests per hour. Set the
environment variable ``GITHUB_TOKEN`` to raise the limit; the token is only
sent to ``api.github.com``.

Failure policy: every public function returns an empty result and logs a
warning when OTA is unreachable, the service is not tracked, or the rate
limit is hit. Collection never stops because one source failed.
"""

from __future__ import annotations

import logging
import os
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from typing import Iterable
from urllib.parse import quote

import pandas as pd

from agp.http import FetchError, PoliteClient

log = logging.getLogger(__name__)

GITHUB_API = "https://api.github.com"
GITHUB_RAW = "https://raw.githubusercontent.com"
ORG = "OpenTermsArchive"

DEFAULT_TERMS_TYPES = (
    "Terms of Service",
    "Developer Terms",
    "Community Guidelines",
    "Acceptable Use Policy",
    "Commercial Terms",
    "Seller Warranty",
)


class OTAUnavailable(RuntimeError):
    """Raised (internally) when OTA cannot be reached or rate-limits us."""


@dataclass(frozen=True)
class TermsVersion:
    service: str
    terms_type: str
    collection: str
    sha: str
    date: str  # ISO-8601 commit date = OTA's recorded fetch date
    message: str

    @property
    def path(self) -> str:
        return f"{self.service}/{self.terms_type}.md"

    @property
    def raw_url(self) -> str:
        return f"{GITHUB_RAW}/{ORG}/{self.collection}-versions/{self.sha}/{quote(self.path)}"


def ota_client(**kwargs) -> PoliteClient:
    """PoliteClient for GitHub; adds an Authorization header if GITHUB_TOKEN is set."""
    kwargs.setdefault("min_interval", 1.0)
    client = PoliteClient(**kwargs)
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        client.api_headers = {"Authorization": f"Bearer {token}"}  # type: ignore[attr-defined]
    return client


def _api_headers(client: PoliteClient) -> dict[str, str]:
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    headers.update(getattr(client, "api_headers", {}) or {})
    return headers


def _iso(value: str | date | datetime | None) -> str | None:
    if value is None:
        return None
    if isinstance(value, datetime):
        return value.strftime("%Y-%m-%dT%H:%M:%SZ")
    if isinstance(value, date):
        return f"{value.isoformat()}T00:00:00Z"
    text = str(value)
    return text if "T" in text else f"{text}T00:00:00Z"


def _get_json(client: PoliteClient, url: str, params=None, *, api: bool = True, use_cache: bool = True):
    try:
        resp = client.get(url, params, headers=_api_headers(client) if api else None, use_cache=use_cache)
    except FetchError as exc:
        raise OTAUnavailable(str(exc)) from exc
    if resp.status_code == 404:
        return None
    if resp.status_code in (401, 403):
        raise OTAUnavailable(
            f"HTTP {resp.status_code} from {url} (rate limit or access denied; set GITHUB_TOKEN)"
        )
    if resp.status_code != 200:
        raise OTAUnavailable(f"HTTP {resp.status_code} from {url}")
    return resp.json()


def list_services(collection: str = "contrib", *, client: PoliteClient | None = None) -> list[str]:
    """Names of services declared in ``<collection>-declarations``."""
    client = client or ota_client()
    url = f"{GITHUB_API}/repos/{ORG}/{collection}-declarations/contents/declarations"
    try:
        items = _get_json(client, url) or []
    except OTAUnavailable as exc:
        log.warning("OTA declarations unavailable: %s", exc)
        return []
    names = []
    for item in items:
        name = item.get("name", "")
        if name.endswith(".json") and ".history" not in name and ".filters" not in name:
            names.append(name[: -len(".json")])
    return sorted(names)


def get_declaration(service: str, collection: str = "contrib", *, client: PoliteClient | None = None) -> dict:
    """The service's declaration (terms types tracked and their source URLs)."""
    client = client or ota_client()
    url = f"{GITHUB_RAW}/{ORG}/{collection}-declarations/main/declarations/{quote(service)}.json"
    try:
        return _get_json(client, url, api=False) or {}
    except OTAUnavailable as exc:
        log.warning("OTA declaration for %s unavailable: %s", service, exc)
        return {}


def list_versions(
    service: str,
    terms_type: str = "Terms of Service",
    collection: str = "contrib",
    since: str | date | None = None,
    until: str | date | None = None,
    *,
    client: PoliteClient | None = None,
    max_pages: int = 20,
) -> list[TermsVersion]:
    """All recorded versions of one document, oldest first (empty on failure)."""
    client = client or ota_client()
    url = f"{GITHUB_API}/repos/{ORG}/{collection}-versions/commits"
    versions: list[TermsVersion] = []
    for page in range(1, max_pages + 1):
        params = {
            "path": f"{service}/{terms_type}.md",
            "since": _iso(since),
            "until": _iso(until),
            "per_page": 100,
            "page": page,
        }
        try:
            # Commit lists change over time: do not serve them from cache.
            batch = _get_json(client, url, params, use_cache=False)
        except OTAUnavailable as exc:
            log.warning("OTA versions unavailable for %s / %s: %s", service, terms_type, exc)
            return []
        if not batch:
            break
        for c in batch:
            commit = c.get("commit", {})
            when = (commit.get("committer") or {}).get("date") or (commit.get("author") or {}).get("date", "")
            versions.append(
                TermsVersion(service, terms_type, collection, c["sha"], when, commit.get("message", "").strip())
            )
        if len(batch) < 100:
            break
    return sorted(versions, key=lambda v: v.date)


def fetch_version_text(version: TermsVersion, *, client: PoliteClient | None = None) -> str | None:
    """Markdown text of a version, or ``None`` if it cannot be fetched."""
    client = client or ota_client()
    try:
        resp = client.get(version.raw_url)
    except FetchError as exc:
        log.warning("could not fetch %s: %s", version.raw_url, exc)
        return None
    if resp.status_code != 200:
        log.warning("could not fetch %s: HTTP %s", version.raw_url, resp.status_code)
        return None
    return resp.text


def fetch_from_collection_api(
    api_base: str,
    service: str,
    terms_type: str,
    on_date: str | date,
    *,
    client: PoliteClient | None = None,
) -> str | None:
    """Version in force on ``on_date`` via a collection's own HTTP API, if it has one."""
    client = client or ota_client()
    url = f"{api_base.rstrip('/')}/version/{quote(service)}/{quote(terms_type)}/{_iso(on_date)}"
    try:
        data = _get_json(client, url, api=False)
    except OTAUnavailable as exc:
        log.warning("collection API unavailable: %s", exc)
        return None
    if not data:
        return None
    return data.get("content") if isinstance(data, dict) else None


def download_versions(
    service: str,
    out_dir: str | Path,
    terms_types: Iterable[str] = ("Terms of Service",),
    collection: str = "contrib",
    since: str | date | None = None,
    until: str | date | None = None,
    *,
    client: PoliteClient | None = None,
    extra_columns: dict[str, str] | None = None,
) -> pd.DataFrame:
    """Save every version of each terms type to disk; return a manifest table."""
    client = client or ota_client()
    rows = []
    for terms_type in terms_types:
        folder = Path(out_dir) / service.replace("/", "_") / terms_type.replace("/", "_")
        for v in list_versions(service, terms_type, collection, since, until, client=client):
            path = folder / f"{v.date[:10]}_{v.sha[:8]}.md"
            error = ""
            if not path.exists():
                text = fetch_version_text(v, client=client)
                if text is None:
                    error = "fetch failed"
                else:
                    folder.mkdir(parents=True, exist_ok=True)
                    path.write_text(text, "utf-8")
            rows.append(
                {
                    **(extra_columns or {}),
                    "service": service,
                    "terms_type": terms_type,
                    "collection": collection,
                    "date": v.date,
                    "sha": v.sha,
                    "message": v.message,
                    "source_url": v.raw_url,
                    "path": "" if error else str(path),
                    "error": error,
                }
            )
    return pd.DataFrame(rows)
