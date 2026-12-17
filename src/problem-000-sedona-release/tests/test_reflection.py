from core.reflection_engine import build_summary

def test_summary_only_includes_provided_answers():
    result = build_summary({"emotion":"焦虑", "intensity_before":7}, "zh")
    assert any("焦虑" in item for item in result)
    assert len(result) == 2

def test_empty_summary():
    assert build_summary({}, "en") == []
