
from ultralytics import YOLO
import torch

model = YOLO("yolov8n.pt")

device = 0 if torch.cuda.is_available() else "cpu"

results = model.train(
    data="dataset/data.yaml",
    epochs=70,
    imgsz=640,
    batch=16,
    patience=15,
    device=device,

    # Geometric augmentation
    degrees=10,
    translate=0.1,
    scale=0.5,
    fliplr=0.5,

    # Color and lighting augmentation
    hsv_h=0.015,
    hsv_s=0.5,
    hsv_v=0.4,

    # Image composition augmentation
    mosaic=1.0,
    close_mosaic=10,

    # Experiment tracking
    seed=42,
    plots=True,
    project="runs/hardhat",
    name="yolov8n_improved"
)

print("Improved training completed.")
