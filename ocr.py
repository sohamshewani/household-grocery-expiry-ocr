# ocr.py
import cv2
from PIL import Image
def parse_receipts(receipt_images):
    parsed_data = []
    for image in receipt_images:
        text = get_text_from_image(image)
        parsed_data.append(text)
    return parsed_data
def get_product_hashes(parsed_receipts):
    product_hashes = []
    for data in parsed_receipts:
        hashes = get_hashes_from_data(data)
        product_hashes.extend(hashes)
    return product_hashes
def get_text_from_image(image):
    # OCR to extract text from the image
    return cv2.text.Recognition().get_text(image)
def get_hashes_from_data(data):
    # Hashing logic to identify products
    return [hashlib.sha256(product.encode()).hexdigest() for product in data.split()]