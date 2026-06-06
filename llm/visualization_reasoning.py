"""
llm/visualization_reasoning.py

Visualization Reasoning Engine

Purpose
-------
Explain WHY charts were selected.

Works with:
- chart_recommender.py
- chart_explainer.py
- OpenAI API
"""

from __future__ import annotations

from typing import List
from typing import Dict

from llm.prompt_templates import (
    VISUALIZATION_REASONING_PROMPT
)

from llm.openai_client import (
    generate_completion
)


def build_visualization_prompt(
    dataset_type: str,
    charts: List[Dict]
) -> str:

    return VISUALIZATION_REASONING_PROMPT.format(
        dataset_type=dataset_type,
        charts=charts
    )


def generate_visualization_reasoning(
    dataset_type: str,
    charts: List[Dict]
) -> str:

    prompt = build_visualization_prompt(
        dataset_type,
        charts
    )

    return generate_completion(prompt)


# ---------------------------------------
# Local Fallback
# ---------------------------------------

def generate_visualization_reasoning_local(
    charts: List[Dict]
) -> List[str]:

    explanations = []

    for chart in charts:

        chart_type = chart.get(
            "chart_type",
            "unknown"
        )

        title = chart.get(
            "title",
            chart_type
        )

        reason = chart.get(
            "reason",
            ""
        )

        explanations.append(
            f"{title}: {reason}"
        )

    return explanations


# ---------------------------------------
# Chart Narrative
# ---------------------------------------

def build_chart_story(
    chart: Dict
) -> str:

    chart_type = chart.get(
        "chart_type",
        "chart"
    )

    title = chart.get(
        "title",
        chart_type
    )

    reason = chart.get(
        "reason",
        ""
    )

    return (
        f"{title} was recommended because "
        f"{reason.lower()}"
    )


# ---------------------------------------
# TEST
# ---------------------------------------

if __name__ == "__main__":

    charts = [
        {
            "chart_type": "bar",
            "title": "Revenue by Region",
            "reason":
            "Compare regional performance."
        },
        {
            "chart_type": "scatter",
            "title": "Sales vs Profit",
            "reason":
            "Analyze correlation."
        }
    ]

    print(
        generate_visualization_reasoning_local(
            charts
        )
    )