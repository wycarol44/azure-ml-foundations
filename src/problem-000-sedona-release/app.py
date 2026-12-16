"""Problem 000: multilingual Sedona-inspired guided reflection."""

import json
from pathlib import Path
import streamlit as st

from core.flow_manager import get_steps, get_step_options
from core.session_manager import (
    initialize_session, save_answer, go_to_previous_step,
    go_to_next_step, skip_step, end_session, restart_session,
)
from components.progress import render_progress
from components.navigation import render_navigation

BASE_DIR = Path(__file__).parent
LANGUAGES = {"English": "en", "简体中文": "zh", "Español": "es"}

st.set_page_config(page_title="Let Go", page_icon="🌿", layout="centered")
initialize_session(st.session_state)

@st.cache_data
def load_translation(code):
    with (BASE_DIR / "localization" / f"{code}.json").open(encoding="utf-8") as f:
        return json.load(f)

names = list(LANGUAGES)
current_name = next(name for name, code in LANGUAGES.items()
                    if code == st.session_state.language)
selected_name = st.selectbox(
    "Language / 语言 / Idioma", names, index=names.index(current_name)
)
selected_code = LANGUAGES[selected_name]
if selected_code != st.session_state.language:
    st.session_state.language = selected_code
    st.rerun()

t = load_translation(st.session_state.language)
steps = get_steps(t)

st.title(t["app_title"])
st.caption(t["tagline"])
st.write(t["intro"])

with st.expander(t["about_title"]):
    st.write(t["about_text"])
with st.expander(t["safety_title"]):
    st.write(t["safety_text"])

if st.button(t["exit_button"], key="end_session"):
    end_session(st.session_state)
    st.rerun()

if st.session_state.finished:
    st.success(t["completion_title"])
    st.write(t["completion_text"])
    if st.button(t["restart_button"], type="primary"):
        restart_session(st.session_state)
        st.rerun()
    st.caption(t["privacy_note"])
    st.stop()

index = st.session_state.step_index
if index >= len(steps):
    st.session_state.finished = True
    st.rerun()

step = steps[index]
render_progress(
    index, len(steps),
    t["step_counter"].format(current=index + 1, total=len(steps))
)
st.subheader(step["question"])
st.write(step["supporting_text"])

answer_key = f"response_{index}"
options = get_step_options(step)
if answer_key not in st.session_state:
    st.session_state[answer_key] = options[0]

answer = st.radio(t["choose_prompt"], options, key=answer_key)

def back():
    go_to_previous_step(st.session_state)

def skip():
    skip_step(st.session_state, index, t["skipped_label"], len(steps))

def continue_flow():
    save_answer(st.session_state, index, answer)
    go_to_next_step(st.session_state, len(steps))

render_navigation(
    index,
    {"back": t["back_button"], "skip": t["skip_button"],
     "continue": t["continue_button"]},
    back, skip, continue_flow,
)
st.divider()
st.caption(t["privacy_note"])
