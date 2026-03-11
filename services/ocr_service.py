import pytesseract
import cv2
import numpy as np

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def extract_text(image_path):
    img = cv2.imread(image_path)
    
    if img is None:
        return ""
        
    # 1. Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # 2. Apply CLAHE to balance lighting and enhance text contrast without erasing it
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    enhanced_gray = clahe.apply(gray)
    
    # 3. Feed the enhanced grayscale image directly to Tesseract
    # PSM 3 is the default mode, excellent for mixed text and lists
    custom_config = r'--oem 3 --psm 6'
    raw_text = pytesseract.image_to_string(enhanced_gray, config=custom_config)
    
    return raw_text.strip()