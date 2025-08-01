# Task 05 – Using LLMs to Analyze Syracuse Women's Lacrosse Roster

**Author**: Rishabh Rai  
**Program**: M.S. in Information Management  
**Course**: OPT Research Project – iSchool, Syracuse University  
**Period**: Fall 2025 – Period 1  


---

## 📊 Dataset Overview

- **Name**: Syracuse University Athletics.csv  
- **Type**: Roster dataset (no match-level statistics)  
- **Key Columns**:
  - `NAME`: Player name  
  - `POS.`: Position (e.g., A = Attack, M = Midfield, GK = Goalkeeper)  
  - `ACADEMIC YEAR`: Fr., So., Jr., Sr.  
  - `HT.`: Height (e.g., 5'9")  
  - `HOMETOWN / HIGH SCHOOL`

This data was manually summarized into a JSON format (`summary_for_llm.json`) to feed into the LLM.

---

## 🧠 Prompting the LLM

I copied the JSON summary into ChatGPT and asked the following questions:

1. How many players are on the roster?  
2. What is the most common position played on the team?  
3. Who is the tallest player?  
4. Which academic year is most represented?

---

##  LLM Performance

| Question                         | Correct? | LLM Response Quality                  |
|----------------------------------|----------|---------------------------------------|
| Total number of players          | yes       | Correct count (39)                    |
| Most common position             | yes       | Correctly identified as Attack (A)    |
| Tallest player                   | yes       | Correctly named Ally Masera (5'11")   |
| Most common academic year        | yes       | Correctly identified as Juniors       |

The LLM interpreted the data accurately and produced human-readable, insightful answers. This demonstrates that LLMs can handle basic categorical analysis tasks with proper structuring of the input.

---

## 🔍 Observations

- The LLM handled categorical groupings (e.g., by position, academic year) accurately.
- It was also able to parse height strings and compare them, which suggests it can do well with formatted numerical data.
- Since this dataset lacked game statistics, I did not use `validate.py` or produce truth comparison CSVs (e.g., top scorer, improvement).

---

## 📌 Reflections

This task showed that even with roster data instead of performance data, LLMs can provide valuable insights when given a well-structured summary. For future iterations, I plan to work with player performance datasets to evaluate LLMs on more complex reasoning and temporal comparisons.

---

## 📎 Next Steps

- Apply LLM prompting strategies to match performance data (e.g., goals, assists, per-game stats).
- Experiment with different prompt phrasings to improve accuracy on reasoning-heavy questions.
- Automate the generation of `summary_for_llm.json` from raw CSVs for roster-style datasets.

---

