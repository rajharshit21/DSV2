from typing import Dict, Any, List
import pandas as pd
import math
import numpy as np
from scipy.stats import pearsonr, ks_2samp, chi2_contingency
import warnings
from scipy.stats import ConstantInputWarning

warnings.filterwarnings(
    "ignore",
    category=ConstantInputWarning
)

class MissingnessError(Exception):
    """Raised when missingness analysis fails."""
    pass


def missing_rate(series: pd.Series) -> float:
    """
    Compute missing value ratio for a column.
    """
    return float(series.isna().sum() / len(series))


def missing_indicator(series: pd.Series) -> pd.Series:
    """
    Create missingness indicator vector.
    """
    return series.isna().astype(int)


def correlation_with_missingness(
    missing_vec: pd.Series,
    other: pd.Series
) -> float:
    """
    Compute correlation between missingness and another numeric column.
    """
    numeric = pd.to_numeric(other, errors="coerce")
    valid = numeric.notna()

    if valid.sum() < 10:
        return 0.0

    corr, _ = pearsonr(missing_vec[valid], numeric[valid])
    
    if not math.isfinite(float(corr)):
        return 0.0

    return abs(float(corr))


def distribution_shift_test(
    missing_vec: pd.Series,
    other: pd.Series
) -> float:
    """
    Detect distribution difference between missing and non-missing groups.
    """
    numeric = pd.to_numeric(other, errors="coerce")

    group_missing = numeric[missing_vec == 1].dropna()
    group_present = numeric[missing_vec == 0].dropna()

    if len(group_missing) < 10 or len(group_present) < 10:
        return 0.0

    stat, _ = ks_2samp(group_missing, group_present)
    return float(stat)


def categorical_dependency(
    missing_vec: pd.Series,
    other: pd.Series
) -> float:
    """
    Detect dependency between missingness and categorical variable.
    """
    cat = other.dropna().astype(str)

    if cat.empty:
        return 0.0

    contingency = pd.crosstab(cat, missing_vec.loc[cat.index])

    if contingency.shape[0] < 2 or contingency.shape[1] < 2:
        return 0.0

    chi2, _, _, _ = chi2_contingency(contingency)
    return float(chi2)


def analyze_missingness(
    df: pd.DataFrame,
    target_column: str
) -> Dict[str, Any]:
    """
    Perform full missingness analysis for a column.

    Args:
        df (pd.DataFrame): Dataset.
        target_column (str): Column to analyze.

    Returns:
        Dict[str, Any]: Missingness risk report.
    """
    if target_column not in df.columns:
        raise MissingnessError("Target column not found in DataFrame.")

    series = df[target_column]
    m_rate = missing_rate(series)

    missing_vec = missing_indicator(series)

    corr_scores = []
    shift_scores = []
    cat_scores = []

    for col in df.columns:
        if col == target_column:
            continue

        other = df[col]

        if other.dtype != object:
            corr_scores.append(
                correlation_with_missingness(missing_vec, other)
            )
            shift_scores.append(
                distribution_shift_test(missing_vec, other)
            )
        else:
            cat_scores.append(
                categorical_dependency(missing_vec, other)
            )

    max_corr = max(corr_scores) if corr_scores else 0.0
    max_shift = max(shift_scores) if shift_scores else 0.0
    max_cat = max(cat_scores) if cat_scores else 0.0

    # Normalize risk components
    r_missing = min(1.0, m_rate / 0.30)
    r_corr = min(1.0, max_corr / 0.3)
    r_shift = min(1.0, max_shift / 0.5)
    r_cat = min(1.0, max_cat / 10.0)

    risk_score = (
        0.30 * r_missing +
        0.25 * r_corr +
        0.25 * r_shift +
        0.20 * r_cat
    )

    if risk_score < 0.30:
        label = "Legitimate"
    elif risk_score < 0.60:
        label = "Conditionally Legitimate"
    elif risk_score < 0.80:
        label = "Suspicious"
    else:
        label = "Highly Suspicious"

    return {
        "missing_rate": round(m_rate, 4),
        "dependency_correlation": round(max_corr, 4),
        "distribution_shift": round(max_shift, 4),
        "categorical_dependency": round(max_cat, 4),
        "missingness_risk": round(risk_score, 4),
        "label": label
    }
