"""Flow definitions and navigation helpers."""
from __future__ import annotations
from typing import Any

STAGE_ORDER = [
    "arrival", "awareness", "acceptance", "exploration",
    "willingness", "letting_go", "reflection", "integration"
]

def get_stages(config: dict[str, Any]) -> list[dict[str, Any]]:
    return config["stages"]

def get_stage(config: dict[str, Any], stage_id: str) -> dict[str, Any]:
    return next(stage for stage in get_stages(config) if stage["id"] == stage_id)

def get_progress(config: dict[str, Any], stage_id: str) -> tuple[int, int]:
    stages = get_stages(config)
    index = next((i for i, stage in enumerate(stages) if stage["id"] == stage_id), 0)
    return index + 1, len(stages)

def next_stage_id(config: dict[str, Any], stage_id: str) -> str | None:
    stages = get_stages(config)
    index = next(i for i, stage in enumerate(stages) if stage["id"] == stage_id)
    return stages[index + 1]["id"] if index + 1 < len(stages) else None

def previous_stage_id(config: dict[str, Any], stage_id: str) -> str | None:
    stages = get_stages(config)
    index = next(i for i, stage in enumerate(stages) if stage["id"] == stage_id)
    return stages[index - 1]["id"] if index > 0 else None
