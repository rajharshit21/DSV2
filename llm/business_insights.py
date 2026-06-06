"""
llm/business_insights.py

Business Intelligence Layer

Purpose
-------
Transform technical findings
into business language.

Works with:
- OpenAI
- Local fallback mode
"""

from __future__ import annotations

from typing import Dict
from typing import List

from llm.prompt_templates import (
    BUSINESS_INSIGHT_PROMPT
)

from llm.openai_client import (
    generate_completion
)


def build_business_context(
    dataset_type: str,
    insights: List[str],
    metrics: Dict
) -> str:

    return BUSINESS_INSIGHT_PROMPT.format(
        dataset_type=dataset_type,
        metrics=metrics,
        insights="\n".join(insights)
    )


def generate_business_insights(
    dataset_type: str,
    insights: List[str],
    metrics: Dict
) -> str:

    prompt = build_business_context(
        dataset_type,
        insights,
        metrics
    )

    return generate_completion(prompt)


# ----------------------------------------
# Fallback Mode
# ----------------------------------------

def generate_business_insights_local(
    dataset_type: str,
    insights: List[str]
) -> str:

    output = []

    output.append(
        f"Dataset classified as {dataset_type}."
    )

    output.append(
        "Several operational insights were identified."
    )

    output.extend(insights[:5])

    output.append(
        "Recommended action is to prioritize high-risk areas and improve trust scores."
    )

    return "\n".join(output)


# ----------------------------------------
# TEST
# ----------------------------------------

if __name__ == "__main__":

    sample = generate_business_insights_local(
        "sales",
        [
            "Revenue concentration detected",
            "Missing customer IDs",
            "High trust score overall"
        ]
    )

    print(sample)