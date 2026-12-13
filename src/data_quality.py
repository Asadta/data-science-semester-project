"""Utilities for describing data quality."""

from collections import Counter

import pandas as pd


def missing_summary(frame: pd.DataFrame) -> pd.DataFrame:
    """Return missing-value counts and percentages by column."""
    counts = frame.isna().sum()
    percentages = frame.isna().mean().mul(100).round(2)
    return pd.DataFrame({"missing_count": counts, "missing_percent": percentages})


def duplicate_count(frame: pd.DataFrame) -> int:
    """Return the number of duplicate rows."""
    return int(frame.duplicated().sum())


def data_types(frame: pd.DataFrame) -> pd.Series:
    """Return each column's data type."""
    return frame.dtypes.astype(str)
