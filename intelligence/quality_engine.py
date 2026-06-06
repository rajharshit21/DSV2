from typing import Dict, Any, List
import pandas as pd


class QualityEngineError(Exception):
    """Raised when quality intelligence fusion fails."""
    pass


# ----------------------------
# Helper: risk normalization
# ----------------------------

def _clip(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, value))


# ----------------------------
# Core fusion logic
# ----------------------------

def assess_column_quality(
    column: str,
    profiling: Dict[str, Any],
    structural: Dict[str, Any],
    semantics: Dict[str, Any],
    missingness: Dict[str, Any],
    drift: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Fuse all intelligence signals for a single column.

    Args:
        column (str): Column name.
        profiling (Dict): Profiling output.
        structural (Dict): Structural validation output.
        semantics (Dict): Semantic analysis output.
        missingness (Dict): Missingness analysis output.
        drift (Dict): Drift detection output.

    Returns:
        Dict[str, Any]: Column quality assessment.
    """

    # --- Extract risk components safely ---
    distribution_risk = profiling.get("health", {}).get("distribution_risk", 0.0)

    structural_issues = structural.get(column, {})
    structural_risk = 0.0
    for _, count in structural_issues.items():
        if isinstance(count, int):
            structural_risk += min(1.0, count / 10.0)
    structural_risk = _clip(structural_risk)

    missingness_risk = missingness.get(column, {}).get("missingness_risk", 0.0)

    drift_score = drift.get(column, {}).get("drift_score", 0.0)

    semantic_penalty = 0.0
    redundant_pairs = semantics.get("redundant_text_columns", [])
    for a, b, _ in redundant_pairs:
        if column in (a, b):
            semantic_penalty = 0.3
            break

    # --- Weighted fusion ---
    total_risk = (
        0.30 * distribution_risk +
        0.25 * structural_risk +
        0.20 * missingness_risk +
        0.15 * drift_score +
        0.10 * semantic_penalty
    )

    total_risk = _clip(total_risk)

    # --- Classification ---
    if total_risk < 0.25:
        label = "Clean"
    elif total_risk < 0.50:
        label = "Noisy"
    elif total_risk < 0.75:
        label = "Suspicious"
    else:
        label = "High-Risk"

    # --- Explanation (human-readable) ---
    reasons: List[str] = []

    if distribution_risk > 0.4:
        reasons.append("Abnormal statistical distribution detected")

    if structural_risk > 0.3:
        reasons.append("Structural or logical inconsistencies present")

    if missingness_risk > 0.5:
        reasons.append("Non-random or suspicious missingness")

    if drift_score > 0.5:
        reasons.append("Significant data drift over time")

    if semantic_penalty > 0:
        reasons.append("Potential semantic redundancy with other columns")

    if not reasons:
        reasons.append("No significant quality risks detected")

    return {
        "risk_score": round(total_risk, 4),
        "label": label,
        "reasons": reasons
    }


# ----------------------------
# Dataset-level intelligence
# ----------------------------

def run_quality_engine(
    df,
    profiling_report,
    structural_report,
    semantic_report,
    missingness_report,
    drift_report,
    ml_predictions=None
):

    """
    Run full data quality intelligence pipeline.

    Args:
        df (pd.DataFrame): Input dataset.
        profiling_report (Dict): Profiling results.
        structural_report (Dict): Structural validation results.
        semantic_report (Dict): Semantic analysis results.
        missingness_report (Dict): Missingness results (per column).
        drift_report (Dict): Drift detection results.

    Returns:
        Dict[str, Any]: Column-wise and dataset-level quality intelligence.
    """
    if df is None or df.empty:
        raise QualityEngineError("Input DataFrame is empty or None.")

    column_assessments = {}

    for col in df.columns:
        column_assessments[col] = assess_column_quality(
            column=col,
            profiling=profiling_report.get(col, {}),
            structural=structural_report,
            semantics=semantic_report,
            missingness=missingness_report,
            drift=drift_report
        )

    # Dataset-level aggregation
    risk_values = [v["risk_score"] for v in column_assessments.values()]
    dataset_risk = sum(risk_values) / len(risk_values) if risk_values else 0.0

    if dataset_risk < 0.30:
        dataset_label = "Healthy Dataset"
    elif dataset_risk < 0.60:
        dataset_label = "Moderate Risk Dataset"
    else:
        dataset_label = "High Risk Dataset"

    return {
        "columns": column_assessments,
        "dataset_summary": {
            "average_risk": round(dataset_risk, 4),
            "label": dataset_label
        }
    }
