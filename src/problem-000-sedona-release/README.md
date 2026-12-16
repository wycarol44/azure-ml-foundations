# Problem 000 — Guided Self-Reflection (V2)

A lightweight multilingual Streamlit app inspired by selected ideas from the Sedona Method. This is an educational self-reflection exercise, not an official Sedona Method product or a therapeutic intervention.

## What's new in V2
- Eight-stage flow: arrival, awareness, acceptance, optional exploration, willingness, quiet pause, reflection, integration.
- Longer, less quiz-like experience with an intentional pause.
- Before/after self-reported intensity (0–10), plus a neutral end-of-session reflection.
- A recap that only restates the participant's own answers; it does not infer success or emotional progress.
- English, Simplified Chinese, and Spanish.
- Back, skip, finish early, and restart controls.
- Flow definitions, session state, branching helpers, reflection logic, and UI components are separated into modules.

## Project structure
```text
problem-000-sedona-release/
├── app.py
├── requirements.txt
├── core/
│   ├── __init__.py
│   ├── flow_manager.py
│   ├── session_manager.py
│   ├── branching_engine.py
│   └── reflection_engine.py
├── localization/
│   ├── en.json
│   ├── zh.json
│   └── es.json
├── components/
│   ├── __init__.py
│   ├── progress.py
│   ├── navigation.py
│   ├── reflection_card.py
│   ├── breathing_guide.py
│   ├── intensity_scale.py
│   └── session_summary.py
├── data/
│   └── flow_config.json
└── tests/
    ├── test_flow_manager.py
    ├── test_branching.py
    └── test_reflection.py
```

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate        # macOS/Linux
# .venv\\Scripts\\activate       # Windows

pip install -r requirements.txt
streamlit run app.py
```
Open the local URL printed by Streamlit (usually http://localhost:8501).

## Run tests
```bash
pytest -q
```

## Design notes
- Suggested duration is 15–25 minutes, but the user controls the pace.
- The app does not require the participant to feel lighter, calmer, or transformed.
- “Allowing” is not framed as approving a situation or abandoning practical action.
- Exploration is optional and includes a “not now” path.
- The intensity slider is a subjective self-report, not a validated clinical scale.
- No database or account system is included. Answers live in Streamlit's session state while the session is active. In a deployed app, session data is processed by the host server; do not promise zero data processing or confidentiality without reviewing deployment settings.
- For public deployment, review hosting, retention, access controls, logging, and privacy obligations before collecting any sensitive information.
