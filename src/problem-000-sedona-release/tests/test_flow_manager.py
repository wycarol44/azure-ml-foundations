from core.flow_manager import get_progress, get_step_options
from core.session_manager import (
    initialize_session, save_answer, go_to_previous_step,
    go_to_next_step, skip_step, end_session, restart_session,
)

class FakeState(dict):
    __getattr__ = dict.__getitem__
    def __setattr__(self, key, value):
        self[key] = value

def test_progress():
    assert get_progress(0, 5) == 0.2
    assert get_progress(4, 5) == 1.0
    assert get_progress(9, 5) == 1.0
    assert get_progress(0, 0) == 0.0

def test_options():
    assert get_step_options({"options": ["Yes", "No"]}) == ["Yes", "No"]

def test_session_navigation():
    state = FakeState()
    initialize_session(state)
    save_answer(state, 0, "Anxious")
    go_to_next_step(state, 5)
    assert state.step_index == 1
    assert state.answers[0] == "Anxious"
    go_to_previous_step(state)
    assert state.step_index == 0

def test_skip_end_restart():
    state = FakeState()
    initialize_session(state)
    skip_step(state, 0, "Skipped", 5)
    assert state.step_index == 1
    assert state.answers[0] == "Skipped"
    end_session(state)
    assert state.finished
    assert state.answers == {}
    restart_session(state)
    assert not state.finished
    assert state.step_index == 0
