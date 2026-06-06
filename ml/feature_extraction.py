from typing import Dict, Any
import pandas as pd


def extract_features_for_column(
    column: str,
    profiling: Dict[str, Any],
    missingness: Dict[str, Any],
    drift: Dict[str, Any],
    structural: Dict[str, Any],
    semantics: Dict[str, Any]
) -> Dict[str, float]:
    """
    Extract ML features for a single column.

    Returns:
        Dict[str, float]: Feature vector.
    """

    features = {}

    # ---- Profiling features ----
    prof_metrics = profiling.get(column, {}).get("metrics", {})
    features["skewness"] = prof_metrics.get("skewness", 0.0)
    features["kurtosis"] = prof_metrics.get("kurtosis", 0.0)
    features["outlier_ratio"] = prof_metrics.get("outlier_ratio", 0.0)
    features["range_ratio"] = prof_metrics.get("range_ratio", 0.0)

    # ---- Missingness features ----
    miss = missingness.get(column, {})
    features["missing_rate"] = miss.get("missing_rate", 0.0)
    features["missing_dependency"] = miss.get("dependency_correlation", 0.0)
    features["missing_shift"] = miss.get("distribution_shift", 0.0)

    # ---- Drift features ----
    drift_col = drift.get(column, {})
    features["drift_score"] = drift_col.get("drift_score", 0.0)

    # ---- Structural features ----
    struct = structural.get(column, {})
    structural_violations = sum(
        v for v in struct.values() if isinstance(v, int)
    )
    features["structural_violations"] = float(structural_violations)

    # ---- Semantic features ----
    redundancy_penalty = 0.0
    for a, b, _ in semantics.get("redundant_text_columns", []):
        if column in (a, b):
            redundancy_penalty = 1.0
            break
    features["semantic_redundancy"] = redundancy_penalty

    return features


def build_feature_matrix(
    df: pd.DataFrame,
    profiling: Dict[str, Any],
    missingness: Dict[str, Any],
    drift: Dict[str, Any],
    structural: Dict[str, Any],
    semantics: Dict[str, Any]
) -> pd.DataFrame:
    """
    Build ML feature matrix for all columns.

    Returns:
        pd.DataFrame: Feature matrix (columns as rows).
    """
    rows = []

    for col in df.columns:
        feature_row = extract_features_for_column(
            column=col,
            profiling=profiling,
            missingness=missingness,
            drift=drift,
            structural=structural,
            semantics=semantics
        )
        feature_row["column"] = col
        rows.append(feature_row)

    return pd.DataFrame(rows).set_index("column")
