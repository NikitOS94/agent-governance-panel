"""Internet Archive Wayback Machine: list, sample and download snapshots.

Endpoints used
--------------
- CDX server API (snapshot index)::

      https://web.archive.org/cdx/search/cdx?url=<url>&from=<YYYYMMDD>&to=<YYYYMMDD>
          &output=json&fl=timestamp,original,statuscode,mimetype,digest,length
          &filter=statuscode:200&collapse=digest

  Documentation: https://github.com/internetarchive/wayback/tree/master/wayback-cdx-server

- Raw capture (original bytes, no Wayback toolbar or link rewriting)::

      https://web.archive.org/web/<timestamp>id_/<original-url>

Politeness: requests go through :class:`agp.http.PoliteClient` (one request
per host every ``min_interval`` seconds, exponential backoff, disk cache)
and the archive's own robots.txt is checked before each request.
"""

from __future__ import annotations

import logging
import re
from dataclasses import asdict, dataclass
from datetime import date, datetime
from pathlib import Path
from typing import Iterable, Literal

import pandas as pd

from agp.http import PoliteClient

log = logging.getLogger(__name__)

CDX_ENDPOINT = "https://web.archive.org/cdx/search/cdx"
RAW_SNAPSHOT_TEMPLATE = "https://web.archive.org/web/{timestamp}id_/{url}"
CDX_FIELDS = ("timestamp", "original", "statuscode", "mimetype", "digest", "length")

_FREQ_RE = re.compile(r"^\s*(\d+)\s*([MYQ])\s*$", re.IGNORECASE)


@dataclass(frozen=True)
class Snapshot:
    """One row of the CDX index."""

    timestamp: str  # YYYYMMDDhhmmss
    original: str
    statuscode: str
    mimetype: str
    digest: str
    length: str

    @property
    def datetime(self) -> datetime:
        return datetime.strptime(self.timestamp[:14].ljust(14, "0"), "%Y%m%d%H%M%S")

    @property
    def raw_url(self) -> str:
        return RAW_SNAPSHOT_TEMPLATE.format(timestamp=self.timestamp, url=self.original)


def wayback_client(**kwargs) -> PoliteClient:
    """A :class:`PoliteClient` configured for the Internet Archive."""
    kwargs.setdefault("min_interval", 2.0)
    kwargs.setdefault("robots_hosts", ("web.archive.org",))
    return PoliteClient(**kwargs)


def _to_cdx_date(value: str | date | datetime | None) -> str | None:
    if value is None:
        return None
    if isinstance(value, (date, datetime)):
        return value.strftime("%Y%m%d")
    digits = re.sub(r"\D", "", str(value))
    if len(digits) < 4:
        raise ValueError(f"cannot interpret date {value!r}")
    return digits[:14]


def parse_cdx_json(payload: list[list[str]]) -> list[Snapshot]:
    """Parse the CDX ``output=json`` payload (a header row plus data rows)."""
    if not payload:
        return []
    header, *rows = payload
    index = {name: i for i, name in enumerate(header)}
    missing = [f for f in CDX_FIELDS if f not in index]
    if missing:
        raise ValueError(f"CDX response lacks fields: {missing}")
    return [Snapshot(**{f: row[index[f]] for f in CDX_FIELDS}) for row in rows]


def list_snapshots(
    url: str,
    since: str | date | None = None,
    until: str | date | None = None,
    *,
    client: PoliteClient | None = None,
    status_ok_only: bool = True,
    collapse_digest: bool = True,
    limit: int | None = None,
) -> list[Snapshot]:
    """List Wayback captures of ``url`` between ``since`` and ``until``.

    ``collapse_digest`` drops consecutive captures with identical content, so
    each returned row is a (probable) change in the document.
    """
    client = client or wayback_client()
    params: dict[str, object] = {
        "url": url,
        "output": "json",
        "fl": ",".join(CDX_FIELDS),
        "from": _to_cdx_date(since),
        "to": _to_cdx_date(until),
        "limit": limit,
    }
    if status_ok_only:
        params["filter"] = "statuscode:200"
    if collapse_digest:
        params["collapse"] = "digest"
    resp = client.get(CDX_ENDPOINT, params)
    if resp.status_code != 200:
        raise RuntimeError(f"CDX query failed for {url}: HTTP {resp.status_code}")
    if not resp.content.strip():
        return []
    snaps = parse_cdx_json(resp.json())
    return sorted(snaps, key=lambda s: s.timestamp)


