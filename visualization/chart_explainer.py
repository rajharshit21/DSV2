"""
visualization/chart_explainer.py

DataSentinel AI
Chart Explanation Engine

Purpose
-------
Generate human-readable explanations
for recommended charts and produced
visualizations.

Used By
-------
- Visualization Studio
- Query Assistant
- AI Insights
- Visualization API

Example
-------
Input:
{
    "chart_type": "scatter",
    "x": "Sales",
    "y": "Profit"
}

Output:
"Scatter plot is recommended because it helps
identify correlation between Sales and Profit."
"""

from __future__ import annotations

from typing import Dict
from typing import List
from typing import Any


CHART_EXPLANATIONS = {

    "line": {
        "purpose":
        "Visualize trends over time.",

        "best_for":
        [
            "Time series",
            "Growth analysis",
            "Forecasting"
        ]
    },

    "bar": {
        "purpose":
        "Compare values across categories.",

        "best_for":
        [
            "Category comparison",
            "Ranking",
            "Top performers"
        ]
    },

    "histogram": {
        "purpose":
        "Analyze value distribution.",

        "best_for":
        [
            "Outlier detection",
            "Skewness",
            "Distribution analysis"
        ]
    },

    "scatter": {
        "purpose":
        "Identify relationships between variables.",

        "best_for":
        [
            "Correlation",
            "Anomaly detection",
            "Trend discovery"
        ]
    },

    "missingness": {
        "purpose":
        "Visualize data quality issues.",

        "best_for":
        [
            "Missing values",
            "Data cleaning",
            "Quality audits"
        ]
    },

    "boxplot": {
        "purpose":
        "Detect outliers and spread.",

        "best_for":
        [
            "Variance analysis",
            "Outlier detection"
        ]
    },

    "heatmap": {
        "purpose":
        "Visualize correlation matrices.",

        "best_for":
        [
            "Feature analysis",
            "Relationship discovery"
        ]
    }
}


# --------------------------------------------------
# SINGLE CHART EXPLANATION
# --------------------------------------------------

def explain_chart(
    recommendation: Dict[str, Any]
) -> Dict[str, Any]:

    chart_type = recommendation.get(
        "chart_type",
        "unknown"
    )

    metadata = CHART_EXPLANATIONS.get(
        chart_type,
        {}
    )

    return {
        "chart_type": chart_type,
        "title": recommendation.get(
            "title",
            chart_type.title()
        ),
        "purpose": metadata.get(
            "purpose",
            "No explanation available."
        ),
        "best_for": metadata.get(
            "best_for",
            []
        ),
        "reason": recommendation.get(
            "reason",
            ""
        )
    }


# --------------------------------------------------
# MULTIPLE CHARTS
# --------------------------------------------------

def explain_recommendations(
    recommendations: List[Dict]
) -> List[Dict]:

    explanations = []

    for recommendation in recommendations:

        explanations.append(
            explain_chart(
                recommendation
            )
        )

    return explanations


# --------------------------------------------------
# DATASET LEVEL EXPLANATION
# --------------------------------------------------

def generate_visualization_strategy(
    recommendations: List[Dict]
) -> Dict[str, Any]:

    strategy = []

    for chart in recommendations:

        chart_type = chart.get(
            "chart_type",
            "unknown"
        )

        title = chart.get(
            "title",
            chart_type.title()
        )

        strategy.append(
            f"{title} ({chart_type})"
        )

    return {
        "recommended_sequence":
        strategy,

        "summary":
        (
            "Charts are ordered from "
            "highest analytical value "
            "to exploratory visualizations."
        )
    }


# --------------------------------------------------
# NATURAL LANGUAGE GENERATOR
# --------------------------------------------------

def generate_chart_narrative(
    recommendation: Dict[str, Any]
) -> str:

    explanation = explain_chart(
        recommendation
    )

    chart_type = (
        explanation["chart_type"]
    )

    purpose = (
        explanation["purpose"]
    )

    reason = (
        explanation["reason"]
    )

    return (
        f"{chart_type.title()} chart is "
        f"recommended because {reason.lower()} "
        f"This visualization helps to "
        f"{purpose.lower()}"
    )


# --------------------------------------------------
# STREAMLIT HELPER
# --------------------------------------------------

def get_chart_card(
    recommendation: Dict[str, Any]
) -> Dict[str, Any]:

    explanation = explain_chart(
        recommendation
    )

    return {
        "title":
        explanation["title"],

        "chart_type":
        explanation["chart_type"],

        "purpose":
        explanation["purpose"],

        "reason":
        explanation["reason"]
    }


# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    sample = {
        "chart_type": "scatter",
        "title": "Sales vs Profit",
        "x": "Sales",
        "y": "Profit",
        "reason":
        "Relationship between variables detected."
    }

    print(
        explain_chart(sample)
    )

    print(
        generate_chart_narrative(
            sample
        )
    )