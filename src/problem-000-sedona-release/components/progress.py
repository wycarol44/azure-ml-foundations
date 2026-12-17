import streamlit as st
from core.flow_manager import get_progress

def render_progress(config: dict, stage_id: str, language_text: dict) -> None:
    current, total = get_progress(config, stage_id)
    st.progress(current / total)
    st.caption(language_text["progress"].format(current=current, total=total))
