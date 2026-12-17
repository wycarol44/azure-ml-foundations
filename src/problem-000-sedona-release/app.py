from __future__ import annotations
import json
from pathlib import Path
import streamlit as st

from core.flow_manager import get_stage, get_stages, next_stage_id, previous_stage_id
from core.session_manager import initialize_session, save_answer, answer, go_to, restart_session
from components.progress import render_progress
from components.session_summary import render_summary
from components.reflection_card import render_reflection_card

ROOT = Path(__file__).parent

st.set_page_config(page_title="Guided Self-Reflection", page_icon="🌿", layout="centered")

@st.cache_data
def load_json(path: str):
    with open(ROOT / path, "r", encoding="utf-8") as f:
        return json.load(f)

CONFIG = load_json("data/flow_config.json")
initialize_session()

with st.sidebar:
    lang_choice = st.selectbox("Language / 语言 / Idioma", ["中文", "English", "Español"], index=0)
    language = {"中文":"zh", "English":"en", "Español":"es"}[lang_choice]
    copy = load_json(f"localization/{language}.json")
    st.divider()
    st.caption(copy["privacy"])
    st.caption(copy["not_therapy"])

def persist(key, value):
    save_answer(key, value)

def finish_to_summary():
    st.session_state.completed = True
    st.session_state.show_summary = True

if st.session_state.completed or st.session_state.show_summary:
    render_summary(st.session_state.answers, language, copy)
    if st.button(copy["restart"], type="primary", use_container_width=True):
        restart_session()
        st.rerun()
    st.stop()

st.title(copy["app_title"])
st.write(copy["subtitle"])

if not st.session_state.started:
    st.info(copy["time"])
    st.markdown(f"**{copy['not_therapy']}**")
    if st.button(copy["start"], type="primary", use_container_width=True):
        st.session_state.started = True
        st.rerun()
    st.stop()

stage_id = st.session_state.stage_id
stage = get_stage(CONFIG, stage_id)
content = copy["stages"][stage_id]
render_progress(CONFIG, stage_id, copy)
st.caption(f"⏱ {stage['duration']}")
st.header(content["title"])
st.write(content["intro"])

# Stage-specific interaction
if stage_id == "arrival":
    st.write(content["prompt"])
    value = st.radio(content["question"], content["options"], key="arrival_focus")
    persist("arrival_focus", value)

elif stage_id == "awareness":
    emotion = st.text_input(content["emotion_label"], placeholder=content["emotion_placeholder"], key="emotion_input")
    body = st.text_input(content["body_label"], placeholder=content["body_placeholder"], key="body_input")
    intensity = st.slider(content["intensity_label"], 0, 10, 5, key="intensity_before_input")
    persist("emotion", emotion)
    persist("body", body)
    persist("intensity_before", intensity)
    st.caption(content["gentle"])

elif stage_id == "acceptance":
    st.write(content["prompt"])
    response = st.radio(content["question"], content["options"], key="acceptance_response")
    persist("acceptance", response)
    resistance = st.text_area(content["resistance_label"], placeholder=content["resistance_placeholder"], key="resistance_input")
    persist("resistance", resistance)

elif stage_id == "exploration":
    st.write(content["question"])
    options = st.multiselect(" ", content["options"], key="exploration_choices")
    persist("exploration_choices", options)
    note = st.text_area(content["open_label"], placeholder=content["open_placeholder"], key="exploration_note")
    persist("exploration_note", note)
    st.caption(content["gentle"])

elif stage_id == "willingness":
    response = st.radio(content["question"], content["options"], key="willingness_response")
    persist("willingness", response)
    st.caption(content["followup"])

elif stage_id == "letting_go":
    for i, step in enumerate(content["steps"], start=1):
        render_reflection_card(f"{i}.", step)
    st.info(f"**{content['pause_title']}**\n\n{content['pause_instruction']}")
    paused = st.checkbox(content["pause_button"], key="pause_completed")
    persist("pause_completed", paused)

elif stage_id == "reflection":
    before = answer("intensity_before", 5)
    after = st.slider(content["intensity_label"], 0, 10, int(before), key="intensity_after_input")
    persist("intensity_after", after)
    outcome = st.radio(content["outcome_label"], content["outcomes"], key="outcome_input")
    persist("outcome", outcome)
    insight = st.multiselect(content["insight_label"], content["insights"], key="insight_input")
    persist("insight", ", ".join(insight) if insight else "")

elif stage_id == "integration":
    note = st.text_area(content["question"], placeholder=content["placeholder"], key="integration_note_input")
    persist("integration_note", note)
    st.success(content["closing"])

st.divider()
prev_id = previous_stage_id(CONFIG, stage_id)
next_id = next_stage_id(CONFIG, stage_id)
left, mid, right = st.columns(3)
with left:
    if prev_id and st.button(copy["back"], use_container_width=True):
        go_to(prev_id)
        st.rerun()
with mid:
    if st.button(copy["skip"], use_container_width=True):
        if next_id:
            go_to(next_id)
        else:
            finish_to_summary()
        st.rerun()
with right:
    label = copy["finish"] if next_id is None else copy["continue"]
    if st.button(label, type="primary", use_container_width=True):
        if next_id:
            go_to(next_id)
        else:
            finish_to_summary()
        st.rerun()

with st.expander(copy["end_now"]):
    st.write(copy["end_confirm"])
    if st.button(copy["end_now"], key="end_session"):
        finish_to_summary()
        st.rerun()
