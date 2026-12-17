"""Small, transparent branching rules for the guided reflection."""
def should_offer_deeper_exploration(answer: str | None) -> bool:
    # Exploration is always available; this helper makes the choice explicit.
    return answer not in {"不想深入", "Not now", "Ahora no"}

def get_exploration_route(answer: str | None) -> str:
    if answer in {"不想深入", "Not now", "Ahora no"}:
        return "gentle"
    return "open"
