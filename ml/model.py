from typing import Dict, Any
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report


class MLModelError(Exception):
    """Raised when ML training or inference fails."""
    pass


# -----------------------------------
# Supervised learning (preferred)
# -----------------------------------

def train_quality_classifier(
    X: pd.DataFrame,
    y: pd.Series
) -> Pipeline:
    """
    Train supervised classifier for data quality states.

    Args:
        X (pd.DataFrame): Feature matrix.
        y (pd.Series): Quality labels.

    Returns:
        Pipeline: Trained ML pipeline.
    """
    if X.empty or y.empty:
        raise MLModelError("Training data is empty.")

    pipeline = Pipeline(
        steps=[
            ("scaler", StandardScaler()),
            ("model", RandomForestClassifier(
                n_estimators=200,
                random_state=42,
                class_weight="balanced"
            ))
        ]
    )

    pipeline.fit(X, y)
    return pipeline


def evaluate_classifier(
    model: Pipeline,
    X: pd.DataFrame,
    y: pd.Series
) -> str:
    """
    Evaluate trained classifier.

    Returns:
        str: Classification report.
    """
    predictions = model.predict(X)
    return classification_report(y, predictions)


# -----------------------------------
# Unsupervised learning (fallback)
# -----------------------------------

def cluster_quality_patterns(
    X: pd.DataFrame,
    n_clusters: int = 4
) -> Pipeline:
    """
    Cluster data quality patterns when labels are unavailable.

    Returns:
        Pipeline: Clustering pipeline.
    """
    if X.empty:
        raise MLModelError("Feature matrix is empty.")

    pipeline = Pipeline(
        steps=[
            ("scaler", StandardScaler()),
            ("cluster", KMeans(
                n_clusters=n_clusters,
                random_state=42
            ))
        ]
    )

    pipeline.fit(X)
    return pipeline
