
import json
from pathlib import Path
import streamlit as st

from src.audit import (
    initialize_audit_db,
    log_event,
    get_audit_events
)

st.set_page_config(
    page_title="Loan Document Review",
    layout="wide"
)

st.title("Loan Application — Document Review")

initialize_audit_db()

output_dir = Path("outputs/extracted")

files = list(output_dir.glob("*.json"))

if not files:
    st.warning("No processed applications found.")
    st.stop()

selected_file = st.selectbox(
    "Select Application",
    files,
    format_func=lambda p: p.stem
)

result = json.loads(
    selected_file.read_text(encoding="utf-8")
)

application_id = result["application_id"]
application = result["application"]

st.subheader(f"Application: {application_id}")

st.write("### Extracted Information")

st.json(application)

st.write("### Validation Results")

validation = result["validation"]

if validation["errors"]:
    st.error("Validation errors found")
    for item in validation["errors"]:
        st.write("- " + item)

if validation["warnings"]:
    st.warning("Review warnings")
    for item in validation["warnings"]:
        st.write("- " + item)

if not validation["errors"] and not validation["warnings"]:
    st.success("No validation issues detected")

st.write("### Document OCR Results")

for doc_type, doc in result["document_results"].items():

    with st.expander(doc_type):

        st.write("Filename:", doc["filename"])

        st.write(
            "Classification score:",
            doc["classification"]["confidence"]
        )

        st.write("Extracted fields:")
        st.json(doc["extracted_fields"])

        st.text_area(
            "Raw OCR Text",
            doc["raw_text"],
            height=150,
            key=f"ocr_{doc_type}"
        )

st.divider()

st.subheader("Human Review")

with st.form("review_form"):

    corrected_name = st.text_input(
        "Confirm or correct applicant name",
        value=application.get("applicant_name") or ""
    )

    reviewer = st.text_input(
        "Reviewer ID",
        value="reviewer_001"
    )

    review_status = st.selectbox(
        "Review outcome",
        [
            "CONFIRMED",
            "NEEDS_MORE_INFORMATION",
            "ESCALATED"
        ]
    )

    review_note = st.text_area(
        "Review notes"
    )

    submitted = st.form_submit_button(
        "Save Review"
    )

if submitted:

    previous_name = application.get("applicant_name")

    log_event(
        application_id,
        "HUMAN_REVIEW_COMPLETED",
        {
            "previous_name": previous_name,
            "corrected_name": corrected_name,
            "review_status": review_status,
            "review_note": review_note
        },
        actor=reviewer
    )

    # Keep original OCR output intact.
    # Record the reviewer-confirmed value separately.
    result["human_review"] = {
        "reviewer": reviewer,
        "review_status": review_status,
        "confirmed_applicant_name": corrected_name,
        "review_note": review_note
    }

    result["review_status"] = review_status

    selected_file.write_text(
        json.dumps(result, indent=4),
        encoding="utf-8"
    )

    st.success("Review saved and audit event recorded.")

st.divider()

st.subheader("Audit Trail")

events = get_audit_events(application_id)

for event in events:

    event_id, doc_name, event_type, actor, details, timestamp = event

    with st.expander(
        f"{event_id} — {event_type}"
    ):

        st.write("Timestamp:", timestamp)
        st.write("Actor:", actor)
        st.write("Document:", doc_name)
        st.json(json.loads(details))
