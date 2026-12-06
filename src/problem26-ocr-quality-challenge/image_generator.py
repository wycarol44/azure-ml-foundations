
import cv2
import numpy as np
from PIL import Image
from pathlib import Path

ORIGINAL = Path("data/original/invoice.png")
OUTPUT_DIR = Path("data/variations")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

image = cv2.imread(str(ORIGINAL))

if image is None:
    raise FileNotFoundError(f"Cannot load {ORIGINAL}")

# 1. Clean document
cv2.imwrite(str(OUTPUT_DIR / "clean.png"), image)

# 2. Blurred document
blurred = cv2.GaussianBlur(image, (15, 15), 5)
cv2.imwrite(str(OUTPUT_DIR / "blurred.png"), blurred)

# 3. Rotated document
height, width = image.shape[:2]

matrix = cv2.getRotationMatrix2D(
    (width // 2, height // 2),
    12,
    1.0
)

rotated = cv2.warpAffine(
    image,
    matrix,
    (width, height),
    borderValue=(255, 255, 255)
)

cv2.imwrite(str(OUTPUT_DIR / "rotated.png"), rotated)

# 4. Low-light document
low_light = cv2.convertScaleAbs(
    image,
    alpha=0.45,
    beta=-35
)

cv2.imwrite(str(OUTPUT_DIR / "low_light.png"), low_light)

# 5. Complex-background document
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

noise = np.random.normal(
    loc=0,
    scale=35,
    size=gray.shape
).astype(np.float32)

noisy = np.clip(
    gray.astype(np.float32) + noise,
    0,
    255
).astype(np.uint8)

# Blend the original text with background noise.
complex_bg = cv2.cvtColor(noisy, cv2.COLOR_GRAY2BGR)

cv2.imwrite(
    str(OUTPUT_DIR / "complex_background.png"),
    complex_bg
)

print("Five image variations generated successfully!")
