"""Session state helpers. Nothing here writes to a database."""
from __future__ import annotations
import streamlit as st

def initialize_session() -> None:
    defaults = {
        "stage_id": "arrival",
        "answers": {},
        "started": False,
        "completed": False,
        "show_summary": False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def save_answer(key: str, value) -> None:
    st.session_state.answers[key] = value

def answer(key: str, default=None):
    return st.session_state.answers.get(key, default)

def go_to(stage_id: str) -> None:
    st.session_state.stage_id = stage_id

def restart_session() -> None:
    st.session_state.stage_id = "arrival"
    st.session_state.answers = {}
    st.session_state.started = False
    st.session_state.completed = False
    st.session_state.show_summary = False
