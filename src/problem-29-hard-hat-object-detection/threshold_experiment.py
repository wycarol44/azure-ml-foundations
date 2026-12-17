
from ultralytics import YOLO
import pandas as pd

model = YOLO(
    "runs/hardhat/recall_optimized/weights/best.pt"
)

thresholds = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50]

results = []

for threshold in thresholds:

    metrics = model.val(
        data="dataset/data.yaml",
        split="val",
        imgsz=960,
        conf=threshold,
        plots=False,
        verbose=False
    )

    results.append({
        "Confidence": threshold,
        "Precision": metrics.box.mp,
        "Recall": metrics.box.mr,
        "mAP50": metrics.box.map50
    })

df = pd.DataFrame(results)

print(df.to_string(index=False))

df.to_csv(
    "results/threshold_comparison.csv",
    index=False
)
