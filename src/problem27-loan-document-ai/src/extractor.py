
import re


def extract_value(pattern, text):

    match = re.search(
        pattern,
        text,
        re.IGNORECASE
    )

    return match.group(1).strip() if match else None


def extract_money(pattern, text):

    value = extract_value(pattern, text)

    if value is None:
        return None

    try:
        return float(
            value.replace(",", "").replace("$", "")
        )
    except ValueError:
        return None


def extract_fields(document_type, text):

    fields = {}

    if document_type == "application_form":

        fields = {
            "application_id": extract_value(
                r"Application ID:\s*(.+)", text
            ),
            "applicant_name": extract_value(
                r"Applicant Name:\s*(.+)", text
            ),
            "date_of_birth": extract_value(
                r"Date of Birth:\s*(.+)", text
            ),
            "loan_amount": extract_money(
                r"Requested Loan Amount:\s*\$?([\d,]+(?:\.\d{2})?)",
                text
            ),
            "employment_status": extract_value(
                r"Employment Status:\s*(.+)", text
            ),
            "employer": extract_value(
                r"Employer:\s*(.+)", text
            ),
            "annual_income": extract_money(
                r"Annual Income:\s*\$?([\d,]+(?:\.\d{2})?)",
                text
            ),
            "monthly_housing_expense": extract_money(
                r"Declared Monthly Housing Expense:\s*\$?([\d,]+(?:\.\d{2})?)",
                text
            )
        }

    elif document_type == "government_id":

        fields = {
            "applicant_name": extract_value(
                r"Name:\s*(.+)", text
            ),
            "date_of_birth": extract_value(
                r"Date of Birth:\s*(.+)", text
            ),
            "id_number": extract_value(
                r"ID Number:\s*(.+)", text
            ),
            "expiration_date": extract_value(
                r"Expiration Date:\s*(.+)", text
            )
        }

    elif document_type == "pay_stub":

        fields = {
            "employee_name": extract_value(
                r"Employee Name:\s*(.+)", text
            ),
            "employer": extract_value(
                r"Employer:\s*(.+)", text
            ),
            "gross_pay": extract_money(
                r"Gross Pay:\s*\$?([\d,]+(?:\.\d{2})?)",
                text
            ),
            "net_pay": extract_money(
                r"Net Pay:\s*\$?([\d,]+(?:\.\d{2})?)",
                text
            ),
            "pay_frequency": extract_value(
                r"Pay Frequency:\s*(.+)", text
            )
        }

    elif document_type == "bank_statement":

        fields = {
            "account_holder": extract_value(
                r"Account Holder:\s*(.+)", text
            ),
            "beginning_balance": extract_money(
                r"Beginning Balance:\s*\$?([\d,]+(?:\.\d{2})?)",
                text
            ),
            "ending_balance": extract_money(
                r"Ending Balance:\s*\$?([\d,]+(?:\.\d{2})?)",
                text
            ),
            "bank_name": extract_value(
                r"Bank Name:\s*(.+)", text
            )
        }

    return fields
