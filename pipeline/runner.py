"""Orchestrates the DataSentinel analysis pipeline."""

from __future__ import annotations

from typing import Any, Dict
import math

import numpy as np
import pandas as pd

from core.drift.drift_detector import detect_drift
from core.ingestion.schema_detector import detect_schema
from core.missingness.missingness import analyze_missingness
from core.profiling.profiler import profile_dataframe
from core.recommendation.recommender import generate_recommendations
from core.scoring.trust_score import compute_trust_scores
from core.semantics.nlp_analysis import semantic_analysis
from core.validation.structural_checks import validate_dataframe
from intelligence.quality_engine import run_quality_engine


def _build_validation_rules(schema: Dict[str, Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    """Convert inferred schema metadata into structural validation rules."""
    rules: Dict[str, Dict[str, Any]] = {}

    for column, metadata in schema.items():
        dtype = metadata.get("dtype")

        if dtype in {"integer", "float"}:
            rules[column] = {"type": "numeric"}
        elif dtype == "datetime":
            rules[column] = {"type": "datetime"}
        else:
            rules[column] = {"type": "categorical"}

    return rules


def _safe_semantic_analysis(df: pd.DataFrame) -> Dict[str, Any]:
    """Run semantic analysis while keeping the primary pipeline resilient."""
    try:
        return semantic_analysis(df)
    except ValueError:
        return {
            "text_columns": [],
            "column_name_similarity": {},
            "text_quality": {},
            "redundant_text_columns": [],
        }


def _run_missingness(df: pd.DataFrame) -> Dict[str, Dict[str, Any]]:
    """Analyze missingness for each column in the DataFrame."""
    report: Dict[str, Dict[str, Any]] = {}

    for column in df.columns:
        report[column] = analyze_missingness(df, column)

    return report


def _find_time_column(schema: Dict[str, Dict[str, Any]]) -> str | None:
    """Choose a datetime-like column for drift analysis, when one exists."""
    for column, metadata in schema.items():
        if metadata.get("dtype") == "datetime":
            return column

        if metadata.get("semantic_type") == "date":
            return column

    return None


def _run_drift(df: pd.DataFrame, schema: Dict[str, Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    """Run drift detection only when the dataset has a usable time column."""
    time_column = _find_time_column(schema)

    if time_column is None:
        return {}

    try:
        return detect_drift(df, time_column)
    except Exception:
        return {}


def _json_safe(value: Any) -> Any:
    """Recursively convert NumPy/pandas scalars and non-finite floats for JSON."""
    if isinstance(value, dict):
        return {key: _json_safe(item) for key, item in value.items()}

    if isinstance(value, list):
        return [_json_safe(item) for item in value]

    if isinstance(value, tuple):
        return [_json_safe(item) for item in value]

    if isinstance(value, np.generic):
        return _json_safe(value.item())

    if isinstance(value, float) and not math.isfinite(value):
        return None

    return value


def run_pipeline_from_df(df: pd.DataFrame) -> Dict[str, Any]:
    """Run the full DataSentinel analysis workflow for an uploaded dataset."""
    if df is None or df.empty:
        raise ValueError("Input DataFrame is empty or None.")

    schema = detect_schema(df)
    validation_rules = _build_validation_rules(schema)
    profiling_report = profile_dataframe(df)
    structural_report = validate_dataframe(df, validation_rules)
    semantic_report = _safe_semantic_analysis(df)
    missingness_report = _run_missingness(df)
    drift_report = _run_drift(df, schema)

    quality_report = run_quality_engine(
        df=df,
        profiling_report=profiling_report,
        structural_report=structural_report,
        semantic_report=semantic_report,
        missingness_report=missingness_report,
        drift_report=drift_report,
    )
    trust_report = compute_trust_scores(quality_report)
    recommendations = generate_recommendations(quality_report, trust_report)

    return _json_safe({
        "schema": schema,
        "profiling_report": profiling_report,
        "structural_report": structural_report,
        "semantic_report": semantic_report,
        "missingness_report": missingness_report,
        "drift_report": drift_report,
        "quality_report": quality_report,
        "trust_report": trust_report,
        "recommendations": recommendations,
        "dataset_readiness": trust_report["dataset_readiness"],
    })
