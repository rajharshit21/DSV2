# app/streamlit_app.py

import streamlit as st


from config.settings import get_app_name

import sys
from pathlib import Path
from app.utils.ui import load_css

load_css()

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

print("ROOT:", ROOT_DIR)
print("SYS PATH OK")
# =====================================================
# PAGE CONFIG
# =====================================================



st.set_page_config(
    page_title="DataSentinel AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =====================================================
# CSS LOADER
# =====================================================




# =====================================================
# SESSION INITIALIZATION
# =====================================================

DEFAULT_SESSION_STATE = {
    "df": None,
    "dataset_type": None,
    "uploaded_filename": None,
    "overview_result": None,
    "visualizations": None,
    "insights": None,
    "business_insights": None,
    "query_history": [],
}

for key, value in DEFAULT_SESSION_STATE.items():

    if key not in st.session_state:

        st.session_state[key] = value


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown(
        """
        # 🧠 DataSentinel AI

        AI-Powered Data Science Copilot
        """
    )

    st.divider()

    if st.session_state.df is not None:

        st.success(
            f"Dataset Loaded: "
            f"{st.session_state.uploaded_filename}"
        )

        rows = len(st.session_state.df)
        cols = len(st.session_state.df.columns)

        st.metric(
            "Rows",
            f"{rows:,}"
        )

        st.metric(
            "Columns",
            cols
        )

        if st.session_state.dataset_type:

            st.info(
                f"Dataset Type: "
                f"{st.session_state.dataset_type}"
            )

    else:

        st.warning(
            "No dataset uploaded"
        )

    st.divider()

    st.markdown(
        """
        ### Navigation

        • Upload

        • Dataset Overview

        • Visualization Studio

        • AI Insights

        • Query Assistant
        """
    )

    st.divider()

    if st.button(
        "Reset Session",
        use_container_width=True
    ):

        for key in list(st.session_state.keys()):

            del st.session_state[key]

        st.rerun()


# =====================================================
# MAIN LANDING PAGE
# =====================================================

app_name = get_app_name()

st.markdown(
    f"""
    <div class="hero-container">
        <h1 class="hero-title">
            {app_name}
        </h1>

        <p class="hero-subtitle">
            AI-Powered Data Science Copilot
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("")

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown(
        """
        <div class="feature-card">
            <h3>📊 Dataset Overview</h3>
            <p>
            Profile datasets, trust scores,
            missing values and quality metrics.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:

    st.markdown(
        """
        <div class="feature-card">
            <h3>📈 Visualization Studio</h3>
            <p>
            Generate intelligent charts and
            explore data visually.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col3:

    st.markdown(
        """
        <div class="feature-card">
            <h3> AI Insights</h3>
            <p>
            Generate executive summaries,
            business insights and recommendations.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("")

st.markdown(
    """
    ---
    ### 🚀 Getting Started

    1. Open **Upload** page from sidebar.
    2. Upload CSV or Excel dataset.
    3. Explore Dataset Overview.
    4. Generate Visualizations.
    5. Use AI Insights.
    6. Ask questions in Query Assistant.
    """
)

st.info(
    "This landing page only initializes the application. "
    "All processing is performed inside individual pages."
)