
from pathlib import Path
import pandas as pd

from ocr_engine import extract_text
from evaluator import calculate_cer, calculate_wer

GROUND_TRUTH = """
INVOICE

Invoice Number: INV-2026-001
Invoice Date: 12/01/2026

Vendor: ABC Technology Inc.
Customer: Green Valley Hospital

Description: Software Services

Subtotal: $1,200.00
Tax: $60.00

Total Amount: $1,260.00
"""

IMAGE_DIR = Path("data/variations")
OUTPUT_DIR = Path("outputs")

OUTPUT_DIR.mkdir(exist_ok=True)

results = []

for image_path in IMAGE_DIR.glob("*.png"):

    condition = image_path.stem

    for preprocessing in [False, True]:

        extracted_text = extract_text(
            str(image_path),
            use_preprocessing=preprocessing
        )

        cer = calculate_cer(
            GROUND_TRUTH,
            extracted_text
        )

        wer = calculate_wer(
            GROUND_TRUTH,
            extracted_text
        )

        results.append({
            "Condition": condition,
            "Preprocessing": preprocessing,
            "CER": cer,
            "WER": wer,
            "Extracted_Text": extracted_text
        })

        print(
            f"{condition} | "
            f"Preprocessing={preprocessing} | "
            f"CER={cer:.3f} | "
            f"WER={wer:.3f}"
        )

df = pd.DataFrame(results)

df.to_csv(
    OUTPUT_DIR / "results.csv",
    index=False
)

print("\nResults saved to outputs/results.csv")
print(df[["Condition", "Preprocessing", "CER", "WER"]])
