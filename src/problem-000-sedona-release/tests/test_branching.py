from core.branching_engine import should_offer_deeper_exploration, get_exploration_route

def test_exploration_is_optional():
    assert should_offer_deeper_exploration("不想深入") is False
    assert should_offer_deeper_exploration("愿意") is True

def test_route():
    assert get_exploration_route("Not now") == "gentle"
    assert get_exploration_route("Yes") == "open"
