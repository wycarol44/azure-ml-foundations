
from ultralytics import YOLO
from pathlib import Path

model = YOLO(
    "runs/hardhat/yolov8n_baseline/weights/best.pt"
)

test_images = "dataset/images/test"

results = model.predict(
    source=test_images,
    imgsz=640,
    conf=0.25,
    iou=0.45,
    save=True,
    save_conf=True,
    project="results",
    name="predictions"
)

print("Prediction completed.")
print("Results saved to results/predictions/")
