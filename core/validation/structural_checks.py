from typing import Dict, Any, List, Optional
import pandas as pd
import numpy as np


class StructuralValidationError(Exception):
    """Raised when structural validation encounters invalid input."""
    pass


def detect_type_violations(series: pd.Series, expected_type: str) -> int:
    """
    Count values that violate an expected data type.

    Args:
        series (pd.Series): Column data.
        expected_type (str): Expected type ('numeric', 'datetime', 'categorical').

    Returns:
        int: Number of violations.
    """
    if expected_type == "numeric":
        coerced = pd.to_numeric(series, errors="coerce")
        return int(coerced.isna().sum() - series.isna().sum())

    if expected_type == "datetime":
        coerced = pd.to_datetime(series, errors="coerce")
        return int(coerced.isna().sum() - series.isna().sum())

    return 0


def detect_range_violations(
    series: pd.Series,
    min_value: Optional[float] = None,
    max_value: Optional[float] = None
) -> int:
    """
    Detect numeric values outside allowed range.

    Args:
        series (pd.Series): Numeric column.
        min_value (float | None): Minimum allowed value.
        max_value (float | None): Maximum allowed value.

    Returns:
        int: Number of range violations.
    """
    numeric = pd.to_numeric(series, errors="coerce")

    violations = pd.Series(False, index=numeric.index)

    if min_value is not None:
        violations |= numeric < min_value
    if max_value is not None:
        violations |= numeric > max_value

    return int(violations.sum())


def detect_duplicate_rows(df: pd.DataFrame) -> int:
    """
    Detect duplicate rows in dataset.

    Args:
        df (pd.DataFrame): Input dataset.

    Returns:
        int: Number of duplicate rows.
    """
    return int(df.duplicated().sum())


def detect_timestamp_inconsistencies(series: pd.Series) -> int:
    """
    Detect non-monotonic or invalid timestamp behavior.

    Args:
        series (pd.Series): Timestamp column.

    Returns:
        int: Number of inconsistencies.
    """
    timestamps = pd.to_datetime(series, errors="coerce")

    if timestamps.isna().all():
        return 0

    diffs = timestamps.diff()
    return int((diffs < pd.Timedelta(0)).sum())


def detect_inconsistent_categories(series: pd.Series) -> int:
    """
    Detect inconsistent categorical labels (case, whitespace).

    Args:
        series (pd.Series): Categorical column.

    Returns:
        int: Number of inconsistent values.
    """
    cleaned = series.dropna().astype(str).str.strip().str.lower()
    return int(len(cleaned) - cleaned.nunique())


def validate_dataframe(
    df: pd.DataFrame,
    schema_rules: Dict[str, Dict[str, Any]]
) -> Dict[str, Dict[str, Any]]:
    """
    Perform structural validation on dataset.

    Args:
        df (pd.DataFrame): Input dataset.
        schema_rules (Dict): Column-specific rules.

    Returns:
        Dict[str, Dict]: Structural validation report.
    """
    if df is None or df.empty:
        raise StructuralValidationError("Input DataFrame is empty or None.")

    report = {}

    for column, rules in schema_rules.items():
        if column not in df.columns:
            report[column] = {"error": "Column missing from dataset"}
            continue

        series = df[column]
        column_report = {}

        expected_type = rules.get("type")
        if expected_type:
            column_report["type_violations"] = detect_type_violations(
                series, expected_type
            )

        if expected_type == "numeric":
            column_report["range_violations"] = detect_range_violations(
                series,
                rules.get("min"),
                rules.get("max")
            )

        if expected_type == "datetime":
            column_report["timestamp_inconsistencies"] = detect_timestamp_inconsistencies(
                series
            )

        if expected_type == "categorical":
            column_report["inconsistent_categories"] = detect_inconsistent_categories(
                series
            )

        report[column] = column_report

    report["dataset_level"] = {
        "duplicate_rows": detect_duplicate_rows(df)
    }

    return report
