"""
llm/prompt_templates.py

Central prompt repository for DataSentinel AI.

Purpose
-------
- Standardize prompts
- Reduce duplication
- Improve maintainability
- Allow future prompt versioning
"""

from __future__ import annotations


DATASET_SUMMARY_PROMPT = """
You are a Senior Data Analyst.

Dataset Type:
{dataset_type}

Insights:
{insights}

Trust Report:
{trust_report}

Generate:

1. Executive Summary
2. Key Findings
3. Risks
4. Opportunities
5. Recommended Next Steps

Keep response concise and professional.
"""


BUSINESS_INSIGHT_PROMPT = """
You are a Business Intelligence Consultant.

Dataset Type:
{dataset_type}

Dataset Metrics:
{metrics}

Insights:
{insights}

Generate:

1. Business Interpretation
2. Operational Impact
3. Strategic Recommendations
4. Growth Opportunities

Return professional business insights.
"""


VISUALIZATION_REASONING_PROMPT = """
You are a Data Visualization Expert.

Dataset Type:
{dataset_type}

Recommended Charts:
{charts}

Explain:

1. Why each chart is useful
2. What business question it answers
3. What decisions it supports

Use simple language.
"""


QUERY_ASSISTANT_PROMPT = """
You are DataSentinel AI.

Dataset Context:
{dataset_context}

User Question:
{question}

Provide:

- Direct answer
- Supporting evidence
- Relevant column references

Be concise and factual.
"""


ROOT_CAUSE_PROMPT = """
You are a Data Quality Engineer.

Column Analysis:
{column_analysis}

Explain:

1. Root cause of issue
2. Impact
3. Severity
4. Fix recommendation

Return structured explanation.
"""