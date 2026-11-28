# Task 1 — Web Scraping

Scrape paginated hockey team-season tables with Requests and BeautifulSoup, validate the extracted records, and export them to CSV.

## Run

```bash
python -m pip install -r requirements.txt
python scrape.py
```

The script reads the first three pages and writes `data/hockey_teams.csv`. It checks required fields, numeric values, and duplicate team-season rows. The committed `data/hockey_teams.csv` is a historical snapshot; the live scraper should be run locally with internet access to verify current source access.

## Data source

https://www.scrapethissite.com/pages/forms/

The snapshot includes 67 team-seasons from 1990–1992. `ot_losses` is kept blank where the source is blank.
