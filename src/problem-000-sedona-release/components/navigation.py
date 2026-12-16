"""Reusable Back / Skip / Continue controls."""

import streamlit as st

def render_navigation(step_index, labels, on_back, on_skip, on_continue):
    back_col, skip_col, next_col = st.columns(3)

    with back_col:
        if st.button(labels["back"], disabled=(step_index == 0),
                     use_container_width=True, key=f"back_{step_index}"):
            on_back()
            st.rerun()

    with skip_col:
        if st.button(labels["skip"], use_container_width=True,
                     key=f"skip_{step_index}"):
            on_skip()
            st.rerun()

    with next_col:
        if st.button(labels["continue"], type="primary",
                     use_container_width=True, key=f"continue_{step_index}"):
            on_continue()
            st.rerun()
