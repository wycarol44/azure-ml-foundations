"""Flow definitions and progress calculations."""

def get_steps(translations):
    return translations["steps"]

def get_step_options(step):
    return step["options"]

def get_progress(step_index, total_steps):
    if total_steps <= 0:
        return 0.0
    return min(max((step_index + 1) / total_steps, 0.0), 1.0)
