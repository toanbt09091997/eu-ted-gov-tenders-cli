#!/usr/bin/env python3
r"""Zero-dependency EU TED (Tenders Electronic Daily) Public Procurement API v3 CLI (Python stdlib only)."""
import argparse
import json
import urllib.request
from datetime import datetime, timedelta, timezone

TED_API = "https://api.ted.europa.eu/v3/notices/search"


def pick_localized(val):
    if not val:
        return ""
    if isinstance(val, str):
        return val
    if isinstance(val, list):
        return pick_localized(val[0]) if val else ""
    if isinstance(val, dict):
        for k in ("eng", "ENG", "deu", "fra", "spa"):
            if k in val:
                return pick_localized(val[k])
        return pick_localized(next(iter(val.values()), ""))
    return str(val)


def search_tenders(keywords: list, countries: list, days: int, limit: int):
    since = (datetime.now(timezone.utc) - timedelta(days=days)).strftime("%Y%m%d")
    clauses = [f"publication-date >= {since}"]
    if keywords:
        kw_expr = " OR ".join(f'"{k.replace(chr(34), "")}"' for k in keywords)
        clauses.append(f"FT ~ ({kw_expr})")
    if countries:
        clauses.append(f"buyer-country IN ({' '.join(c.upper() for c in countries)})")

    payload = {
        "query": " AND ".join(clauses),
        "fields": [
            "publication-number",
            "publication-date",
            "notice-title",
            "buyer-name",
            "buyer-country",
            "deadline-receipt-tender-date-lot",
            "classification-cpv",
        ],
        "page": 1,
        "limit": min(max(limit, 1), 100),
    }
    req = urllib.request.Request(
        TED_API,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": "EuTedTendersCli/1.0"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read().decode("utf-8"))

    out = []
    for n in data.get("notices", []):
        pub = n.get("publication-number", "")
        dl = n.get("deadline-receipt-tender-date-lot")
        bc = n.get("buyer-country")
        out.append({
            "publicationNumber": pub,
            "publicationDate": str(n.get("publication-date", ""))[:10],
            "title": pick_localized(n.get("notice-title")),
            "buyer": pick_localized(n.get("buyer-name")),
            "country": bc[0] if isinstance(bc, list) and bc else (bc or ""),
            "deadline": str(dl[0] if isinstance(dl, list) and dl else (dl or ""))[:10],
            "tenderUrl": f"https://ted.europa.eu/en/notice/-/detail/{pub}" if pub else "",
            "pdfUrl": (n.get("links") or {}).get("pdf", {}).get("ENG") or "",
        })
    return out


def main():
    p = argparse.ArgumentParser(description="Search official EU TED API v3 public procurement tenders (zero API key).")
    p.add_argument("--keywords", default="software,cloud", help="Comma-separated keywords (e.g. software,cloud,cybersecurity)")
    p.add_argument("--countries", default="", help="Optional comma-separated ISO-3 countries (e.g. DEU,FRA,NLD,ESP)")
    p.add_argument("--days", type=int, default=30, help="Published within last N days")
    p.add_argument("--limit", type=int, default=10, help="Max notices to return (1-100)")
    args = p.parse_args()
    kws = [k.strip() for k in args.keywords.split(",") if k.strip()]
    ctys = [c.strip() for c in args.countries.split(",") if c.strip()]
    print(json.dumps(search_tenders(kws, ctys, args.days, args.limit), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
