
import json
import re
import unicodedata
import pandas as pd


def normalize(value):
    """Normalize values before comparison."""
    if value is None:
        return ""

    value = unicodedata.normalize("NFKC", str(value))
    value = value.strip().lower()
    value = re.sub(r"\s+", " ", value)

    return value


def normalize_amount(value):
    """Normalize currency values."""
    if value is None:
        return ""

    value = re.sub(r"[$,\s]", "", str(value))

    try:
        return f"{float(value):.2f}"
    except ValueError:
        return normalize(value)


def evaluate(extracted, ground_truth):

    fields = [
        "invoice_number",
        "invoice_date",
        "vendor",
        "customer",
        "total_amount"
    ]

    results = []

    for field in fields:
        actual = extracted.get(field)
        expected = ground_truth.get(field)

        if field == "total_amount":
            actual_normalized = normalize_amount(actual)
            expected_normalized = normalize_amount(expected)
        else:
            actual_normalized = normalize(actual)
            expected_normalized = normalize(expected)

        correct = (
            actual_normalized == expected_normalized
            and actual_normalized != ""
        )

        results.append({
            "Field": field,
            "Extracted": actual,
            "Expected": expected,
            "Correct": correct,
            "Accuracy": 100 if correct else 0
        })

    return pd.DataFrame(results)


def calculate_overall_accuracy(df):
    return df["Correct"].mean() * 100
