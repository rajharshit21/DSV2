from llm.openai_client import generate_completion


def generate_dataset_summary(
    dataset_type,
    insights,
    trust_report,
):

    prompt = f"""
Dataset Type:
{dataset_type}

Insights:
{insights}

Trust Report:
{trust_report}

Generate an executive summary.
"""
    return generate_completion(prompt)