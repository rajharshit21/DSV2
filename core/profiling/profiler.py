from typing import Dict, Any
import numpy as np
import pandas as pd
from scipy.stats import skew, kurtosis


class ProfilingError(Exception):
    """Raised when profiling fails due to invalid input or computation."""
    pass


def _validate_numeric_series(series: pd.Series) -> pd.Series:
    """
    Validate and clean a numeric pandas Series for profiling
    (without modifying original data).

    Args:
        series (pd.Series): Input column.

    Returns:
        pd.Series: Numeric, non-null series.

    Raises:
        ProfilingError: If series is invalid for profiling.
    """
    if series is None or series.empty:
        raise ProfilingError("Series is empty or None.")

    numeric = pd.to_numeric(series, errors="coerce").dropna()

    if numeric.empty:
        raise ProfilingError("Series has no numeric values after coercion.")

    return numeric


def compute_basic_stats(series: pd.Series) -> Dict[str, float]:
    """
    Compute basic statistical measures.

    Args:
        series (pd.Series): Numeric series.

    Returns:
        Dict[str, float]: Mean, std, min, max.
    """
    return {
        "mean": float(series.mean()),
        "std": float(series.std(ddof=0)),
        "min": float(series.min()),
        "max": float(series.max())
    }


def compute_shape_stats(series: pd.Series) -> Dict[str, float]:
    """
    Compute distribution shape metrics.

    Args:
        series (pd.Series): Numeric series.

    Returns:
        Dict[str, float]: Skewness and kurtosis.
    """
    return {
        "skewness": float(skew(series)),
        "kurtosis": float(kurtosis(series, fisher=False))
    }


def compute_outlier_ratio(series: pd.Series) -> float:
    """
    Compute outlier ratio using IQR method.

    Args:
        series (pd.Series): Numeric series.

    Returns:
        float: Fraction of outliers.
    """
    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)
    iqr = q3 - q1

    if iqr == 0:
        return 0.0

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    outliers = series[(series < lower) | (series > upper)]
    return float(len(outliers) / len(series))


def compute_range_ratio(series: pd.Series, std: float) -> float:
    """
    Compute min-max compression ratio.

    Args:
        series (pd.Series): Numeric series.
        std (float): Standard deviation.

    Returns:
        float: Range ratio.
    """
    if std == 0:
        return 0.0
    return float((series.max() - series.min()) / std)


def compute_distribution_health(metrics: Dict[str, float]) -> Dict[str, Any]:
    """
    Compute Distribution Health Score (DHS) and classification.

    Args:
        metrics (Dict[str, float]): Statistical metrics.

    Returns:
        Dict[str, Any]: Risk scores, DHS, and label.
    """
    # Normalize risk components
    skew_risk = min(1.0, abs(metrics["skewness"]) / 3.0)
    kurt_risk = min(1.0, abs(metrics["kurtosis"] - 3.0) / 10.0)
    outlier_risk = min(1.0, metrics["outlier_ratio"] / 0.10)
    range_risk = min(1.0, metrics["range_ratio"] / 20.0)

    # Weighted aggregation
    distribution_risk = (
        0.30 * outlier_risk +
        0.25 * skew_risk +
        0.25 * kurt_risk +
        0.20 * range_risk
    )

    dhs = 1.0 - distribution_risk

    if dhs >= 0.80:
        label = "Normal"
    elif dhs >= 0.60:
        label = "Mildly Abnormal"
    elif dhs >= 0.40:
        label = "Abnormal"
    else:
        label = "Highly Abnormal"

    return {
        "distribution_risk": round(distribution_risk, 4),
        "health_score": round(dhs, 4),
        "label": label
    }


def profile_numeric_column(series: pd.Series) -> Dict[str, Any]:
    """
    Full profiling pipeline for a numeric column.

    Args:
        series (pd.Series): Input column.

    Returns:
        Dict[str, Any]: Complete statistical profile.
    """
    clean_series = _validate_numeric_series(series)

    basic = compute_basic_stats(clean_series)
    shape = compute_shape_stats(clean_series)
    outlier_ratio = compute_outlier_ratio(clean_series)
    range_ratio = compute_range_ratio(clean_series, basic["std"])

    metrics = {
        **basic,
        **shape,
        "outlier_ratio": outlier_ratio,
        "range_ratio": range_ratio
    }

    health = compute_distribution_health(metrics)

    return {
        "metrics": metrics,
        "health": health
    }


def profile_dataframe(df: pd.DataFrame) -> Dict[str, Dict[str, Any]]:
    """
    Profile all numeric columns in a DataFrame.

    Args:
        df (pd.DataFrame): Input dataset.

    Returns:
        Dict[str, Dict]: Column-wise profiling results.
    """
    results = {}

    for col in df.columns:
        try:
            results[col] = profile_numeric_column(df[col])
        except ProfilingError as e:
            results[col] = {
                "error": str(e)
            }

    return results
