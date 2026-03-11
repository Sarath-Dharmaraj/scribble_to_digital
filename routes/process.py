from flask import Blueprint, request, jsonify
import os
from werkzeug.utils import secure_filename
from utils.validators import allowed_file
from services.ocr_service import extract_text
from services.ai_service import clean_text_with_gemini

process_bp = Blueprint('process', __name__)

@process_bp.route('/process', methods=['POST'])
def process_image():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
        
    file = request.files['file']
    if file and allowed_file(file.filename):
        os.makedirs("uploads", exist_ok=True)
        filepath = os.path.join("uploads", secure_filename(file.filename))
        file.save(filepath)
        
        try:
            # 1. OCR Extraction
            raw_text = extract_text(filepath)
            
            # THE NEW EPIC 5 FIX: Count actual letters and numbers
            # This ignores spaces, newlines, and random punctuation marks
            alnum_count = sum(c.isalnum() for c in raw_text)
            
            # If it found less than 3 actual letters/numbers, it's just noise!
            if alnum_count < 3:
                os.remove(filepath)
                return jsonify({"error": "No readable text found. Please upload a clearer image."}), 400
            
            # 2. AI Processing (Only runs if real text was found)
            clean_text = clean_text_with_gemini(raw_text)
            
            os.remove(filepath)
            
            return jsonify({
                "status": "success",
                "raw_text": raw_text,
                "clean_text": clean_text
            })
            
        except Exception as e:
            if os.path.exists(filepath):
                os.remove(filepath)
            return jsonify({"error": f"Server processing failed: {str(e)}"}), 500
            
    return jsonify({"error": "Invalid file type"}), 400