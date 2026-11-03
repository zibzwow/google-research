"""R032: privacy-preserving audit of historical vendor SERP exports.

Never claims to determine Google's hidden ranking stages or cause of rank.
Only source-level structural facts are derived. Python 3.10+, stdlib only.
"""
import argparse
import csv
import datetime as dt
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

EXPORT = re.compile(r"^google_([a-z]{2})_.*?(20\d{2}-\d{2}-\d{2})_\d{2}-\d{2}-\d{2}\.csv$")
REQUIRED = {"Keyword", "URL", "Country", "Last Update", "Position", "Type"}
SOCIAL = {"instagram.com", "facebook.com"}
APP_HOSTS = {"play.google.com", "apps.apple.com"}


def kind(host):
    if host in SOCIAL:
        return "social"
    if host == "en.wikipedia.org":
        return "wiki"
    if host in APP_HOSTS or "uptodown" in host or "softonic" in host:
        return "app_listing"
    return "other_web"


def host_for_url(url):
    try:
        host = (urlsplit(url).hostname or "").lower()
        return host[4:] if host.startswith("www.") else host
    except ValueError:
        return ""


def read_rows(path):
    data = Path(path).read_bytes()
    encoding = "utf-16" if data.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"
    text = data.decode(encoding)
    parsed = csv.DictReader(text.splitlines(keepends=True), delimiter="\t")
    if not REQUIRED.issubset(parsed.fieldnames or []):
        raise ValueError("Not a supported SERP overview: missing required columns")
    rows = list(parsed)
    if any(None in row for row in rows):
        raise ValueError("Malformed CSV: unexpected columns")
    return rows


def summarize_file(path, as_of_date=None):
    path = Path(path)
    match = EXPORT.match(path.name)
    if not match:
        raise ValueError("Unexpected export filename; country/export date unavailable")
    filename_country, filename_date = match.groups()
    export_date = dt.date.fromisoformat(filename_date)
    as_of_date = as_of_date or export_date
    rows = read_rows(path)
    if not rows:
        raise ValueError("Empty SERP export")
    countries = {r["Country"].strip().lower() for r in rows}
    if countries != {filename_country}:
        raise ValueError("Country mismatch between filename and rows")
    keywords = {r["Keyword"].strip() for r in rows}
    if len(keywords) != 1:
        raise ValueError("Mixed queries in one fixed-query SERP export")
    timestamps = set()
    for r in rows:
        try:
            timestamps.add(dt.datetime.strptime(r["Last Update"].strip(), "%Y-%m-%d %H:%M:%S"))
        except ValueError as exc:
            raise ValueError("Invalid Last Update timestamp") from exc
    if len(timestamps) != 1:
        raise ValueError("Mixed SERP measurement timestamps: split before comparison")
    measurement = next(iter(timestamps))
    organic = [r for r in rows if r["Type"].strip().lower() == "organic"]
    featured = [r for r in rows if r["Type"].strip().lower() != "organic"]
    positions = []
    host_counts = Counter()
    kinds = Counter()
    for r in organic:
        try:
            position = int(r["Position"].strip())
            if position < 1:
                raise ValueError("Nonpositive organic rank")
        except ValueError as exc:
            raise ValueError("Organic row without valid integer position") from exc
        positions.append(position)
        host = host_for_url(r["URL"])
        if not host:
            raise ValueError("Organic row without a valid URL host")
        host_counts[host] += 1
        kinds[kind(host)] += 1
    repeated = sorted((v for v in host_counts.values() if v > 1), reverse=True)
    lag_export = (export_date - measurement.date()).days
    lag_as_of = (as_of_date - measurement.date()).days
    return {
        "geo": filename_country.upper(),
        "query_count": len(keywords),
        "export_date": export_date.isoformat(),
        "vendor_measurement_date": measurement.date().isoformat(),
        "measurement_timezone_known": False,
        "lag_export_calendar_days": lag_export,
        "lag_as_of_calendar_days": lag_as_of,
        "total_rows": len(rows),
        "organic_rows": len(organic),
        "nonorganic_rows": len(featured),
        "nonorganic_types": dict(sorted(Counter(r["Type"] for r in featured).items())),
        "organic_positions": sorted(positions),
        "organic_rows_position_le_10": sum(p <= 10 for p in positions),
        "duplicate_exact_host_multiplicities": repeated,
        "coarse_host_categories": dict(sorted(kinds.items())),
        "missing_device_context": True,
        "missing_language_context": True,
        "unknown_google_selected_canonical": True,
        "hidden_stage": "unknown",
        "google_score": None,
        "causal_claim": False,
        "safe_interpretation": "observable_serp_structure_only",
        "measurement_gate": "D00_incomplete_device_language_mode",
    }


def summarize_files(paths, as_of_date=None):
    return [summarize_file(p, as_of_date=as_of_date) for p in paths]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--as-of", default=None)
    args = parser.parse_args()
    ref = dt.date.fromisoformat(args.as_of) if args.as_of else None
    # JSON output contains only aggregates; no URL, hostname, title, or private raw row.
    print(json.dumps(summarize_files(args.files, as_of_date=ref), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
