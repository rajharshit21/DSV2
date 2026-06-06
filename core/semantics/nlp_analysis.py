from typing import Dict, Any, List, Tuple
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class SemanticAnalysisError(Exception):
    """Raised when semantic analysis fails."""
    pass


def identify_text_columns(df: pd.DataFrame, min_unique_ratio: float = 0.1) -> List[str]:
    """
    Identify text-like columns using heuristic rules.

    Args:
        df (pd.DataFrame): Input dataset.
        min_unique_ratio (float): Threshold to detect free text.

    Returns:
        List[str]: Names of text columns.
    """
    text_cols = []

    for col in df.columns:
        series = df[col].dropna()

        if series.empty:
            continue

        if series.dtype == object:
            unique_ratio = series.nunique() / len(series)
            avg_length = series.astype(str).str.len().mean()

            if unique_ratio >= min_unique_ratio and avg_length > 5:
                text_cols.append(col)

    return text_cols


def analyze_column_names(columns: List[str]) -> Dict[str, List[str]]:
    """
    Analyze semantic similarity between column names.

    Args:
        columns (List[str]): Column names.

    Returns:
        Dict[str, List[str]]: Similar column name groups.
    """
    processed = [c.replace("_", " ").lower() for c in columns]

    vectorizer = TfidfVectorizer()
    tfidf = vectorizer.fit_transform(processed)
    similarity = cosine_similarity(tfidf)

    groups = {}

    for i, col in enumerate(columns):
        similar = [
            columns[j]
            for j in range(len(columns))
            if i != j and similarity[i, j] > 0.7
        ]
        if similar:
            groups[col] = similar

    return groups


def analyze_text_quality(series: pd.Series) -> Dict[str, float]:
    """
    Compute quality signals for a text column.

    Args:
        series (pd.Series): Text column.

    Returns:
        Dict[str, float]: Text quality metrics.
    """
    text = series.dropna().astype(str)

    if text.empty:
        return {}

    lengths = text.str.len()

    return {
        "avg_length": float(lengths.mean()),
        "empty_ratio": float((lengths == 0).sum() / len(text)),
        "duplicate_ratio": float(1 - text.nunique() / len(text))
    }


def detect_redundant_text_columns(
    df: pd.DataFrame, text_columns: List[str]
) -> List[Tuple[str, str, float]]:
    """
    Detect semantically redundant text columns.

    Args:
        df (pd.DataFrame): Input dataset.
        text_columns (List[str]): Text columns.

    Returns:
        List[Tuple]: Pairs of redundant columns with similarity score.
    """
    if len(text_columns) < 2:
        return []

    combined_text = []
    col_map = []

    for col in text_columns:
        sample = df[col].dropna().astype(str).head(100).tolist()
        combined_text.append(" ".join(sample))
        col_map.append(col)

    vectorizer = TfidfVectorizer(max_features=500)
    tfidf = vectorizer.fit_transform(combined_text)
    similarity = cosine_similarity(tfidf)

    redundant_pairs = []

    for i in range(len(col_map)):
        for j in range(i + 1, len(col_map)):
            if similarity[i, j] > 0.8:
                redundant_pairs.append(
                    (col_map[i], col_map[j], float(similarity[i, j]))
                )

    return redundant_pairs


def semantic_analysis(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Perform full semantic analysis on dataset.

    Args:
        df (pd.DataFrame): Input dataset.

    Returns:
        Dict[str, Any]: Semantic understanding report.
    """
    if df is None or df.empty:
        raise SemanticAnalysisError("Input DataFrame is empty or None.")

    report = {}

    text_columns = identify_text_columns(df)
    report["text_columns"] = text_columns

    report["column_name_similarity"] = analyze_column_names(df.columns.tolist())

    text_quality = {}
    for col in text_columns:
        text_quality[col] = analyze_text_quality(df[col])

    report["text_quality"] = text_quality

    report["redundant_text_columns"] = detect_redundant_text_columns(
        df, text_columns
    )

    return report
