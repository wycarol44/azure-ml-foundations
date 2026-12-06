
from pathlib import Path
import json

from src.ocr_engine import extract_text
from src.classifier import classify_document
from src.extractor import extract_fields
from src.validator import validate_application
from src.audit import initialize_audit_db, log_event


def process_application(application_id, folder):

    folder = Path(folder)

    initialize_audit_db()

    documents = {}
    document_results = {}

    log_event(
        application_id,
        "APPLICATION_PROCESSING_STARTED",
        {"folder": str(folder)}
    )

    for image_path in folder.glob("*.png"):

        document_name = image_path.name

        try:
            # 1. OCR
            text = extract_text(image_path)

            log_event(
                application_id,
                "OCR_COMPLETED",
                {"characters_extracted": len(text)},
                document_name
            )

            # 2. Classification
            classification = classify_document(text)

            document_type = classification["document_type"]

            log_event(
                application_id,
                "DOCUMENT_CLASSIFIED",
                classification,
                document_name
            )

            if document_type == "unknown":
                log_event(
                    application_id,
                    "DOCUMENT_REVIEW_REQUIRED",
                    {"reason": "Unknown document type"},
                    document_name
                )
                continue

            # 3. Extraction
            fields = extract_fields(
                document_type,
                text
            )

            documents[document_type] = fields

            document_results[document_type] = {
                "filename": document_name,
                "classification": classification,
                "extracted_fields": fields,
                "raw_text": text
            }

            log_event(
                application_id,
                "FIELDS_EXTRACTED",
                fields,
                document_name
            )

            # Simple review routing rule
            if classification["confidence"] < 0.67:
                log_event(
                    application_id,
                    "DOCUMENT_REVIEW_REQUIRED",
                    {
                        "reason": "Low keyword-match score",
                        "score": classification["confidence"]
                    },
                    document_name
                )

        except Exception as exc:

            log_event(
                application_id,
                "DOCUMENT_PROCESSING_FAILED",
                {"error": str(exc)},
                document_name
            )

    # 4. Build application record
    application = documents.get(
        "application_form",
        {}
    )

    # 5. Validate
    validation = validate_application(
        application,
        documents
    )

    log_event(
        application_id,
        "VALIDATION_COMPLETED",
        validation
    )

    result = {
        "application_id": application_id,
        "application": application,
        "documents": documents,
        "document_results": document_results,
        "validation": validation,
        "review_status": "PENDING"
    }

    output_dir = Path("outputs/extracted")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / f"{application_id}.json"

    output_file.write_text(
        json.dumps(result, indent=4),
        encoding="utf-8"
    )

    log_event(
        application_id,
        "APPLICATION_PROCESSING_COMPLETED",
        {"output_file": str(output_file)}
    )

    return result


if __name__ == "__main__":

    result = process_application(
        "APP-001",
        "data/applications/APP-001"
    )

    print(json.dumps(result, indent=4))
