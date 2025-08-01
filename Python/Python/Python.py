import pandas as pd, json, os
from pathlib import Path

# ======== USER: set your local data path (do NOT commit data) ========
DATA_PATH = Path('C:\Users\risha\OneDrive\Desktop\Data\Syracuse University Athletics.csv') 
OUT_DIR = Path('results')
OUT_DIR.mkdir(exist_ok=True, parents=True)

if not DATA_PATH.exists():
    raise FileNotFoundError(f"Data file not found at {DATA_PATH.resolve()}. Place your CSV outside this repo.")

df = pd.read_csv(DATA_PATH)

# === EDIT BELOW to match your dataset columns ===
# Examples: 'Player', 'GameID', 'Goals', 'Assists', 'Points', 'Allowed', 'Date'
# Provide some generic fallbacks.
cols = df.columns.str.lower().tolist()

# Basic counts
n_rows = len(df)
players_col = next((c for c in df.columns if c.lower() in ['player','athlete','name']), None)
game_col = next((c for c in df.columns if c.lower() in ['gameid','game','match_id','match']), None)

# Example metrics
metrics = {}
if 'goals' in cols:
    metrics['total_goals'] = int(df['Goals'].sum())
if 'assists' in cols:
    metrics['total_assists'] = int(df['Assists'].sum())
if 'points' in cols:
    metrics['total_points'] = float(df['Points'].sum())

# Games played (naive heuristic)
games_played = None
if game_col:
    games_played = int(df[game_col].nunique())
else:
    # fallback: infer from date column if present
    date_col = next((c for c in df.columns if 'date' in c.lower()), None)
    if date_col:
        metrics['unique_dates'] = int(pd.to_datetime(df[date_col]).dt.date.nunique())

# Top performers (example by total points or goals)
top_table = None
if players_col:
    if 'points' in cols:
        top_table = (df.groupby(players_col)['Points']
                     .sum()
                     .sort_values(ascending=False)
                     .head(10)
                     .reset_index()
                     .rename(columns={'Points':'TotalPoints'}))
    elif 'goals' in cols:
        top_table = (df.groupby(players_col)['Goals']
                     .sum()
                     .sort_values(ascending=False)
                     .head(10)
                     .reset_index()
                     .rename(columns={'Goals':'TotalGoals'}))

summary = {
    "shape": {"rows": n_rows, "columns": df.shape[1]},
    "games_played": games_played,
    "metrics": metrics,
}

if top_table is not None:
    summary["top_performers"] = top_table.to_dict(orient='records')

# Save JSON summary for LLM
with open(OUT_DIR / 'summary_for_llm.json', 'w') as f:
    json.dump(summary, f, indent=2)

# Also save a truth table to compare with LLM outputs later
truth = []
if top_table is not None:
    for row in summary['top_performers']:
        truth.append({"metric":"top_performers", **row})
truth_df = pd.DataFrame(truth) if truth else pd.DataFrame()
truth_path = OUT_DIR / 'truth_table.csv'
truth_df.to_csv(truth_path, index=False)

print(f"Wrote {OUT_DIR / 'summary_for_llm.json'} and {truth_path}")