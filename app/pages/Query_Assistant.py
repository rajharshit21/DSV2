import streamlit as st

from intelligence.query_engine import answer_query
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
    page_title="Query Assistant",
    page_icon="💬",
    layout="wide",
)

st.title("💬 Query Assistant")

if "df" not in st.session_state or st.session_state.df is None:

    st.warning(
        "Upload a dataset first."
    )

    st.stop()

question = st.text_area(
    "Ask a question about the dataset",
    height=120,
)

if st.button(
    "Ask",
    width="stretch"
):

    if not question.strip():

        st.warning(
            "Enter a question."
        )

    else:

        response = answer_query(
            question=question,
            dataset=st.session_state.df,
            dataset_type=st.session_state.get(
                "dataset_type",
                "general"
            ),
        )

        history = (
            st.session_state
            .get(
                "query_history",
                []
            )
        )

        history.append(
            {
                "question": question,
                "answer": response,
            }
        )

        st.session_state.query_history = (
            history
        )

if st.session_state.get(
    "query_history"
):

    st.subheader(
        "Conversation"
    )

    for item in reversed(
        st.session_state.query_history
    ):

        with st.chat_message(
            "user"
        ):
            st.write(
                item["question"]
            )

        with st.chat_message(
            "assistant"
        ):
            st.write(
                item["answer"]
            )