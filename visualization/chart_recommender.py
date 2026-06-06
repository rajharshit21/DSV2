"""
visualization/chart_recommender.py

DataSentinel AI
Chart Recommendation Engine

Purpose
-------
Recommend charts based on:

- Dataset structure
- Column types
- Dataset domain
- User goal

Used By
-------
Visualization Studio
Visualization API
Query Engine
"""

from __future__ import annotations

import pandas as pd

from typing import List
from typing import Dict


def recommend_charts(
    df: pd.DataFrame,
    dataset_type: str = "general",
    user_goal: str = "visualization"
) -> List[Dict]:

    recommendations = []

    numeric_columns = (
        df.select_dtypes(
            include="number"
        )
        .columns
        .tolist()
    )

    categorical_columns = (
        df.select_dtypes(
            include="object"
        )
        .columns
        .tolist()
    )

    date_columns = [
        col
        for col in df.columns
        if "date" in col.lower()
        or "time" in col.lower()
    ]

    # --------------------------------
    # Time Series
    # --------------------------------

    if date_columns and numeric_columns:

        recommendations.append({
            "chart_type": "line",
            "priority": "high",
            "title": "Trend Analysis",
            "x": date_columns[0],
            "y": numeric_columns[0],
            "reason":
            "Time-based data detected."
        })

    # --------------------------------
    # Categorical Comparison
    # --------------------------------

    if categorical_columns and numeric_columns:

        recommendations.append({
            "chart_type": "bar",
            "priority": "high",
            "title": "Category Comparison",
            "x": categorical_columns[0],
            "y": numeric_columns[0],
            "reason":
            "Compare values across categories."
        })

    # --------------------------------
    # Distribution
    # --------------------------------

    if numeric_columns:

        recommendations.append({
            "chart_type": "histogram",
            "priority": "medium",
            "title": "Distribution Analysis",
            "column": numeric_columns[0],
            "reason":
            "Understand spread and skewness."
        })

    # --------------------------------
    # Correlation
    # --------------------------------

    if len(numeric_columns) >= 2:

        recommendations.append({
            "chart_type": "scatter",
            "priority": "medium",
            "title": "Correlation Analysis",
            "x": numeric_columns[0],
            "y": numeric_columns[1],
            "reason":
            "Analyze relationships."
        })

    # --------------------------------
    # Missing Values
    # --------------------------------

    recommendations.append({
        "chart_type": "missingness",
        "priority": "high",
        "title": "Missing Value Audit",
        "reason":
        "Evaluate dataset quality."
    })

    return recommendations