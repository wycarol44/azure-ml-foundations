
import cv2
import pytesseract


def preprocess_image(image_path):
    image = cv2.imread(str(image_path))

    if image is None:
        raise FileNotFoundError(image_path)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    processed = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31,
        11
    )

    return processed


def extract_text(image_path):

    image = preprocess_image(image_path)

    text = pytesseract.image_to_string(
        image,
        config="--psm 6"
    )

    return text.strip()
