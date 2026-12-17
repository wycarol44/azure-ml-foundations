import streamlit as st

def render_intensity(label: str, key: str, default: int = 5) -> int:
    return st.slider(label, min_value=0, max_value=10, value=default, key=key,
                     help="0 = 没有明显强度，10 = 当前能想象到的最强强度 / 0 = none, 10 = strongest imaginable")

def render_intensity_multilingual(label: str, key: str, default: int = 5, help_text: str = "") -> int:
    return st.slider(label, min_value=0, max_value=10, value=default, key=key, help=help_text or None)
