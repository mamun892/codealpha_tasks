"""Run descriptive EDA for hockey team-season data."""
from pathlib import Path
import sys
import pandas as pd
from scipy.stats import spearmanr
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parent
DEFAULT_DATA = ROOT / "data" / "hockey_teams.csv"
OUT = ROOT / "outputs"
NUMERIC = ["year", "wins", "losses", "win_pct", "goals_for", "goals_against"]


def load_data(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    required = ["team", "year", "wins", "losses", "win_pct", "goals_for", "goals_against"]
    missing = sorted(set(required) - set(df.columns))
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")
    for column in NUMERIC:
        df[column] = pd.to_numeric(df[column], errors="coerce")
    df["goal_diff"] = df["goals_for"] - df["goals_against"]
    return df


def iqr_outliers(series: pd.Series) -> pd.Series:
    q1, q3 = series.quantile([0.25, 0.75])
    spread = q3 - q1
    return (series < q1 - 1.5 * spread) | (series > q3 + 1.5 * spread)


def main() -> None:
    input_path = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else DEFAULT_DATA
    df = load_data(input_path)
    OUT.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT / "cleaned_hockey.csv", index=False)

    rho, p_value = spearmanr(df["goal_diff"], df["win_pct"], nan_policy="omit")
    report = [
        f"Rows: {len(df)}",
        f"Seasons: {int(df.year.min())}–{int(df.year.max())}",
        "Missing values by column:",
        df.isna().sum().to_string(),
        "\nWin percentage summary:",
        df["win_pct"].describe().round(3).to_string(),
        f"\nGoal-difference IQR outliers: {int(iqr_outliers(df['goal_diff']).sum())}",
        f"Spearman(goal_diff, win_pct): rho={rho:.3f}, p={p_value:.4g}",
        "Association is descriptive and does not establish causation.",
    ]
    (OUT / "eda_summary.txt").write_text("\n".join(report) + "\n", encoding="utf-8")

    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    sns.histplot(data=df, x="win_pct", bins=10, ax=axes[0], color="#287C8E")
    axes[0].set(title="Distribution of win percentage", xlabel="Win percentage", ylabel="Team-seasons")
    sns.scatterplot(data=df, x="goal_diff", y="win_pct", hue="year", palette="viridis", ax=axes[1])
    axes[1].set(title="Goal difference and win percentage", xlabel="Goals for − goals against", ylabel="Win percentage")
    fig.tight_layout()
    fig.savefig(OUT / "eda_overview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    print("EDA complete. See outputs/ for the cleaned data, summary, and chart.")


if __name__ == "__main__":
    main()
