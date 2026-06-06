from typing import Dict, Any
import pandas as pd


class DataLoadError(Exception):
    """Raised when data loading fails."""


def load_csv(path: str) -> pd.DataFrame:
    """
    Load a CSV file safely.

    Args:
        path (str): Path to CSV file.

    Returns:
        pd.DataFrame: Loaded dataset.

    Raises:
        DataLoadError: If file cannot be loaded.
    """
    try:
        df = pd.read_csv(path)
        if df.empty:
            raise DataLoadError("CSV loaded but dataset is empty.")
        return df
    except Exception as e:
        raise DataLoadError(f"Failed to load CSV: {e}")


def load_excel(path: str, sheet_name: str | int = 0) -> pd.DataFrame:
    """
    Load an Excel file safely.

    Args:
        path (str): Path to Excel file.
        sheet_name (str | int): Sheet identifier.

    Returns:
        pd.DataFrame: Loaded dataset.
    """
    try:
        df = pd.read_excel(path, sheet_name=sheet_name)
        if df.empty:
            raise DataLoadError("Excel loaded but dataset is empty.")
        return df
    except Exception as e:
        raise DataLoadError(f"Failed to load Excel file: {e}")


def load_dataset(uploaded_file):
    """
    Streamlit UploadFile loader.
    """

    filename = uploaded_file.name.lower()

    try:

        if filename.endswith(".csv"):
            df = pd.read_csv(uploaded_file)

        elif filename.endswith(".xlsx"):
            df = pd.read_excel(uploaded_file)

        else:
            raise DataLoadError(
                f"Unsupported file type: {filename}"
            )

        if df.empty:
            raise DataLoadError(
                "Dataset is empty."
            )

        return df

    except Exception as e:
        raise DataLoadError(
            f"Failed to load dataset: {e}"
        )

def infer_schema(df: pd.DataFrame) -> Dict[str, Dict[str, Any]]:
    """
    Infer schema and metadata for each column.

    Args:
        df (pd.DataFrame): Input dataset.

    Returns:
        Dict[str, Dict]: Column metadata.
    """
    schema = {}

    for col in df.columns:
        series = df[col]

        schema[col] = {
            "inferred_dtype": str(series.dtype),
            "non_null_count": int(series.notna().sum()),
            "null_count": int(series.isna().sum()),
            "unique_count": int(series.nunique(dropna=True)),
            "sample_values": series.dropna().head(5).tolist()
        }

    return schema
