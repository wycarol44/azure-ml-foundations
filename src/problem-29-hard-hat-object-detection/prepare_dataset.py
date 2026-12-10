
import random
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

# --------------------------------
# Configuration
# --------------------------------

RAW_IMAGE_DIR = Path("dataset/raw/images")
RAW_XML_DIR = Path("dataset/raw/annotations")
OUTPUT_DIR = Path("dataset")

CLASSES = ["helmet", "head", "person"]
CLASS_TO_ID = {
    name: index for index, name in enumerate(CLASSES)
}

TRAIN_RATIO = 0.80
VAL_RATIO = 0.10
TEST_RATIO = 0.10
RANDOM_SEED = 42

IMAGE_EXTENSIONS = [".jpg", ".jpeg", ".png", ".bmp"]

# --------------------------------
# Find images
# --------------------------------

image_map = {}

for image_path in RAW_IMAGE_DIR.rglob("*"):
    if image_path.suffix.lower() in IMAGE_EXTENSIONS:
        image_map[image_path.stem] = image_path

xml_files = list(RAW_XML_DIR.rglob("*.xml"))

if not xml_files:
    raise RuntimeError("No XML annotation files found.")

samples = []

# --------------------------------
# Parse XML and convert labels
# --------------------------------

for xml_path in xml_files:

    root = ET.parse(xml_path).getroot()

    filename = root.findtext("filename")

    if filename:
        image_path = image_map.get(Path(filename).stem)
    else:
        image_path = image_map.get(xml_path.stem)

    if image_path is None:
        print("Missing image:", xml_path.name)
        continue

    size = root.find("size")

    if size is None:
        print("Missing image size:", xml_path.name)
        continue

    width = int(size.findtext("width"))
    height = int(size.findtext("height"))

    if width <= 0 or height <= 0:
        continue

    labels = []

    for obj in root.findall("object"):

        class_name = obj.findtext("name", "").strip().lower()

        if class_name not in CLASS_TO_ID:
            print("Unknown class:", class_name)
            continue

        box = obj.find("bndbox")

        if box is None:
            continue

        xmin = float(box.findtext("xmin"))
        ymin = float(box.findtext("ymin"))
        xmax = float(box.findtext("xmax"))
        ymax = float(box.findtext("ymax"))

        # Clip coordinates to image boundaries
        xmin = max(0, min(xmin, width))
        xmax = max(0, min(xmax, width))
        ymin = max(0, min(ymin, height))
        ymax = max(0, min(ymax, height))

        if xmax <= xmin or ymax <= ymin:
            continue

        x_center = ((xmin + xmax) / 2) / width
        y_center = ((ymin + ymax) / 2) / height

        box_width = (xmax - xmin) / width
        box_height = (ymax - ymin) / height

        class_id = CLASS_TO_ID[class_name]

        labels.append(
            f"{class_id} "
            f"{x_center:.6f} "
            f"{y_center:.6f} "
            f"{box_width:.6f} "
            f"{box_height:.6f}"
        )

    if not labels:
        print("No valid objects:", image_path.name)
        continue

    samples.append((image_path, labels))

# --------------------------------
# Split dataset
# --------------------------------

random.seed(RANDOM_SEED)
random.shuffle(samples)

total = len(samples)

train_end = int(total * TRAIN_RATIO)
val_end = train_end + int(total * VAL_RATIO)

splits = {
    "train": samples[:train_end],
    "val": samples[train_end:val_end],
    "test": samples[val_end:]
}

# --------------------------------
# Save images and YOLO labels
# --------------------------------

for split_name, split_samples in splits.items():

    image_dir = OUTPUT_DIR / "images" / split_name
    label_dir = OUTPUT_DIR / "labels" / split_name

    image_dir.mkdir(parents=True, exist_ok=True)
    label_dir.mkdir(parents=True, exist_ok=True)

    for image_path, labels in split_samples:

        shutil.copy2(
            image_path,
            image_dir / image_path.name
        )

        label_path = label_dir / f"{image_path.stem}.txt"

        label_path.write_text(
            "\n".join(labels),
            encoding="utf-8"
        )

    print(split_name, "images:", len(split_samples))

# --------------------------------
# Generate data.yaml
# --------------------------------

yaml_content = f"""path: {OUTPUT_DIR.resolve().as_posix()}
train: images/train
val: images/val
test: images/test

nc: {len(CLASSES)}
names: {CLASSES}
"""

(OUTPUT_DIR / "data.yaml").write_text(
    yaml_content,
    encoding="utf-8"
)

print("\nDataset preparation completed.")
print("Total annotated images:", sum(len(v) for v in splits.values()))
print("Configuration:", OUTPUT_DIR / "data.yaml")
