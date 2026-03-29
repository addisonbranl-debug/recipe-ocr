import os
from dotenv import load_dotenv
import pytesseract

load_dotenv() # This loads the variables from .env

# Tell pytesseract where the engine is
pytesseract.pytesseract.tesseract_cmd = os.getenv("TESSERACT_PATH")

try:
    version = pytesseract.get_tesseract_version()
    print(f"✅ Success! Tesseract version {version} detected.")
except Exception as e:
    print(f"❌ Failure: Could not find Tesseract. Check your .env path. Error: {e}")