
from ultralytics import YOLO

model = YOLO(
    "runs/hardhat/yolov8n_baseline/weights/best.pt"
)

# Evaluate using the held-out test subset
metrics = model.val(
    data="dataset/data.yaml",
    split="test",
    imgsz=640,
    conf=0.001,
    iou=0.6,
    plots=True,
    project="runs/hardhat",
    name="test_evaluation"
)

print("\nOverall metrics")
print("Precision:", metrics.box.mp)
print("Recall:", metrics.box.mr)
print("mAP50:", metrics.box.map50)
print("mAP50-95:", metrics.box.map)

print("\nPer-class metrics")
print("Class IDs:", metrics.box.ap_class_index)
print("AP50:", metrics.box.ap50)
print("AP50-95:", metrics.box.ap)
