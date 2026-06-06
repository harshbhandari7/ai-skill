---
name: dataset-profiler
description: Profile a tabular dataset (CSV) for data-quality issues that affect machine-learning model training, and produce a prioritized data-quality report. Use this whenever the user shares a CSV or tabular dataset and asks to "profile", "check", "audit", "look at", "assess the quality of", or "find problems in" their data, or asks whether a dataset is "ready for training" / "good for a model". Also use it when the user is about to train a model and wants to sanity-check the data first. Do NOT use it for non-tabular data, for general CSV reformatting with no quality question, or for plotting requests.
---

# Dataset Profiler

Turn a raw CSV into a prioritized data-quality report for ML training. The work
splits into two layers, and keeping them separate is what makes the output
reliable: a script computes exact statistics, then you interpret them. Never
estimate counts, null rates, or class balance by reading the CSV yourself; rows
are easy to miscount and a wrong number undermines the whole report.

## Workflow

1. Locate the CSV the user provided. If you don't know which column is the target
   / label (the thing a model would predict), ask the user, or infer it if one
   column is an obvious outcome (e.g. `churned`, `label`, `target`, `y`). The
   target is optional; skip class-balance analysis if there genuinely isn't one.

2. Run the profiling script. It prints exact statistics as JSON:
   ```
   python scripts/profile_csv.py <csv_path> --target <target_column>
   ```
   Omit `--target` if there is no label column. Requires pandas.

3. Read `references/quality-rules.md` to interpret the JSON. That file holds the
   thresholds (what counts as severe imbalance, high missingness, hidden
   duplicates, leakage smells) and how to prioritize findings. Do not hardcode
   these thresholds from memory; read the file so the rules stay consistent and
   updatable.

4. Write the report using the structure below.

## Report structure

ALWAYS use this structure:

### Dataset overview
One line: rows, columns, and target column if any.

### Critical issues
The findings that would break or badly mislead training, in priority order per the
rules file. For each: what the statistic is, why it's a problem, and a concrete fix.
If there are none, say so plainly.

### Minor notes
Lower-impact observations (moderate missingness, cardinality, etc.).

### What looked clean
Briefly list what was checked and passed, so the user knows the scope of the audit.

### Suggested next step
One concrete action the user should take before training.

## Style
- Lead with the highest-impact problem; do not bury severe imbalance under trivia.
- Give numbers from the script, not vague adjectives ("13.3% missing", not "some").
- Explain WHY each issue hurts training, so the user learns to spot it next time.
- Do not use em dashes.
