# AI Recommendation Logic Project

## Project Goal

This project creates a simple recommendation system based on user preferences. The system takes user input, compares it with stored item attributes, calculates a similarity score, and displays the most relevant recommendations.

## Project Requirements Covered

| Requirement | Status | How it is covered |
|---|---:|---|
| Take user input | Done | User enters interests separated by commas |
| Match preferences using logic or similarity | Done | Jaccard similarity compares user interests with item tags |
| Display recommended items | Done | Top matching learning topics are shown with scores |
| Use AI recommendation concept | Done | Content-based recommendation logic is implemented |

## Recommendation Method

The project uses content-based recommendation. Each learning item has tags such as `python`, `ai`, `data`, `web`, and `security`.

The user enters interests, and the system compares those interests with each item's tags.

Similarity formula:

```text
similarity = matched tags / total unique tags
```

Example:

```text
User interests: python, ai, data
Item tags: python, data, analysis, pandas, statistics
Matched tags: python, data
Similarity = 2 / 6 = 0.33
```

## How to Run

Open a terminal in this project folder and run:

```bash
python3 recommendation_system.py
```

Then enter interests like:

```text
python, ai, data
```

## Sample Output

```text
AI Recommendation Logic Project
--------------------------------
This system recommends learning topics based on your interests.

Enter your interests separated by commas: python, ai, data

Recommended Items:

1. Machine Learning Introduction
   Category: Artificial Intelligence
   Level: Beginner
   Duration: Medium
   Similarity Score: 33.33%
   Matched Interests: ai, data
```

## Files

| File | Purpose |
|---|---|
| `recommendation_system.py` | Main Python source code |
| `PROJECT_REPORT.md` | Report/explanation for submission |
| `README.md` | Setup and usage instructions |
| `requirements.txt` | Dependency note |

## Conclusion

This project demonstrates how recommendation systems use user preferences and item features to suggest relevant results. The logic is simple, but it represents the core idea behind many real recommendation engines.