# -- sampling ---------------------------------------------------------------
def parse_freq(freq: str) -> int:
    """Convert '6M', '1M', '3M', '1Y', '1Q' to a period length in months."""
    match = _FREQ_RE.match(freq)
    if not match:
        raise ValueError(f"unsupported frequency {freq!r}; use e.g. 1M, 3M, 6M, 1Y")
    n, unit = int(match.group(1)), match.group(2).upper()
    months = n * {"M": 1, "Q": 3, "Y": 12}[unit]
    if months <= 0 or 12 % months and months % 12:
        raise ValueError(f"frequency {freq!r} must divide or be a multiple of a year")
    return months


def period_label(dt: datetime | date, months: int) -> str:
    """Label the calendar period containing ``dt``: 2024-03, 2024Q1, 2024H1, 2024."""
    if months == 1:
        return f"{dt.year}-{dt.month:02d}"
    if months == 3:
        return f"{dt.year}Q{(dt.month - 1) // 3 + 1}"
    if months == 6:
        return f"{dt.year}H{1 if dt.month <= 6 else 2}"
    if months == 12:
        return str(dt.year)
    idx = (dt.year * 12 + dt.month - 1) // months
    start = idx * months
    return f"{start // 12}-{start % 12 + 1:02d}+{months}M"


def sample_snapshots(
    snapshots: Iterable[Snapshot],
    freq: str = "6M",
    pick: Literal["first", "last"] = "last",
) -> list[tuple[str, Snapshot]]:
    """Keep one snapshot per calendar period.

    ``pick="last"`` (default) keeps the latest capture in each period, i.e.
    the state of the document at the end of the period, which matches the
    codebook's "state as of" rule for half-year panels.
    """
    months = parse_freq(freq)
    chosen: dict[str, Snapshot] = {}
    for snap in sorted(snapshots, key=lambda s: s.timestamp):
        label = period_label(snap.datetime, months)
        if pick == "first":
            chosen.setdefault(label, snap)
        else:
            chosen[label] = snap
    return sorted(chosen.items(), key=lambda kv: kv[1].timestamp)


# -- download ---------------------------------------------------------------
def fetch_snapshot_text(snapshot: Snapshot, *, client: PoliteClient | None = None) -> str:
    """Download the raw (``id_``) capture and return it as text."""
    client = client or wayback_client()
    resp = client.get(snapshot.raw_url)
    if resp.status_code != 200:
        raise RuntimeError(f"snapshot {snapshot.raw_url} returned HTTP {resp.status_code}")
    return resp.text


def _slug(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "_", text).strip("_")[:80]


def download_sampled(
    url: str,
    since: str | date | None,
    until: str | date | None,
    out_dir: str | Path,
    *,
    freq: str = "6M",
    pick: Literal["first", "last"] = "last",
    client: PoliteClient | None = None,
    extra_columns: dict[str, str] | None = None,
) -> pd.DataFrame:
    """List, sample and save snapshots of ``url``; return a manifest table.

    Files are written to ``out_dir/<slug(url)>/<timestamp>.txt``. Failed
    downloads are recorded in the ``error`` column rather than raised.
    """
    client = client or wayback_client()
    out = Path(out_dir) / _slug(url)
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for label, snap in sample_snapshots(list_snapshots(url, since, until, client=client), freq, pick):
        path = out / f"{snap.timestamp}.txt"
        error = ""
        if not path.exists():
            try:
                path.write_text(fetch_snapshot_text(snap, client=client), "utf-8")
            except Exception as exc:  # noqa: BLE001 - recorded, not fatal
                error = f"{type(exc).__name__}: {exc}"
                log.warning("download failed for %s: %s", snap.raw_url, error)
        rows.append(
            {
                **(extra_columns or {}),
                "period": label,
                "url": url,
                "timestamp": snap.timestamp,
                "date": snap.datetime.date().isoformat(),
                "digest": snap.digest,
                "wayback_url": snap.raw_url,
                "path": str(path) if not error else "",
                "error": error,
            }
        )
    return pd.DataFrame(rows)


def snapshots_frame(snapshots: Iterable[Snapshot]) -> pd.DataFrame:
    """Convert snapshots to a DataFrame (one row per capture)."""
    return pd.DataFrame([asdict(s) | {"raw_url": s.raw_url} for s in snapshots])
