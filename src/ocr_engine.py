import os
from PIL import Image
import pytesseract
from dotenv import load_dotenv

load_dotenv()

# Centralized Config
pytesseract.pytesseract.tesseract_cmd = os.getenv("TESSERACT_PATH")

def get_recipe_text(image_path):
    """
    Standardizes the OCR process for a single image.
    Relates to 'Encapsulation' in your OOD slides.
    """
    try:
        img = Image.open(image_path)
        # We can add image processing here later to improve 'Reliability'
        text = pytesseract.image_to_string(img)
        return text
    except Exception as e:
        # Relates to 'Exception Handling' in Fundamentals
        return f"Error processing image: {e}"

if __name__ == "__main__":
    # Test the vertical slice
    sample_path = "data/raw/test_recipe.jpg"
    print(get_recipe_text(sample_path))