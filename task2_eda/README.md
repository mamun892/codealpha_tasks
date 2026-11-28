# Task 2 — Exploratory Data Analysis

Explore the scraped hockey team-season data: inspect types and missing values, summarize performance, flag possible outliers with the IQR rule, and examine the association between goal difference and win percentage using Spearman correlation.

## Run

```bash
python -m pip install -r requirements.txt
python analyze.py
```

The script reads `data/hockey_teams.csv` and writes a cleaned CSV, a text summary, and plots under `outputs/`. By default, the included 67-row snapshot is used. You can pass a different CSV path with `python analyze.py path/to/file.csv`.

## Interpretation

Outlier flags are prompts for review, not errors. Spearman correlation measures monotonic association and does not establish causation. The dataset represents historical team-season totals, not game-level or current performance.

## Data source

https://www.scrapethissite.com/pages/forms/
