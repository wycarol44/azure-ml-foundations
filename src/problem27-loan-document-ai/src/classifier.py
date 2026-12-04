
DOCUMENT_KEYWORDS = {
    "application_form": [
        "loan application",
        "requested loan amount",
        "employment status"
    ],
    "government_id": [
        "identification document",
        "id number",
        "expiration date"
    ],
    "pay_stub": [
        "pay statement",
        "gross pay",
        "net pay",
        "pay period"
    ],
    "bank_statement": [
        "bank statement",
        "beginning balance",
        "ending balance"
    ]
}


def classify_document(text):

    normalized = text.lower()

    scores = {}

    for document_type, keywords in DOCUMENT_KEYWORDS.items():

        score = sum(
            1 for keyword in keywords
            if keyword in normalized
        )

        scores[document_type] = score

    best_type = max(scores, key=scores.get)
    best_score = scores[best_type]

    if best_score == 0:
        return {
            "document_type": "unknown",
            "confidence": 0.0,
            "scores": scores
        }

    # Simple heuristic score, not a calibrated probability.
    confidence = best_score / len(
        DOCUMENT_KEYWORDS[best_type]
    )

    return {
        "document_type": best_type,
        "confidence": round(confidence, 2),
        "scores": scores
    }
