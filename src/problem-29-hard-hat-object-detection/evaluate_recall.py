
from ultralytics import YOLO

model = YOLO(
    "runs/hardhat/recall_optimized/weights/best.pt"
)

metrics = model.val(
    data="dataset/data.yaml",
    split="test",
    imgsz=960,
    conf=0.001,
    iou=0.6,
    plots=True,
    project="runs/hardhat",
    name="recall_test"
)

print("\nOverall Results")
print("Precision:", metrics.box.mp)
print("Recall:", metrics.box.mr)
print("mAP50:", metrics.box.map50)
print("mAP50-95:", metrics.box.map)

print("\nPer-class Results")

for class_id, ap50 in zip(
    metrics.box.ap_class_index,
    metrics.box.ap50
):
    print(
        model.names[int(class_id)],
        "AP50:",
        float(ap50)
    )
