import streamlit as st
from core.reflection_engine import build_summary

def render_summary(answers: dict, language: str, copy: dict) -> None:
    st.title(copy["summary_title"])
    st.write(copy["summary_intro"])
    items = build_summary(answers, language)
    if items:
        for item in items:
            st.markdown(f"- {item}")
    else:
        st.caption(copy["summary_empty"])
    st.divider()
    st.write(copy["summary_closing"])
