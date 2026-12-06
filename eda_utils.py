"""
Reusable helpers for the Olympic Exploratory Data Analysis project.
These functions report data quality; they do not silently alter source data.
"""
from __future__ import annotations

import pandas as pd
import numpy as np


def missing_value_report(df: pd.DataFrame) -> pd.DataFrame:
    """Return missing counts and percentages for every column."""
    report = pd.DataFrame({
        "missing_count": df.isna().sum(),
        "missing_percent": (df.isna().mean() * 100).round(2),
        "dtype": df.dtypes.astype(str),
    })
    return report.sort_values("missing_percent", ascending=False)


def iqr_outlier_report(series: pd.Series, multiplier: float = 1.5) -> dict:
    """Report IQR fences and flagged observations without removing them."""
    values = pd.to_numeric(series, errors="coerce").dropna()
    if values.empty:
        return {
            "count": 0, "outlier_count": 0, "outlier_percent": np.nan,
            "q1": np.nan, "q3": np.nan, "lower_fence": np.nan,
            "upper_fence": np.nan,
        }

    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    iqr = q3 - q1
    lower = q1 - multiplier * iqr
    upper = q3 + multiplier * iqr
    flagged = (values < lower) | (values > upper)

    return {
        "count": int(values.size),
        "outlier_count": int(flagged.sum()),
        "outlier_percent": float(flagged.mean() * 100),
        "q1": float(q1),
        "q3": float(q3),
        "lower_fence": float(lower),
        "upper_fence": float(upper),
    }


def standardise_text(series: pd.Series) -> pd.Series:
    """Strip leading/trailing whitespace and normalise text to lowercase."""
    return series.astype("string").str.strip().str.lower()


def validate_many_to_one(left: pd.DataFrame, right: pd.DataFrame, key: str) -> dict:
    """Check right-side key uniqueness and return merge diagnostics."""
    return {
        "left_rows": int(len(left)),
        "right_rows": int(len(right)),
        "right_key_unique": bool(right[key].is_unique),
        "left_key_missing": int(left[key].isna().sum()),
        "right_key_missing": int(right[key].isna().sum()),
        "left_unique_keys": int(left[key].nunique(dropna=True)),
        "right_unique_keys": int(right[key].nunique(dropna=True)),
    }
