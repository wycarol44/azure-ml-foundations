"""Create a neutral recap from the participant's own selections."""
def build_summary(answers: dict, language: str) -> list[str]:
    labels = {
        "zh": {
            "emotion": "你留意到的情绪",
            "body": "身体感受",
            "intensity_before": "开始时的强度",
            "intensity_after": "结束时的强度",
            "willingness": "对松开一点的意愿",
            "outcome": "结束时的体验",
            "insight": "你带走的觉察",
            "note": "你写下的观察",
        },
        "en": {
            "emotion": "Emotion you noticed",
            "body": "Body sensation",
            "intensity_before": "Intensity at the beginning",
            "intensity_after": "Intensity at the end",
            "willingness": "Willingness to loosen your grip",
            "outcome": "How the experience felt at the end",
            "insight": "What you noticed",
            "note": "Your reflection",
        },
        "es": {
            "emotion": "Emoción que notaste",
            "body": "Sensación corporal",
            "intensity_before": "Intensidad al comenzar",
            "intensity_after": "Intensidad al terminar",
            "willingness": "Disposición a aflojar",
            "outcome": "Cómo se sintió al terminar",
            "insight": "Lo que notaste",
            "note": "Tu reflexión",
        },
    }
    l = labels.get(language, labels["en"])
    keys = [
        ("emotion", l["emotion"]), ("body", l["body"]),
        ("intensity_before", l["intensity_before"]),
        ("intensity_after", l["intensity_after"]),
        ("willingness", l["willingness"]), ("outcome", l["outcome"]),
        ("insight", l["insight"]), ("integration_note", l["note"]),
    ]
    result = []
    for key, label in keys:
        value = answers.get(key)
        if value is not None and value != "":
            result.append(f"**{label}:** {value}")
    return result
