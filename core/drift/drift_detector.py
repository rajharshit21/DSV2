from typing import Dict, Any
import pandas as pd
import numpy as np
from scipy.stats import ks_2samp


class DriftDetectionError(Exception):
    """Raised when drift detection fails."""
    pass


def _validate_time_column(df: pd.DataFrame, time_column: str) -> pd.Series:
    """
    Validate and parse time column.

    Args:
        df (pd.DataFrame): Input dataset.
        time_column (str): Name of time column.

    Returns:
        pd.Series: Parsed datetime series.
    """
    if time_column not in df.columns:
        raise DriftDetectionError("Time column not found in DataFrame.")

    time_series = pd.to_datetime(df[time_column], errors="coerce")

    if time_series.isna().all():
        raise DriftDetectionError("Time column could not be parsed as datetime.")

    return time_series


def split_time_windows(
    df: pd.DataFrame,
    time_series: pd.Series,
    split_ratio: float = 0.7
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Split dataset into historical and recent windows.

    Args:
        df (pd.DataFrame): Input dataset.
        time_series (pd.Series): Parsed datetime series.
        split_ratio (float): Fraction for historical window.

    Returns:
        Tuple[pd.DataFrame, pd.DataFrame]: Historical, Recent datasets.
    """
    ordered = df.loc[time_series.sort_values().index]

    split_index = int(len(ordered) * split_ratio)

    historical = ordered.iloc[:split_index]
    recent = ordered.iloc[split_index:]

    return historical, recent


def population_stability_index(
    expected: pd.Series,
    actual: pd.Series,
    bins: int = 10
) -> float:
    """
    Compute Population Stability Index (PSI).

    Args:
        expected (pd.Series): Historical data.
        actual (pd.Series): Recent data.
        bins (int): Number of bins.

    Returns:
        float: PSI value.
    """
    expected = expected.dropna()
    actual = actual.dropna()

    if len(expected) < 10 or len(actual) < 10:
        return 0.0

    breakpoints = np.percentile(expected, np.linspace(0, 100, bins + 1))
    expected_bins = np.histogram(expected, bins=breakpoints)[0] / len(expected)
    actual_bins = np.histogram(actual, bins=breakpoints)[0] / len(actual)

    psi = 0.0
    for e, a in zip(expected_bins, actual_bins):
        if e > 0 and a > 0:
            psi += (a - e) * np.log(a / e)

    return float(psi)


def detect_numeric_drift(
    historical: pd.Series,
    recent: pd.Series
) -> Dict[str, float]:
    """
    Detect drift in numeric column.

    Args:
        historical (pd.Series): Historical values.
        recent (pd.Series): Recent values.

    Returns:
        Dict[str, float]: Drift metrics.
    """
    hist = pd.to_numeric(historical, errors="coerce").dropna()
    rec = pd.to_numeric(recent, errors="coerce").dropna()

    if len(hist) < 10 or len(rec) < 10:
        return {
            "ks_stat": 0.0,
            "psi": 0.0
        }

    ks_stat, _ = ks_2samp(hist, rec)
    psi = population_stability_index(hist, rec)

    return {
        "ks_stat": float(ks_stat),
        "psi": float(psi)
    }


def classify_drift(ks_stat: float, psi: float) -> Dict[str, Any]:
    """
    Classify drift severity.

    Args:
        ks_stat (float): KS statistic.
        psi (float): PSI value.

    Returns:
        Dict[str, Any]: Drift score and label.
    """
    ks_risk = min(1.0, ks_stat / 0.3)
    psi_risk = min(1.0, psi / 0.25)

    drift_score = 0.6 * ks_risk + 0.4 * psi_risk

    if drift_score < 0.30:
        label = "Stable"
    elif drift_score < 0.60:
        label = "Mild Drift"
    elif drift_score < 0.80:
        label = "Moderate Drift"
    else:
        label = "Severe Drift"

    return {
        "drift_score": round(drift_score, 4),
        "label": label
    }


def detect_drift(
    df: pd.DataFrame,
    time_column: str
) -> Dict[str, Dict[str, Any]]:
    """
    Detect drift for all numeric columns in dataset.

    Args:
        df (pd.DataFrame): Input dataset.
        time_column (str): Name of time column.

    Returns:
        Dict[str, Dict]: Column-wise drift report.
    """
    time_series = _validate_time_column(df, time_column)
    historical, recent = split_time_windows(df, time_series)

    report = {}

    for col in df.columns:
        if col == time_column:
            continue

        if pd.api.types.is_numeric_dtype(df[col]):
            metrics = detect_numeric_drift(
                historical[col], recent[col]
            )
            classification = classify_drift(
                metrics["ks_stat"], metrics["psi"]
            )

            report[col] = {
                "ks_stat": round(metrics["ks_stat"], 4),
                "psi": round(metrics["psi"], 4),
                **classification
            }

    return report
