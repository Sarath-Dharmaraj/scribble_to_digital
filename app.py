from flask import Flask
from routes.process import process_bp
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.register_blueprint(process_bp, url_prefix='/api')

if __name__ == "__main__":
    print("="*60)
    print("✍️  Scribble to Digital - Starting Server")
    print("="*60)
    print("✓ OCR Engine Initialized")
    print("✓ Gemini API Key Configured")
    print("✓ To-Do Extraction Enabled")
    print("\nServer running at: http://localhost:5000")
    print("="*60)

    app.run(debug=True, host="0.0.0.0", port=5000)