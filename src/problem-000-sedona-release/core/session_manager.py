"""Session-state initialization and navigation helpers."""

def initialize_session(state):
    defaults = {
        "language": "en",
        "step_index": 0,
        "answers": {},
        "finished": False,
    }
    for key, value in defaults.items():
        if key not in state:
            state[key] = value

def save_answer(state, step_index, answer):
    state.answers[step_index] = answer

def go_to_previous_step(state):
    state.step_index = max(0, state.step_index - 1)

def go_to_next_step(state, total_steps):
    state.step_index = min(total_steps, state.step_index + 1)

def skip_step(state, step_index, skipped_label, total_steps):
    save_answer(state, step_index, skipped_label)
    go_to_next_step(state, total_steps)

def end_session(state):
    state.step_index = 0
    state.answers = {}
    state.finished = True

def restart_session(state):
    state.step_index = 0
    state.answers = {}
    state.finished = False
