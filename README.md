# Arkansas APSC

Arkansas Public Service Commission filings.

## What this is

Python scraper that collects structured data from **Arkansas APSC**. Pages are fetched, parsed, and written to a JSON/CSV dataset.

## Script

- `product_page.py` — entry point.

Run:

```bash
python product_page.py
```

You may need to `pip install` the libraries the script imports (requests / httpx / playwright / selenium / pandas / beautifulsoup4 — see the top of the script).

## Data

- `apps.apsc.arkansas.gov_data.json` — scraped output (~60.0 MB).

> **Note:** the original dataset was 2048.9 MB. It has been truncated to ~60.0 MB for this repository (GitHub has a 100 MB per-file limit). Truncation strategy: `truncated_array(10854_of_180892)`.

## Status

Personal scraping project. Code is provided as-is.

## Notes

- This project was written for educational purposes.
- Respect the target site's `robots.txt` and terms of service before re-running.
