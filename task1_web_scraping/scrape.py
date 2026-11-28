"""Scrape hockey team-season records from Scrape This Site."""
from pathlib import Path
import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.scrapethissite.com/pages/forms/"
PAGES = (1, 2, 3)
OUTPUT = Path(__file__).resolve().parent / "data" / "hockey_teams.csv"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; CodeAlphaStudentProject/1.0)"}


def parse_page(html: str, page_number: int) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    rows = []
    for tr in soup.select("tr.team"):
        def cell(class_name: str) -> str:
            element = tr.select_one(f"td.{class_name}")
            return element.get_text(" ", strip=True) if element else ""

        record = {
            "team": cell("name"),
            "year": cell("year"),
            "wins": cell("wins"),
            "losses": cell("losses"),
            "ot_losses": cell("ot-losses"),
            "win_pct": cell("pct"),
            "goals_for": cell("gf"),
            "goals_against": cell("ga"),
            "source_page": page_number,
        }
        if any(record[k] for k in ("team", "year", "wins", "losses")):
            rows.append(record)
    return rows


def validate(records: list[dict]) -> pd.DataFrame:
    if not records:
        raise ValueError("No team rows were parsed; inspect the source page or HTML selectors.")
    df = pd.DataFrame(records)
    required = ["team", "year", "wins", "losses", "win_pct", "goals_for", "goals_against"]
    if df[required].eq("").any().any():
        raise ValueError("A required field is blank in one or more scraped rows.")
    for column in ("year", "wins", "losses", "win_pct", "goals_for", "goals_against"):
        df[column] = pd.to_numeric(df[column], errors="raise")
    df["ot_losses"] = pd.to_numeric(df["ot_losses"].replace("", pd.NA), errors="coerce").astype("Int64")
    df["source_page"] = pd.to_numeric(df["source_page"], errors="raise").astype(int)
    df["goal_diff"] = df["goals_for"] - df["goals_against"]
    if df.duplicated(["team", "year"]).any():
        raise ValueError("Duplicate team-season records were found.")
    return df


def scrape() -> pd.DataFrame:
    session = requests.Session()
    session.headers.update(HEADERS)
    records = []
    for page in PAGES:
        response = session.get(BASE_URL, params={"page_num": page}, timeout=30)
        response.raise_for_status()
        records.extend(parse_page(response.text, page))
    return validate(records)


def main() -> None:
    df = scrape()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT, index=False)
    print(f"Saved {len(df)} validated rows to {OUTPUT}")


if __name__ == "__main__":
    main()
