"""
intelligence/explanation_engine.py

DataSentinel AI
Explanation Engine

Purpose
-------
Explain WHY a column received
its final quality label.

Used By
-------
- AI Insights
- Query Engine
- Streamlit Dashboard
- API Layer
"""

from __future__ import annotations

from typing import Dict
from typing import Any


def explain_column(
    column_name: str,
    column_report: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Generate human-readable explanation
    for a single column.
    """

    reasons = []

    missing_percentage = column_report.get(
        "missing_percentage",
        0
    )

    risk_score = column_report.get(
        "risk_score",
        0
    )

    final_label = column_report.get(
        "final_label",
        "unknown"
    )

    ml_label = column_report.get(
        "ml_label"
    )

    ml_confidence = column_report.get(
        "ml_confidence"
    )

    if missing_percentage > 0:

        reasons.append(
            f"{missing_percentage:.2f}% missing values detected"
        )

    if risk_score >= 0.75:

        reasons.append(
            "Very high risk score"
        )

    elif risk_score >= 0.50:

        reasons.append(
            "Moderate risk score"
        )

    elif risk_score >= 0.25:

        reasons.append(
            "Minor quality concerns"
        )

    if ml_label:

        reasons.append(
            f"ML classified column as '{ml_label}'"
        )

    if ml_confidence is not None:

        reasons.append(
            f"ML confidence {ml_confidence:.2%}"
        )

    if not reasons:

        reasons.append(
            "No significant quality issues detected"
        )

    return {
        "column": column_name,
        "final_label": final_label,
        "risk_score": risk_score,
        "reasons": reasons
    }


def explain_dataset(
    quality_report: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Generate dataset-level explanations.
    """

    explanations = []

    columns = quality_report.get(
        "columns",
        {}
    )

    risky_columns = []

    for column_name, report in columns.items():

        label = report.get(
            "final_label",
            ""
        ).lower()

        if label in [
            "risky",
            "high-risk",
            "noisy",
            "suspicious"
        ]:
            risky_columns.append(
                column_name
            )

    if risky_columns:

        explanations.append(
            f"{len(risky_columns)} columns require attention."
        )

    else:

        explanations.append(
            "No major quality risks detected."
        )

    return {
        "summary": explanations,
        "risky_columns": risky_columns
    }


def generate_column_explanations(
    quality_report: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Generate explanations
    for all columns.
    """

    results = {}

    columns = quality_report.get(
        "columns",
        {}
    )

    for column_name, report in columns.items():

        results[column_name] = (
            explain_column(
                column_name,
                report
            )
        )

    return results


# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    sample = {
        "final_label": "risky",
        "missing_percentage": 28,
        "risk_score": 0.84,
        "ml_label": "Suspicious",
        "ml_confidence": 0.91
    }

    print(
        explain_column(
            "Order_Date",
            sample
        )
    )