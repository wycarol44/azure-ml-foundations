from core.flow_manager import get_progress, next_stage_id, previous_stage_id

CONFIG = {"stages":[{"id":"a"},{"id":"b"},{"id":"c"}]}

def test_progress():
    assert get_progress(CONFIG, "b") == (2, 3)

def test_navigation():
    assert next_stage_id(CONFIG, "a") == "b"
    assert previous_stage_id(CONFIG, "c") == "b"
    assert previous_stage_id(CONFIG, "a") is None
    assert next_stage_id(CONFIG, "c") is None
