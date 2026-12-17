import streamlit as st
from core.flow_manager import next_stage_id, previous_stage_id
from core.session_manager import go_to

def render_navigation(config: dict, stage_id: str, labels: dict, on_next=None) -> None:
    previous = previous_stage_id(config, stage_id)
    following = next_stage_id(config, stage_id)
    left, middle, right = st.columns([1, 1, 1])
    with left:
        if previous and st.button(labels["back"], use_container_width=True):
            go_to(previous)
            st.rerun()
    with middle:
        if st.button(labels["skip"], use_container_width=True):
            if on_next:
                on_next()
            if following:
                go_to(following)
            else:
                st.session_state.completed = True
            st.rerun()
    with right:
        button_label = labels["finish"] if following is None else labels["continue"]
        if st.button(button_label, type="primary", use_container_width=True):
            if on_next:
                on_next()
            if following:
                go_to(following)
            else:
                st.session_state.completed = True
            st.rerun()
