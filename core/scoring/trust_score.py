from typing import Dict, Any
import pandas as pd


class TrustScoreError(Exception):
    """Raised when trust score computation fails."""
    pass


# ---------------------------------
# Column-level trust scoring
# ---------------------------------

def compute_column_trust_score(
    risk_score: float,
    label: str
) -> float:
    """
    Convert column risk score and label into trust score (0–100).

    Args:
        risk_score (float): Column risk score (0–1).
        label (str): Quality label.

    Returns:
        float: Trust score.
    """
    base_score = (1.0 - risk_score) * 100

    label_penalty = {
        "Clean": 0,
        "Noisy": 5,
        "Suspicious": 15,
        "High-Risk": 30
    }.get(label, 0)

    trust_score = max(0.0, base_score - label_penalty)
    return round(trust_score, 2)


# ---------------------------------
# Dataset-level readiness scoring
# ---------------------------------

def compute_dataset_readiness(
    column_scores: Dict[str, float]
) -> Dict[str, Any]:
    """
    Compute dataset readiness score and classification.

    Args:
        column_scores (Dict[str, float]): Column trust scores.

    Returns:
        Dict[str, Any]: Dataset readiness assessment.
    """
    if not column_scores:
        raise TrustScoreError("No column trust scores provided.")

    scores = list(column_scores.values())
    avg_score = sum(scores) / len(scores)

    if avg_score >= 85:
        readiness = "Ready for Analytics & ML"
    elif avg_score >= 70:
        readiness = "Ready with Caution"
    elif avg_score >= 50:
        readiness = "Limited Use Only"
    else:
        readiness = "Not Recommended for Use"

    return {
        "readiness_score": round(avg_score, 2),
        "readiness_label": readiness
    }


# ---------------------------------
# Full trust scoring pipeline
# ---------------------------------

def compute_trust_scores(
    quality_report: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Compute trust scores from quality intelligence output.

    Args:
        quality_report (Dict[str, Any]): Output of quality_engine.

    Returns:
        Dict[str, Any]: Trust scores at column and dataset level.
    """
    if "columns" not in quality_report:
        raise TrustScoreError("Invalid quality report structure.")

    column_trust = {}

    for col, info in quality_report["columns"].items():
        column_trust[col] = compute_column_trust_score(
            risk_score=info["risk_score"],
            label=info["label"]
        )

    dataset_readiness = compute_dataset_readiness(column_trust)

    return {
        "column_trust_scores": column_trust,
        "dataset_readiness": dataset_readiness
    }
