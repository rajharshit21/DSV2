from typing import Dict, Any, List


class RecommendationError(Exception):
    """Raised when recommendation generation fails."""
    pass


def recommend_for_column(
    column: str,
    quality_info: Dict[str, Any],
    trust_score: float
) -> Dict[str, Any]:
    """
    Generate recommendation for a single column.

    Args:
        column (str): Column name.
        quality_info (Dict): Output from quality_engine for column.
        trust_score (float): Column trust score.

    Returns:
        Dict[str, Any]: Recommendation object.
    """
    label = quality_info.get("label")
    reasons = quality_info.get("reasons", [])

    actions: List[str] = []

    if label == "Clean":
        actions.append("No action required; column is reliable.")

    elif label == "Noisy":
        actions.append("Consider basic cleaning (e.g., normalization or smoothing).")
        actions.append("Review minor inconsistencies flagged by the system.")

    elif label == "Suspicious":
        actions.append("Avoid automated imputation.")
        actions.append("Manually verify data source or collection process.")
        actions.append("Use column with caution in analytics or ML.")

    elif label == "High-Risk":
        actions.append("Do not use column for modeling or decision-making.")
        actions.append("Investigate data generation and logging pipeline.")
        actions.append("Consider excluding column after manual validation.")

    else:
        raise RecommendationError(f"Unknown quality label: {label}")

    return {
        "column": column,
        "quality_label": label,
        "trust_score": trust_score,
        "reasons": reasons,
        "recommended_actions": actions
    }


def generate_recommendations(
    quality_report: Dict[str, Any],
    trust_report: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Generate recommendations for all columns.

    Args:
        quality_report (Dict): Output of quality_engine.
        trust_report (Dict): Output of trust_score module.

    Returns:
        Dict[str, Any]: Recommendation summary.
    """
    if "columns" not in quality_report:
        raise RecommendationError("Invalid quality report structure.")

    if "column_trust_scores" not in trust_report:
        raise RecommendationError("Invalid trust report structure.")

    column_recommendations = {}

    for column, quality_info in quality_report["columns"].items():
        trust_score = trust_report["column_trust_scores"].get(column, 0.0)

        column_recommendations[column] = recommend_for_column(
            column=column,
            quality_info=quality_info,
            trust_score=trust_score
        )

    return {
        "column_recommendations": column_recommendations,
        "note": (
            "All recommendations are advisory. "
            "Human validation is required before applying changes."
        )
    }
