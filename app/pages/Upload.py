import pandas as pd
import streamlit as st

from core.ingestion.loader import load_dataset
from core.ingestion.input_validator import validate_upload
from core.ingestion.schema_detector import detect_schema

from intelligence.dataset_classifier import classify_dataset

from app.utils.ui import load_css

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st

from config.settings import get_app_name

load_css()

st.set_page_config(
    page_title="Upload Dataset",
    page_icon="📂",
    layout="wide",
)

st.title("📂 Upload Dataset")

st.markdown(
    """
    Upload a CSV or Excel dataset to begin analysis.
    """
)

uploaded_file = st.file_uploader(
    "Choose Dataset",
    type=["csv", "xlsx"],
)

if uploaded_file is None:
    st.info("Awaiting dataset upload...")
    st.stop()

validation = validate_upload(uploaded_file)

if not validation["valid"]:
    st.error(validation["message"])
    st.stop()

try:

    df = load_dataset(uploaded_file)

    dataset_info = classify_dataset(df)
    dataset_type = dataset_info.get(
        "dataset_type",
        "general"
    )
    dataset_confidence = dataset_info.get(
        "confidence",
        0.0
    )

    schema = detect_schema(df)

    st.session_state.df = df
    st.session_state.dataset_type = dataset_type
    st.session_state.dataset_info = dataset_info
    st.session_state.dataset_confidence = dataset_confidence
    st.session_state.schema = schema
    st.session_state.uploaded_filename = uploaded_file.name

    st.success(
        f"Dataset loaded successfully."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Rows",
        f"{df.shape[0]:,}"
    )

    col2.metric(
        "Columns",
        df.shape[1]
    )

    col3.metric(
        "Dataset Type",
        dataset_type.title(),
        delta=f"{dataset_confidence:.0%} confidence"
    )

    st.dataframe(
        df.head(20),
        width="stretch"
    )

except Exception as exc:

    st.exception(exc)