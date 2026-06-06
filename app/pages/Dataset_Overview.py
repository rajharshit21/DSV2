import streamlit as st
from pipeline.runner import run_pipeline_from_df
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
    page_title="Dataset Overview",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Dataset Overview")


import pandas as pd


def build_profile_dataframe(profile_report):

    rows = []

    for column, result in profile_report.items():

        if "health" not in result:
            continue

        metrics = result["metrics"]
        health = result["health"]

        rows.append(
            {
                "Column": column,
                "Health Score":
                    round(
                        health["health_score"] * 100,
                        1
                    ),
                "Status":
                    health["label"],
                "Outlier %":
                    round(
                        metrics["outlier_ratio"] * 100,
                        2
                    ),
                "Mean":
                    round(
                        metrics["mean"],
                        2
                    ),
                "Std":
                    round(
                        metrics["std"],
                        2
                    ),
            }
        )

    return pd.DataFrame(rows)




if "df" not in st.session_state or st.session_state.df is None:

    st.warning(
        "Upload a dataset first."
    )

    st.stop()

df = st.session_state.df

if st.button(
    "Run Dataset Assessment",
    width="stretch"
):

    with st.spinner(
        "Analyzing dataset..."
    ):
        result = run_pipeline_from_df(df)
        st.session_state.overview_result = result
        st.session_state.profile = result.get(
            "profiling_report",
            {}
        )
        st.session_state.trust = result.get(
            "trust_report",
            {}
        )




profile = st.session_state.get(
    "profile"
)

trust = st.session_state.get(
    "trust"
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Rows",
    f"{df.shape[0]:,}"
)

col2.metric(
    "Columns",
    df.shape[1]
)

col3.metric(
    "Missing %",
    round(
        (
            df.isna()
            .sum()
            .sum()
            /
            (
                df.shape[0]
                * df.shape[1]
            )
        )
        * 100,
        2
    )
)

if trust:

    col4.metric(
        "Trust Score",
        round(
            trust.get(
            "dataset_readiness",
                {}
            ).get(
                "readiness_score",
                0
            ),
            2
        )
    )

st.divider()

st.subheader(
    "Data Preview"
)

st.dataframe(
    df.head(50),
    width="stretch"
)

if trust:

    readiness = (
        trust
        .get(
            "dataset_readiness",
            {}
        )
        .get(
            "readiness_label",
            "Unknown"
        )
    )

    st.success(
        f"Dataset Readiness: {readiness}"
    )

if trust:

    readiness = (
        trust
        .get(
            "dataset_readiness",
            {}
        )
        .get(
            "readiness_label",
            "Unknown"
        )
    )

    st.success(
        f"Dataset Readiness: {readiness}"
    )

# =====================================================
# PROFILE REPORT
# =====================================================

if profile:

    st.subheader(
        "Column Health Assessment"
    )

    profile_df = build_profile_dataframe(
        profile
    )

    if profile_df.empty:

        st.warning(
            "No profiling results available."
        )

    else:

        healthy = len(
            profile_df[
                profile_df["Status"] == "Normal"
            ]
        )

        warning = len(
            profile_df[
                profile_df["Status"] == "Mildly Abnormal"
            ]
        )

        critical = len(
            profile_df[
                profile_df["Status"].isin(
                    [
                        "Abnormal",
                        "Highly Abnormal"
                    ]
                )
            ]
        )

        m1, m2, m3 = st.columns(3)

        m1.metric(
            "Healthy Columns",
            healthy
        )

        m2.metric(
            "Warning Columns",
            warning
        )

        m3.metric(
            "Critical Columns",
            critical
        )

        st.dataframe(
            profile_df,
            width="stretch",
            hide_index=True
        )

        st.divider()

        st.subheader(
            "Column Inspector"
        )

        selected_column = st.selectbox(
            "Select Column",
            profile_df[
                "Column"
            ].tolist()
        )

        selected_report = profile[
            selected_column
        ]

        metrics = (
            selected_report[
                "metrics"
            ]
        )

        health = (
            selected_report[
                "health"
            ]
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Health Score",
            f"{health['health_score'] * 100:.1f}%"
        )

        c2.metric(
            "Outlier %",
            f"{metrics['outlier_ratio'] * 100:.2f}%"
        )

        c3.metric(
            "Status",
            health["label"]
        )

        detail_df = pd.DataFrame(
            [
                {
                    "Metric": "Mean",
                    "Value": round(
                        metrics["mean"],
                        4
                    )
                },
                {
                    "Metric": "Std Dev",
                    "Value": round(
                        metrics["std"],
                        4
                    )
                },
                {
                    "Metric": "Skewness",
                    "Value": round(
                        metrics["skewness"],
                        4
                    )
                },
                {
                    "Metric": "Kurtosis",
                    "Value": round(
                        metrics["kurtosis"],
                        4
                    )
                },
                {
                    "Metric": "Outlier Ratio",
                    "Value": round(
                        metrics["outlier_ratio"],
                        4
                    )
                },
                {
                    "Metric": "Range Ratio",
                    "Value": round(
                        metrics["range_ratio"],
                        4
                    )
                }
            ]
        )

        st.dataframe(
            detail_df,
            width="stretch",
            hide_index=True
        )

# =====================================================
# NO PROFILE YET
# =====================================================

else:

    st.info(
        "Click 'Run Dataset Assessment' to generate profiling results."
    )