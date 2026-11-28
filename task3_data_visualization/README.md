# CodeAlpha | Task 3: Data Visualization

A visual story based on the cleaned 1990–1992 hockey team-season dataset from Task 2.

## Run
```bash
python -m pip install -r requirements.txt
python visualize.py
```

## Dashboard
![Hockey performance dashboard](outputs/hockey_dashboard.png)

## Visual story
1. Distribution: reveals variation in team-season win percentages.
2. Scoring trend: compares average total goals for by season; schedule lengths may differ.
3. Ranking: identifies the five highest team-season win percentages in the sample.
4. Scatter plot: shows the positive relationship between goal difference and win percentage, not causation.

A decision-maker could use unusually low win percentages and goal differences to prioritize further game-level analysis. The charts are descriptive, not predictions or current rankings.

See `DATA_SOURCE.md` for provenance. All charts and the dashboard are saved in `outputs/`.
