
from ultralytics import YOLO
import pandas as pd

models = {
    "Baseline": (
        "runs/hardhat/yolov8n_baseline/weights/best.pt"
    ),
    "Improved": (
        "runs/hardhat/yolov8n_improved/weights/best.pt"
    )
}

results = []

for name, model_path in models.items():

    model = YOLO(model_path)

    metrics = model.val(
        data="dataset/data.yaml",
        split="test",
        imgsz=640,
        conf=0.001,
        plots=False,
        verbose=False
    )

    results.append({
        "Model": name,
        "Precision": metrics.box.mp,
        "Recall": metrics.box.mr,
        "mAP50": metrics.box.map50,
        "mAP50-95": metrics.box.map
    })

df = pd.DataFrame(results)

print(df.to_string(index=False))

df.to_csv(
    "results/model_comparison.csv",
    index=False
)

print("\nComparison saved.")
