# Problem 000 — Multilingual Sedona-Inspired Guided Reflection

A lightweight Streamlit prototype inspired by selected ideas from the Sedona Method.

## Features
- English, Simplified Chinese, and Spanish
- Five-step guided reflection
- Back, Skip, Continue, End Session, and Restart controls
- Dedicated flow, session, progress, and navigation modules
- No database; answers remain in temporary Streamlit session state

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Tests
```bash
pytest
```

## Project structure
```text
problem-000-sedona-release/
├── app.py
├── requirements.txt
├── core/
│   ├── flow_manager.py
│   └── session_manager.py
├── localization/
│   ├── en.json
│   ├── zh.json
│   └── es.json
├── components/
│   ├── progress.py
│   └── navigation.py
├── tests/
│   └── test_flow_manager.py
└── README.md
```

## Scope and safety
This is a self-reflection prototype, not therapy, diagnosis, crisis support, or medical advice. It is inspired by selected ideas and is not an official or certified Sedona Method program. Users are never required to release an emotion or report improvement. Answers are held in temporary session state and are not written to a database. Do not use as a clinical intervention without appropriate clinical, privacy, accessibility, and institutional review.
