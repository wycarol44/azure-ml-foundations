
from ultralytics import YOLO
import torch

# Load pretrained YOLOv8 Small
model = YOLO("yolov8s.pt")

device = 0 if torch.cuda.is_available() else "cpu"

results = model.train(
    data="dataset/data.yaml",

    # Training configuration
    epochs=80,
    imgsz=960,
    batch=8,
    patience=15,
    device=device,

    # Transfer learning
    pretrained=True,

    # Geometric augmentation
    degrees=10,
    translate=0.1,
    scale=0.5,
    fliplr=0.5,

    # Lighting and color augmentation
    hsv_h=0.015,
    hsv_s=0.5,
    hsv_v=0.4,

    # Image composition augmentation
    mosaic=1.0,
    close_mosaic=10,

    # Experiment settings
    seed=42,
    plots=True,

    project="runs/hardhat",
    name="recall_optimized"
)

print("Recall optimization training completed.")
