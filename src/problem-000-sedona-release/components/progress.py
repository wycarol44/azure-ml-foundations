"""Reusable Streamlit progress display."""

import streamlit as st
from core.flow_manager import get_progress

def render_progress(step_index, total_steps, label):
    st.progress(get_progress(step_index, total_steps))
    st.caption(label)
