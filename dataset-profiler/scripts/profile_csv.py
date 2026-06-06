#!/usr/bin/env python3
"""
Profile a CSV and emit exact data-quality statistics as JSON.

This is the deterministic layer of the dataset-profiler skill: it computes
facts (counts, null rates, cardinality, class balance) that an LLM should
never estimate by eye. Claude interprets the JSON; this script just measures.

Usage:
    python profile_csv.py <path-to-csv> [--target COLUMN]

--target names the label/outcome column so class balance is reported for it.
Output: a JSON object printed to stdout.
"""
import argparse
import json
import sys
import pandas as pd


def profile(path: str, target: str | None) -> dict:
    df = pd.read_csv(path)
    n_rows, n_cols = df.shape

    columns = {}
    for col in df.columns:
        s = df[col]
        n_missing = int(s.isna().sum())
        col_info = {
            "dtype": str(s.dtype),
            "missing_count": n_missing,
            "missing_pct": round(100 * n_missing / n_rows, 2) if n_rows else 0.0,
            "unique_count": int(s.nunique(dropna=True)),
        }
        # numeric summary where it makes sense
        if pd.api.types.is_numeric_dtype(s):
            desc = s.describe()
            col_info["numeric"] = {
                "min": round(float(desc["min"]), 4),
                "max": round(float(desc["max"]), 4),
                "mean": round(float(desc["mean"]), 4),
                "std": round(float(desc["std"]), 4) if not pd.isna(desc["std"]) else None,
            }
        columns[col] = col_info

    n_dupes = int(df.duplicated().sum())

    result = {
        "n_rows": int(n_rows),
        "n_cols": int(n_cols),
        "duplicate_rows": n_dupes,
        "duplicate_pct": round(100 * n_dupes / n_rows, 2) if n_rows else 0.0,
        "columns": columns,
    }

    # class balance for the target column, if given and present
    if target and target in df.columns:
        counts = df[target].value_counts(dropna=False).to_dict()
        counts = {str(k): int(v) for k, v in counts.items()}
        total = sum(counts.values())
        balance = {k: round(100 * v / total, 2) for k, v in counts.items()}
        minority_pct = min(balance.values()) if balance else None
        result["target_column"] = target
        result["class_counts"] = counts
        result["class_balance_pct"] = balance
        result["minority_class_pct"] = minority_pct

    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv_path")
    ap.add_argument("--target", default=None)
    args = ap.parse_args()
    try:
        out = profile(args.csv_path, args.target)
    except Exception as e:
        print(json.dumps({"error": str(e)}), file=sys.stdout)
        sys.exit(1)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
