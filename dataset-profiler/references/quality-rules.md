# Data-Quality Interpretation Guide (for ML datasets)

Read this after running `profile_csv.py`, to turn raw statistics into a
prioritized list of risks for model training. The script reports facts; this
guide supplies the judgment for what those facts mean.

## How to read each signal

### Missing values
- Under ~5% missing in a column: usually low risk, note it and move on.
- 5 to 20%: meaningful. Imputation choice will affect the model; flag it.
- Over ~20%: high risk. The column may be unreliable; consider whether it should
  be used at all, or whether missingness itself is informative (a "missing"
  indicator feature is sometimes more useful than the imputed value).
- WHY it matters: most ML estimators cannot consume NaN directly, so silent or
  naive imputation (e.g. filling with 0) can inject bias that looks like signal.

### Class balance (only when a target column was given)
- Minority class above ~40%: balanced, no special handling needed.
- Minority class 10 to 40%: imbalanced. Accuracy becomes misleading; recommend
  precision/recall/F1 and possibly class weighting.
- Minority class under ~10%: severe imbalance. A model can score high accuracy by
  always predicting the majority class while being useless. Flag loudly and
  suggest stratified splits, resampling, or class weights.
- WHY it matters: imbalance is the most common reason a "high-accuracy" model is
  secretly worthless in production.

### Duplicates
- The script's `duplicate_rows` counts FULLY identical rows only. An ID or index
  column will hide true duplicates, because it makes every row unique.
- Therefore: if an obvious unique-key column exists (id, uuid, row_number), note
  that the duplicate count may be understated and that dedup should be assessed on
  the feature columns excluding that key.
- WHY it matters: duplicate records that leak across a train/test split inflate
  evaluation scores, a classic and silent cause of overfitting.

### Cardinality (unique_count)
- A categorical column with unique_count equal (or nearly equal) to n_rows is
  likely an identifier, not a feature. It carries no generalizable signal and can
  cause leakage; recommend dropping it from features.
- A numeric column with only 2 unique values is effectively a boolean/category.

### Leakage smell test
- Any feature whose values are suspiciously perfectly predictive of the target, or
  that could only be known *after* the outcome, is a leakage risk. The profiler
  can't detect this directly, so prompt the user to confirm no column encodes
  future information.

## Report priority

Order findings by training impact, not by column order:
1. Severe class imbalance (model-breaking)
2. High missingness (over 20%)
3. Hidden duplicates / leakage risk
4. Moderate missingness and cardinality notes
5. Everything that looked clean (briefly, so the user knows it was checked)
