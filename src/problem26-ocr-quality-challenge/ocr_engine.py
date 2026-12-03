
import cv2
import pytesseract

def preprocess_image(image_path):
    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(image_path)

    # Convert to grayscale
    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    # Reduce noise
    denoised = cv2.GaussianBlur(
        gray,
        (3, 3),
        0
    )

    # Adaptive thresholding
    processed = cv2.adaptiveThreshold(
        denoised,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31,
        11
    )

    return processed


def extract_text(image_path, use_preprocessing=False):

    if use_preprocessing:
        image = preprocess_image(image_path)
    else:
        image = cv2.imread(image_path)

        if image is None:
            raise FileNotFoundError(image_path)

    config = "--psm 6"

    text = pytesseract.image_to_string(
        image,
        config=config
    )

    return text.strip()
