# ✍️ Scribble to Digital – Handwritten Notes Digitizer

An AI-powered web application that transforms messy handwritten notes into clean digital text and structured to-do lists. This project combines Optical Character Recognition (OCR) with Generative AI to bridge the gap between physical notebooks and digital productivity.

## 🚀 Features
* **Smart OCR Processing:** Extracts text from uploaded images (JPG, PNG, JPEG) using Tesseract and OpenCV preprocessing (CLAHE) to handle shadows and uneven lighting.
* **AI Contextual Correction:** Uses Google Gemini 2.5 Flash to fix spelling, improve grammar, and make sense of fragmented OCR text.
* **Automated To-Do Extraction:** Automatically identifies action items and formats them into a clean bulleted list.
* **Export Options:** Download the cleaned notes as a `.txt` file or the extracted tasks as a `.csv` file.
* **Robust Error Handling:** Safely rejects blank or non-text images without crashing the application.

## 🛠️ Tech Stack
* **Frontend:** Streamlit (Python)
* **Backend:** Flask (Python REST API)
* **OCR Engine:** Pytesseract (Tesseract OCR) & OpenCV
* **Generative AI:** Google Gemini API (`gemini-2.5-flash`)

## 👥 Team & Contributions

* **Sarath D** – Team Leader | Epic 3: Backend – Flask Integration (`app.py`)
* **Surya P** – Epic 1: Generative AI Initialization
* **Santhosh** – Epic 2: Core Functionalities Development (Streamlit logic)
* **Santhosk K** – Epic 4: UI Development (Frontend design & layout)
* **Parthasarathy** – Epic 5: Testing & Optimization (Edge cases & QA)

## ⚙️ Prerequisites
Before running the application, ensure you have the following installed:
1. **Python 3.8+**
2. **Tesseract OCR:** * Windows: Download and install from UB-Mannheim. Ensure the path is set in `services/ocr_service.py` (e.g., `C:\Program Files\Tesseract-OCR\tesseract.exe`).
   * Mac/Linux: `brew install tesseract` or `sudo apt-get install tesseract-ocr`
3. **Google Gemini API Key:** Get a free API key from Google AI Studio.

## 💻 Installation & Setup

**1. Clone the repository**
```bash
git clone [https://github.com/yourusername/scribble-to-digital.git](https://github.com/yourusername/scribble-to-digital.git)
cd scribble-to-digital
```

**2. Set up a virtual environment**
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Set up Environment Variables**
Create a `.env` file in the root directory and add your Gemini API key:
```env
GEMINI_API_KEY=your_api_key_here
```

## ▶️ Running the Application
This project uses a decoupled architecture. You need to run both the backend (Flask) and frontend (Streamlit) simultaneously in two separate terminals.

**Terminal 1: Start the Backend Server**
```bash
python app.py
```
*The Flask API will run on `http://localhost:5000`*

**Terminal 2: Start the Frontend UI**
```bash
streamlit run frontend.py
```
*The Streamlit interface will open in your browser at `http://localhost:8501`*

## 📁 Project Structure
```text
scribble_to_digital/
│
├── app.py                 # Flask Backend routing
├── frontend.py            # Streamlit UI
├── requirements.txt       # Python dependencies
├── .env                   # API Keys (Git ignored)
├── .gitignore             # Ignored files
│
├── routes/                # Backend API endpoints
│   └── process.py
│
├── services/              # Core processing logic
│   ├── ocr_service.py     # OpenCV & Pytesseract
│   └── ai_service.py      # Google Gemini integration
│
└── utils/                 # Helper functions
    └── validators.py      # File type validation
```