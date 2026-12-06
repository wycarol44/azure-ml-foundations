
from datetime import datetime


def normalize_name(value):
    if not value:
        return None

    return " ".join(value.lower().split())


def validate_application(application, documents):

    errors = []
    warnings = []

    # 1. Required fields
    required_fields = [
        "application_id",
        "applicant_name",
        "date_of_birth",
        "loan_amount",
        "annual_income"
    ]

    for field in required_fields:

        if not application.get(field):
            errors.append(
                f"Missing required field: {field}"
            )

    # 2. Date validation
    dob = application.get("date_of_birth")

    if dob:
        try:
            datetime.strptime(dob, "%m/%d/%Y")
        except ValueError:
            errors.append("Invalid date of birth format")

    # 3. Numeric validation
    for field in ["loan_amount", "annual_income"]:

        value = application.get(field)

        if value is not None and value <= 0:
            errors.append(
                f"{field} must be greater than zero"
            )

    # 4. Pay stub validation
    pay_stub = documents.get("pay_stub", {})

    gross = pay_stub.get("gross_pay")
    net = pay_stub.get("net_pay")

    if gross is not None and net is not None:

        if gross <= 0 or net < 0:
            errors.append("Invalid pay amounts")

        elif net > gross:
            errors.append(
                "Net pay exceeds gross pay"
            )

    # 5. Cross-document name consistency
    applicant_name = normalize_name(
        application.get("applicant_name")
    )

    id_name = normalize_name(
        documents.get("government_id", {}).get(
            "applicant_name"
        )
    )

    if applicant_name and id_name:

        if applicant_name != id_name:
            warnings.append(
                "Applicant name differs between application and ID"
            )

    # 6. Employer consistency
    application_employer = normalize_name(
        application.get("employer")
    )

    pay_employer = normalize_name(
        pay_stub.get("employer")
    )

    if application_employer and pay_employer:

        if application_employer != pay_employer:
            warnings.append(
                "Employer differs between application and pay stub"
            )

    # 7. Required document presence
    expected_documents = {
        "application_form",
        "government_id",
        "pay_stub",
        "bank_statement"
    }

    received_documents = set(documents.keys())

    missing_documents = (
        expected_documents - received_documents
    )

    for document in sorted(missing_documents):
        warnings.append(
            f"Missing document: {document}"
        )

    return {
        "errors": errors,
        "warnings": warnings,
        "valid": len(errors) == 0
    }
