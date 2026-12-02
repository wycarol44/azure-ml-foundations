
import cv2
import pytesseract
import re
import json
from PIL import Image


def preprocess_image(image_path):
    """Improve image quality before OCR."""
    image = cv2.imread(image_path)

    if image is None:
        raise ValueError(f"Cannot read image: {image_path}")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Reduce noise
    gray = cv2.GaussianBlur(gray, (3, 3), 0)

    # Improve text contrast
    processed = cv2.threshold(
        gray, 0, 255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]

    return processed


def extract_text(image_path):
    """Extract text from an invoice image."""
    processed = preprocess_image(image_path)

    text = pytesseract.image_to_string(
        processed,
        config="--psm 6"
    )

    return text


def extract_invoice_fields(text):
    """Extract key invoice information using patterns."""

    patterns = {
        "invoice_number": [
            r"Invoice\s*(?:No\.?|Number|#)\s*[:#]?\s*([A-Z0-9-]+)"
        ],
        "invoice_date": [
            r"Invoice\s*Date\s*[:#]?\s*([0-9]{1,2}[/-][0-9]{1,2}[/-][0-9]{2,4})",
            r"Date\s*[:#]?\s*([0-9]{1,2}[/-][0-9]{1,2}[/-][0-9]{2,4})"
        ],
        "total_amount": [
            r"(?:Grand\s+Total|Total\s+Due|Amount\s+Due|Total)\s*[:$ ]+\$?\s*([0-9,]+\.\d{2})"
        ]
    }

    result = {
        "invoice_number": None,
        "invoice_date": None,
        "vendor": None,
        "customer": None,
        "total_amount": None
    }

    for field, regex_list in patterns.items():
        for pattern in regex_list:
            match = re.search(
                pattern, text, re.IGNORECASE
            )
            if match:
                result[field] = match.group(1)
                break

    # Basic vendor/customer extraction
    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    if lines:
        result["vendor"] = lines[0]

    for index, line in enumerate(lines):
        if re.search(r"Bill To|Customer", line, re.IGNORECASE):
            if index + 1 < len(lines):
                result["customer"] = lines[index + 1]
            break

    return result
