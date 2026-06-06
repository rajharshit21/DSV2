import streamlit as st

from intelligence.insight_engine import (
    generate_insights
)

from llm.dataset_summary import (
    generate_dataset_summary
)

from llm.business_insights import (
    generate_business_insights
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
    page_title="AI Insights",
    page_icon="🤖",
    layout="wide",
)

st.title("🤖 AI Insights")

if "df" not in st.session_state or st.session_state.df is None:

    st.warning(
        "Upload dataset first."
    )

    st.stop()

if st.button(
    "Generate AI Report",
    width="stretch"
):

    with st.spinner(
        "Generating AI insights..."
    ):

        insights = generate_insights(
            st.session_state
        )

        business = (
            generate_business_insights(
                st.session_state.get(
                    "dataset_type",
                    "general"
                ),
                insights,
                {}
            )
        )

        summary = (
            generate_dataset_summary(
                st.session_state.get(
                    "dataset_type",
                    "general"
                ),
                insights,
                {}
            )
        )

        st.session_state.insights = {
            "insights": insights,
            "business": business,
            "summary": summary,
        }

data = st.session_state.get(
    "insights"
)

if not data:
    st.stop()

st.subheader(
    "Executive Summary"
)

st.write(
    data["summary"]
)

st.subheader(
    "Business Insights"
)

st.write(
    data["business"]
)

st.subheader(
    "Key Findings"
)

for item in data["insights"]:

    st.write(
        f"• {item}"
    )