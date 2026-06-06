import streamlit as st

from visualization.chart_recommender import (
    recommend_charts
)

from visualization.chart_builder import (
    ChartBuilder
)

from visualization.chart_explainer import (
    generate_chart_narrative
)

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
    page_title="Visualization Studio",
    page_icon="📈",
    layout="wide",
)

st.title("📈 Visualization Studio")

if "df" not in st.session_state or st.session_state.df is None:

    st.warning(
        "Upload a dataset first."
    )

    st.stop()

df = st.session_state.df

dataset_type = st.session_state.get(
    "dataset_type",
    "general"
)

user_goal = st.selectbox(
    "Visualization Goal",
    [
        "exploration",
        "business_analysis",
        "quality_analysis",
    ]
)

if st.button(
    "Generate Charts",
    width="stretch"
):

    recommendations = recommend_charts(
        df,
        dataset_type,
        user_goal
    )

    st.session_state.visualizations = (
        recommendations
    )

charts = st.session_state.get(
    "visualizations"
)

if not charts:
    st.stop()

builder = ChartBuilder(df)

for chart in charts:

    st.subheader(
        chart["title"]
    )

    st.info(
        generate_chart_narrative(
            chart
        )
    )

    fig = (
        builder
        .build_from_recommendation(
            chart
        )
    )

    if fig:

        st.plotly_chart(
            fig,
            width="stretch"
        )