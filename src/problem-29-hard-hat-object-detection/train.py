
from ultralytics import YOLO
import torch

# Load pretrained YOLOv8 Nano
model = YOLO("yolov8n.pt")

device = 0 if torch.cuda.is_available() else "cpu"

# Train the model
results = model.train(
    data="dataset/data.yaml",
    epochs=50,
    imgsz=640,
    batch=16,
    patience=10,
    device=device,
    workers=2,
    project="runs/hardhat",
    name="yolov8n_baseline",
    pretrained=True,
    plots=True,
    seed=42
)

print("Training completed.")
