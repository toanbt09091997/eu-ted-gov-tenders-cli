# EU TED Government Tenders & Public Procurement — Zero-Key CLI

Query the official **EU Tenders Electronic Daily (TED) API v3** with **Python stdlib only** — zero paid API keys, zero browser scraping. Filter European government RFPs, IT/cloud tenders, and municipal contracts by keyword, ISO-3 country code, and publication window.

## Quick Start (Zero Dependencies)
```bash
# Latest EU software & cloud public tenders (last 30 days)
python eu_tenders_cli.py --keywords software,cloud --days 30 --limit 10

# Filter for Germany & Netherlands cybersecurity RFPs
python eu_tenders_cli.py --keywords cybersecurity,ai --countries DEU,NLD --days 14 --limit 15
```

## Automate Daily Tender Alerts in n8n (Zero Paid API Keys)
Want this pre-wired into **n8n** alongside 9 more official-API pipelines (SEC EDGAR, US FDA Recalls/510(k), US Federal Register Tariffs, ClinicalTrials.gov, Hacker News, OSV.dev CVEs & Hugging Face)?
- **[10 Zero-API-Key n8n Workflows Mega-Pack ($29)](https://toanbui4.gumroad.com/l/unyood)**
- **[Browse Full B2B Data, MCP & Chrome Extension Storefront](https://toanbt09091997.github.io/)**
- **[Managed MCP Actors on Apify Store](https://apify.com/toanbd_dev)**

## License
MIT
