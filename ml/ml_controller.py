"""
ml/ml_controller.py

DataSentinel AI
Machine Learning Orchestration Layer

Purpose
-------
- Controls when ML should run
- Prevents invalid training
- Handles fallback logic
- Routes prediction requests
- Keeps pipeline stable

Used By
-------
pipeline/runner.py

Flow
----
Feature Matrix
    ↓
Validate Labels
    ↓
Train Model (if possible)
    ↓
Predict Risk Labels
    ↓
Return Predictions
"""

from __future__ import annotations

import pandas as pd

from typing import Dict
from typing import Any
from typing import Optional

from ml.model import (
    train_model,
    predict_labels
)


MIN_TRAINING_SAMPLES = 25
MIN_CLASS_COUNT = 2


def validate_training_conditions(
    X: pd.DataFrame,
    labels: list
) -> tuple[bool, str]:
    """
    Determines whether ML can run.

    Returns
    -------
    (True, "")
        if training can proceed

    (False, reason)
        if ML should be skipped
    """

    if X is None or X.empty:
        return False, "Feature matrix is empty"

    if labels is None:
        return False, "Labels missing"

    if len(labels) < MIN_TRAINING_SAMPLES:
        return (
            False,
            f"Insufficient samples ({len(labels)})"
        )

    unique_classes = len(set(labels))

    if unique_classes < MIN_CLASS_COUNT:
        return (
            False,
            "Only one class present"
        )

    return True, ""


def build_training_labels(
    initial_quality_report: Dict[str, Any]
) -> list:
    """
    Creates ML labels from rule engine output.

    Example:
    --------
    Clean
    Noisy
    Suspicious
    High-Risk
    """

    labels = []

    columns = initial_quality_report.get(
        "columns",
        {}
    )

    for _, report in columns.items():

        label = report.get(
            "final_label",
            "Clean"
        )

        labels.append(label)

    return labels


def run_ml_if_possible(
    X: pd.DataFrame,
    initial_quality_report: Dict[str, Any]
) -> Optional[Dict[str, Any]]:
    """
    Main controller function.

    Returns
    -------
    ML predictions

    OR

    None
    """

    try:

        labels = build_training_labels(
            initial_quality_report
        )

        valid, reason = (
            validate_training_conditions(
                X,
                labels
            )
        )

        if not valid:

            print(
                f"[ML Controller] Skipping ML: "
                f"{reason}"
            )

            return None

        model = train_model(
            X,
            labels
        )

        predictions = predict_labels(
            model,
            X
        )

        return predictions

    except Exception as exc:

        print(
            "[ML Controller] Error:",
            str(exc)
        )

        return None


def get_ml_status(
    X: pd.DataFrame,
    quality_report: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Diagnostic helper.

    Useful for:
    - API responses
    - Debugging
    - Streamlit dashboards
    """

    labels = build_training_labels(
        quality_report
    )

    valid, reason = (
        validate_training_conditions(
            X,
            labels
        )
    )

    return {
        "ml_available": valid,
        "sample_count": len(labels),
        "class_count": len(
            set(labels)
        ),
        "reason": reason
    }


# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    X = pd.DataFrame(
        {
            "missingness": [0, 1, 2, 3],
            "risk_score": [0.1, 0.3, 0.8, 0.9]
        }
    )

    report = {
        "columns": {
            "A": {
                "final_label": "Clean"
            },
            "B": {
                "final_label": "Noisy"
            },
            "C": {
                "final_label": "Suspicious"
            },
            "D": {
                "final_label": "High-Risk"
            }
        }
    }

    print(
        get_ml_status(
            X,
            report
        )
    )