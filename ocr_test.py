import os
from PIL import Image
import pytesseract
from dotenv import load_dotenv

load_dotenv()

# If Tesseract is in your PATH, you might not even need the next line!
# But it's safer to keep it for encapsulation:
# pytesseract.pytesseract.tesseract_cmd = os.getenv("TESSERACT_PATH")

def extract_text(image_path):
    try:
        # Open image using Pillow (PIL)
        img = Image.open(image_path)
        # Perform OCR
        text = pytesseract.image_to_string(img)
        return text
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    path = "data/raw/test_recipe.jpg" # Ensure this file exists!
    print("--- Starting OCR ---")
    print(extract_text(path))