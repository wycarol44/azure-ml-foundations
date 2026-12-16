import streamlit as st

def render_pause(title: str, instruction: str, button_label: str, key: str) -> None:
    st.info(f"**{title}**\n\n{instruction}")
    st.checkbox(button_label, key=key)
