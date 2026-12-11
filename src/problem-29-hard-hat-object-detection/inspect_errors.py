
from pathlib import Path
import cv2
import numpy as np
from ultralytics import YOLO

MODEL_PATH = (
    "runs/hardhat/yolov8n_baseline/weights/best.pt"
)

IMAGE_DIR = Path("dataset/images/test")
LABEL_DIR = Path("dataset/labels/test")
OUTPUT_DIR = Path("results/error_analysis")

IOU_THRESHOLD = 0.5
CONF_THRESHOLD = 0.25

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

model = YOLO(MODEL_PATH)

def calculate_iou(box_a, box_b):
    x1 = max(box_a[0], box_b[0])
    y1 = max(box_a[1], box_b[1])
    x2 = min(box_a[2], box_b[2])
    y2 = min(box_a[3], box_b[3])

    intersection = max(0, x2 - x1) * max(0, y2 - y1)

    area_a = (
        max(0, box_a[2] - box_a[0]) *
        max(0, box_a[3] - box_a[1])
    )

    area_b = (
        max(0, box_b[2] - box_b[0]) *
        max(0, box_b[3] - box_b[1])
    )

    union = area_a + area_b - intersection

    return intersection / union if union > 0 else 0


def load_ground_truth(label_path, image_width, image_height):

    boxes = []

    if not label_path.exists():
        return boxes

    for line in label_path.read_text().splitlines():

        values = line.split()

        if len(values) != 5:
            continue

        class_id = int(values[0])
        xc, yc, w, h = map(float, values[1:])

        x1 = (xc - w / 2) * image_width
        y1 = (yc - h / 2) * image_height
        x2 = (xc + w / 2) * image_width
        y2 = (yc + h / 2) * image_height

        boxes.append({
            "class_id": class_id,
            "box": [x1, y1, x2, y2]
        })

    return boxes


def draw_box(image, box, color, label):

    x1, y1, x2, y2 = map(int, box)

    cv2.rectangle(
        image,
        (x1, y1),
        (x2, y2),
        color,
        2
    )

    cv2.putText(
        image,
        label,
        (x1, max(15, y1 - 5)),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        color,
        2
    )


summary = {
    "TP": 0,
    "FP": 0,
    "FN": 0
}

for image_path in IMAGE_DIR.iterdir():

    if image_path.suffix.lower() not in [
        ".jpg", ".jpeg", ".png", ".bmp"
    ]:
        continue

    image = cv2.imread(str(image_path))

    if image is None:
        continue

    height, width = image.shape[:2]

    label_path = LABEL_DIR / f"{image_path.stem}.txt"

    ground_truth = load_ground_truth(
        label_path, width, height
    )

    result = model.predict(
        source=image,
        conf=CONF_THRESHOLD,
        verbose=False
    )[0]

    predictions = []

    if result.boxes is not None:
        for box in result.boxes:

            predictions.append({
                "class_id": int(box.cls.item()),
                "confidence": float(box.conf.item()),
                "box": box.xyxy[0].cpu().tolist()
            })

    matched_gt = set()
    matched_predictions = set()

    # Match predictions to ground-truth boxes
    # Only same-class predictions can match.

    candidates = []

    for pred_index, pred in enumerate(predictions):
        for gt_index, gt in enumerate(ground_truth):

            if pred["class_id"] != gt["class_id"]:
                continue

            iou = calculate_iou(
                pred["box"], gt["box"]
            )

            if iou >= IOU_THRESHOLD:
                candidates.append(
                    (iou, pred_index, gt_index)
                )

    # Greedy matching: highest IoU first
    candidates.sort(reverse=True)

    for iou, pred_index, gt_index in candidates:

        if pred_index in matched_predictions:
            continue

        if gt_index in matched_gt:
            continue

        matched_predictions.add(pred_index)
        matched_gt.add(gt_index)

    output = image.copy()

    # Draw ground-truth boxes
    for gt_index, gt in enumerate(ground_truth):

        class_name = model.names[gt["class_id"]]

        if gt_index in matched_gt:
            color = (0, 180, 0)
            status = "GT MATCH"
            summary["TP"] += 1
        else:
            color = (0, 220, 255)
            status = "FN"
            summary["FN"] += 1

        draw_box(
            output,
            gt["box"],
            color,
            f"{status}: {class_name}"
        )

    # Draw predicted boxes
    for pred_index, pred in enumerate(predictions):

        class_name = model.names[pred["class_id"]]

        if pred_index in matched_predictions:
            color = (255, 150, 0)
            status = "PRED MATCH"
        else:
            color = (0, 0, 255)
            status = "FP"
            summary["FP"] += 1

        draw_box(
            output,
            pred["box"],
            color,
            f"{status}: {class_name} "
            f"{pred['confidence']:.2f}"
        )

    cv2.imwrite(
        str(OUTPUT_DIR / image_path.name),
        output
    )

print("\nError analysis completed.")
print(summary)
print("Images saved to:", OUTPUT_DIR)
