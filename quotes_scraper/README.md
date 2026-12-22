# Quotes Scraper (Python + BeautifulSoup)

Scrapes quotes, authors, and tags from quotes.toscrape.com across multiple pages and saves clean CSV and JSON output.

## Features
- Fetches 5 pages (50 quotes)
- Cleans text (removes curly quotes) and splits tags
- Safe error handling (timeout, HTTP errors, missing fields)
- Polite scraping (1s delay between pages)
- Saves CSV (tags joined as string) + JSON (tags as list)

## Tech
- Python 3
- requests
- beautifulsoup4

## How to run
```bash
pip install -r requirements.txt
python scraper.py