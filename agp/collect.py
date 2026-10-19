"""End-to-end collection for one or more platforms.

Usage::

    python -m agp.collect --platform reddit --since 2024-01-01 --freq 6M
    python -m agp.collect --platform all --since 2023-01-01 --doc-types robots
    python -m agp.collect --platform amazon --dry-run

For each tracked document in ``platforms.yaml`` this:

1. lists Wayback captures between ``--since`` and ``--until`` and keeps one
   per period (``--freq``, default half-yearly), downloading each to
   ``<out>/<platform>/wayback/``;
2. for robots.txt documents, extracts per-agent rules
   (``robots_rules.csv``, ``robots_summary.csv``);
3. for text documents, diffs consecutive versions and writes passages that
   mention AI, agents, bots, automation or scraping (``flagged_changes.csv``);
4. unless ``--no-ota``, fetches every Open Terms Archive version of the
   service's terms and diffs those too (``ota_manifest.csv``).

A failure on one URL is logged and recorded in the manifests; it never
aborts the run.
"""

from __future__ import annotations

import argparse
import logging
import sys
from datetime import date
from pathlib import Path

import pandas as pd

from agp import diff, ota, robots, wayback
from agp.config import DOC_TYPES, load_platforms
from agp.http import PoliteClient

log = logging.getLogger("agp.collect")


def _read(path: str) -> str:
    return Path(path).read_text("utf-8", errors="replace")


def collect_platform(
    platform_id: str,
    *,
    since: str,
    until: str | None,
    freq: str,
    out_dir: Path,
    doc_types: list[str],
    use_ota: bool,
    ota_types: list[str],
    config: str | None = None,
    client: PoliteClient | None = None,
    ota_http: PoliteClient | None = None,
) -> dict[str, pd.DataFrame]:
    platforms = load_platforms(config)
    if platform_id not in platforms:
        raise SystemExit(f"unknown platform {platform_id!r}; choose from {sorted(platforms)}")
    plat = platforms[platform_id]
    out = out_dir / plat.id
    out.mkdir(parents=True, exist_ok=True)
    client = client or wayback.wayback_client(cache_dir=out_dir / ".cache")

    manifests, robot_rules, robot_summary, flagged = [], [], [], []
    for doc in plat.documents:
        if doc.doc_type not in doc_types:
            continue
        log.info("%s / %s: %s", plat.id, doc.doc_type, doc.url)
        try:
            man = wayback.download_sampled(
                doc.url, since, until, out / "wayback", freq=freq, client=client,
                extra_columns={"platform": plat.id, "doc_type": doc.doc_type},
            )
        except Exception as exc:  # noqa: BLE001
            log.warning("skipping %s: %s", doc.url, exc)
            manifests.append(pd.DataFrame([{
                "platform": plat.id, "doc_type": doc.doc_type, "url": doc.url, "error": str(exc),
            }]))
            continue
        manifests.append(man)
        ok = man[man["error"] == ""] if not man.empty else man
        if doc.doc_type == "robots":
            snaps = [(plat.id, r.date, _read(r.path), r.wayback_url) for r in ok.itertuples()]
            r, s = robots.panel_from_snapshots(snaps)
            if not s.empty:
                s.insert(1, "robots_url", doc.url)
                r.insert(1, "robots_url", doc.url)
            robot_rules.append(r)
            robot_summary.append(s)
        else:
            series = [(r.date, _read(r.path)) for r in ok.itertuples()]
            flagged += diff.diff_series(series, platform=plat.id, doc_type=doc.doc_type, url=doc.url)

    ota_frames = []
    if use_ota and plat.ota_service:
        ota_http = ota_http or ota.ota_client(cache_dir=out_dir / ".cache")
        man = ota.download_versions(
            plat.ota_service, out / "ota", ota_types, plat.ota_collection or "contrib",
            since, until, client=ota_http, extra_columns={"platform": plat.id},
        )
        ota_frames.append(man)
        if not man.empty:
            for terms_type, grp in man[man["error"] == ""].groupby("terms_type"):
                series = [(r.date[:10], _read(r.path)) for r in grp.itertuples()]
                flagged += diff.diff_series(
                    series, platform=plat.id, doc_type=f"ota:{terms_type}", url=f"OTA {plat.ota_service}",
                )

    results = {
        "wayback_manifest": pd.concat(manifests, ignore_index=True) if manifests else pd.DataFrame(),
        "robots_rules": pd.concat(robot_rules, ignore_index=True) if robot_rules else pd.DataFrame(),
        "robots_summary": pd.concat(robot_summary, ignore_index=True) if robot_summary else pd.DataFrame(),
        "ota_manifest": pd.concat(ota_frames, ignore_index=True) if ota_frames else pd.DataFrame(),
    }
    for name, frame in results.items():
        if not frame.empty:
            frame.to_csv(out / f"{name}.csv", index=False)
    diff.write_csv(flagged, out / "flagged_changes.csv")
    results["flagged_changes"] = pd.DataFrame(flagged, columns=diff.CSV_COLUMNS)
    return results


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m agp.collect", description=__doc__.split("\n\n")[0])
    ap.add_argument("--platform", required=True, help="platform id from platforms.yaml, or 'all'")
    ap.add_argument("--since", default="2023-01-01")
    ap.add_argument("--until", default=date.today().isoformat())
    ap.add_argument("--freq", default="6M", help="sampling period: 1M, 3M, 6M (default) or 1Y")
    ap.add_argument("--out", default="data", help="output directory")
    ap.add_argument("--doc-types", nargs="+", default=list(DOC_TYPES), choices=DOC_TYPES)
    ap.add_argument("--no-ota", action="store_true", help="skip Open Terms Archive")
    ap.add_argument("--ota-types", nargs="+", default=["Terms of Service", "Developer Terms"])
    ap.add_argument("--config", default=None, help="path to platforms.yaml")
    ap.add_argument("--min-interval", type=float, default=2.0, help="seconds between requests per host")
    ap.add_argument("--dry-run", action="store_true", help="list what would be fetched, no network")
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO if args.verbose else logging.WARNING, format="%(levelname)s %(name)s: %(message)s")

    wayback.parse_freq(args.freq)  # validate early
    platforms = load_platforms(args.config)
    ids = sorted(platforms) if args.platform == "all" else [args.platform]
    unknown = [i for i in ids if i not in platforms]
    if unknown:
        ap.error(f"unknown platform(s) {unknown}; choose from {sorted(platforms)} or 'all'")

    if args.dry_run:
        for pid in ids:
            p = platforms[pid]
            for d in p.documents:
                if d.doc_type in args.doc_types:
                    flag = "  [verify]" if d.verify else ""
                    print(f"{pid}\t{d.doc_type}\t{d.url}{flag}")
            if not args.no_ota and p.ota_service:
                print(f"{pid}\tota\t{p.ota_collection}/{p.ota_service}: {', '.join(args.ota_types)}")
        return 0

    out_dir = Path(args.out)
    client = wayback.wayback_client(cache_dir=out_dir / ".cache", min_interval=args.min_interval)
    for pid in ids:
        res = collect_platform(
            pid, since=args.since, until=args.until, freq=args.freq, out_dir=out_dir,
            doc_types=args.doc_types, use_ota=not args.no_ota, ota_types=args.ota_types,
            config=args.config, client=client,
        )
        n_snap = len(res["wayback_manifest"])
        n_flag = len(res["flagged_changes"])
        print(f"{pid}: {n_snap} snapshot(s), {n_flag} flagged passage(s) -> {out_dir / pid}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
