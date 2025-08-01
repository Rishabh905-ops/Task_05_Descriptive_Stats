# Experiment Log – Task 05
**Name**: Rishabh Rai  
**Period**: [e.g., Fall 2025 – Period 1]  
**Dataset used**: Syracuse University Athletics.csv

---

## Step 1: Data Setup
- I used player stats from the Syracuse Women’s Lacrosse team.
- Saved the dataset as `syracuse_womens_lacrosse.csv` inside the `data/` folder.
- The relevant columns were: `Player`, `MatchID`, `Date`, `Goals`, `Assists`, `Points`.

## Step 2: Script Execution
- I used the Python script: `scripts/python/validate.py`
- Ran it using:
  ```bash
  py validate.py --data "../../data/syracuse_womens_lacrosse.csv" --out "../../results"
