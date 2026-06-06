"""
core/ingestion/schema_detector.py

DataSentinel AI
Schema Detection & Column Intelligence Engine

Purpose:
- Infer dataset schema
- Detect column types
- Detect semantic categories
- Generate metadata for downstream modules

Used By:
- dataset_classifier.py
- chart_recommender.py
- workflow_router.py
- profiling/profiler.py
"""

from __future__ import annotations

import pandas as pd

from typing import Dict
from typing import Any


SEMANTIC_PATTERNS = {
    "date": [
        "date",
        "created",
        "updated",
        "timestamp",
        "time"
    ],
    "id": [
        "id",
        "identifier",
        "uuid",
        "key"
    ],
    "email": [
        "email",
        "mail"
    ],
    "phone": [
        "phone",
        "mobile",
        "contact"
    ],
    "amount": [
        "amount",
        "price",
        "cost",
        "revenue",
        "sales",
        "profit"
    ],
    "location": [
        "city",
        "country",
        "state",
        "region",
        "address"
    ]
}


def detect_semantic_type(column_name: str) -> str:
    """
    Infer semantic meaning from column name.

    Example:
    --------
    Order_Date -> date
    Customer_ID -> id
    Revenue -> amount
    """

    column_name = column_name.lower()

    for semantic_type, keywords in SEMANTIC_PATTERNS.items():

        for keyword in keywords:

            if keyword in column_name:
                return semantic_type

    return "unknown"


def detect_dtype(series: pd.Series) -> str:
    """
    Detect physical datatype.
    """

    if pd.api.types.is_datetime64_any_dtype(series):
        return "datetime"

    if pd.api.types.is_integer_dtype(series):
        return "integer"

    if pd.api.types.is_float_dtype(series):
        return "float"

    if pd.api.types.is_bool_dtype(series):
        return "boolean"

    return "string"


def detect_column_schema(
    column_name: str,
    series: pd.Series
) -> Dict[str, Any]:
    """
    Generate schema metadata for a single column.
    """

    return {
        "column_name": column_name,
        "dtype": detect_dtype(series),
        "semantic_type": detect_semantic_type(
            column_name
        ),
        "missing_values": int(
            series.isnull().sum()
        ),
        "missing_percentage": round(
            (
                series.isnull().mean()
                * 100
            ),
            2
        ),
        "unique_values": int(
            series.nunique(
                dropna=True
            )
        )
    }


def infer_schema(
    df: pd.DataFrame
) -> Dict[str, Dict[str, Any]]:
    """
    Main schema inference function.

    Returns:
    --------
    {
        "Order_ID": {...},
        "Revenue": {...}
    }
    """

    schema = {}

    for column in df.columns:

        schema[column] = detect_column_schema(
            column,
            df[column]
        )

    return schema


def generate_dataset_metadata(
    df: pd.DataFrame
) -> Dict[str, Any]:
    """
    Dataset-level metadata.

    Used by:
    - Dataset Classifier
    - Chart Recommender
    - Workflow Router
    """

    schema = infer_schema(df)

    numeric_columns = []
    categorical_columns = []
    datetime_columns = []

    for column, info in schema.items():

        dtype = info["dtype"]

        if dtype in ["integer", "float"]:
            numeric_columns.append(column)

        elif dtype == "datetime":
            datetime_columns.append(column)

        else:
            categorical_columns.append(column)

    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "numeric_columns": numeric_columns,
        "categorical_columns": categorical_columns,
        "datetime_columns": datetime_columns,
        "schema": schema
    }


# -------------------------------------------------------
# TEST
# -------------------------------------------------------

if __name__ == "__main__":

    sample = pd.DataFrame(
        {
            "Order_ID": [1, 2, 3],
            "Order_Date": [
                "2025-01-01",
                "2025-01-02",
                "2025-01-03"
            ],
            "Revenue": [
                100,
                200,
                300
            ]
        }
    )

    metadata = generate_dataset_metadata(
        sample
    )

def detect_schema(
    df: pd.DataFrame
) -> Dict[str, Dict[str, Any]]:
    """
    Public interface used by frontend pages.

    Alias for infer_schema().
    """

    return infer_schema(df)

   
    