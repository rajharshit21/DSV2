"""
intelligence/query_engine.py

DataSentinel AI
Dataset Question Answering Engine

Purpose
-------
Allow users to ask questions
about the analyzed dataset.

Examples
--------
Why is Route_ID risky?

Which column has highest risk?

What is dataset readiness?

Show columns with missing values.
"""

from __future__ import annotations

from typing import Dict
from typing import Any

from intelligence.explanation_engine import (
    explain_column
)


class QueryEngine:

    def __init__(
        self,
        quality_report: Dict[str, Any],
        trust_report: Dict[str, Any]
    ):

        self.quality_report = quality_report
        self.trust_report = trust_report

    # -------------------------------------
    # Public Entry Point
    # -------------------------------------

    def ask(
        self,
        question: str
    ) -> str:

        question = question.lower().strip()

        if "readiness" in question:
            return self._dataset_readiness()

        if "highest risk" in question:
            return self._highest_risk_column()

        if "missing" in question:
            return self._missing_columns()

        return self._column_lookup(
            question
        )

    # -------------------------------------
    # Dataset Readiness
    # -------------------------------------

    def _dataset_readiness(
        self
    ) -> str:

        readiness = (
            self.trust_report.get(
                "dataset_readiness",
                {}
            )
        )

        score = readiness.get(
            "score",
            "N/A"
        )

        status = readiness.get(
            "status",
            "Unknown"
        )

        return (
            f"Dataset readiness score "
            f"is {score} ({status})."
        )

    # -------------------------------------
    # Highest Risk
    # -------------------------------------

    def _highest_risk_column(
        self
    ) -> str:

        columns = (
            self.quality_report.get(
                "columns",
                {}
            )
        )

        if not columns:

            return (
                "No column analysis available."
            )

        highest_column = max(
            columns,
            key=lambda col:
            columns[col].get(
                "risk_score",
                0
            )
        )

        score = (
            columns[highest_column]
            .get(
                "risk_score",
                0
            )
        )

        return (
            f"Highest risk column is "
            f"{highest_column} "
            f"(risk score {score:.3f})."
        )

    # -------------------------------------
    # Missing Columns
    # -------------------------------------

    def _missing_columns(
        self
    ) -> str:

        columns = (
            self.quality_report.get(
                "columns",
                {}
            )
        )

        problematic = []

        for name, report in columns.items():

            missing = report.get(
                "missing_percentage",
                0
            )

            if missing > 0:

                problematic.append(
                    f"{name} ({missing:.1f}%)"
                )

        if not problematic:

            return (
                "No missing values detected."
            )

        return (
            "Columns with missing values: "
            + ", ".join(problematic)
        )

    # -------------------------------------
    # Column Explanation
    # -------------------------------------

    def _column_lookup(
        self,
        question: str
    ) -> str:

        columns = (
            self.quality_report.get(
                "columns",
                {}
            )
        )

        for column_name in columns:

            if column_name.lower() in question:

                explanation = (
                    explain_column(
                        column_name,
                        columns[column_name]
                    )
                )

                response = [
                    f"{column_name}:"
                ]

                response.extend(
                    explanation["reasons"]
                )

                return "\n".join(
                    response
                )

        return (
            "I could not find a matching "
            "column in the dataset."
        )


# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    quality_report = {
        "columns": {
            "Route_ID": {
                "final_label": "risky",
                "risk_score": 0.81,
                "missing_percentage": 17
            },
            "Revenue": {
                "final_label": "good",
                "risk_score": 0.11
            }
        }
    }

    trust_report = {
        "dataset_readiness": {
            "score": 78,
            "status": "Good"
        }
    }

    engine = QueryEngine(
        quality_report,
        trust_report
    )

    print(
        engine.ask(
            "Why is Route_ID risky?"
        )
    )

    print(
        engine.ask(
            "What is dataset readiness?"
        )
    )

    print(
        engine.ask(
            "Which column has highest risk?"
        )
    )

import pandas as pd


def answer_query(
    question: str,
    dataset: pd.DataFrame,
    dataset_type: str = "general",
) -> str:
    """
    Streamlit Query Assistant entry point.

    Temporary V2 implementation until
    semantic retrieval and LLM reasoning
    are integrated.
    """

    question_lower = question.lower()

    # ----------------------------------
    # Basic Dataset Questions
    # ----------------------------------

    if "row" in question_lower:
        return f"Dataset contains {len(dataset)} rows."

    if "column" in question_lower:
        return (
            f"Dataset contains "
            f"{len(dataset.columns)} columns."
        )

    if "columns" in question_lower:
        return (
            "Available columns:\n\n"
            + ", ".join(dataset.columns)
        )

    if "missing" in question_lower:

        missing = (
            dataset.isna()
            .sum()
            .sort_values(
                ascending=False
            )
        )

        missing = missing[
            missing > 0
        ]

        if missing.empty:
            return (
                "No missing values found."
            )

        response = [
            "Columns with missing values:"
        ]

        for col, value in missing.items():

            response.append(
                f"- {col}: {value}"
            )

        return "\n".join(response)

    # ----------------------------------
    # Column Search
    # ----------------------------------

    for col in dataset.columns:

        if col.lower() in question_lower:

            return (
                f"Column '{col}' exists.\n\n"
                f"Datatype: "
                f"{dataset[col].dtype}\n"
                f"Missing Values: "
                f"{dataset[col].isna().sum()}\n"
                f"Unique Values: "
                f"{dataset[col].nunique()}"
            )

    # ----------------------------------
    # Default
    # ----------------------------------

    return (
        f"I understand your question:\n\n"
        f"'{question}'\n\n"
        f"Advanced semantic querying "
        f"will be available in V3."
    )