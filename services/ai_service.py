import google.generativeai as genai
import os

def clean_text_with_gemini(raw_text):
    genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
    model = genai.GenerativeModel("models/gemini-2.5-flash")
    
    prompt = f"""
    You are an expert AI assistant digitizing handwritten notes.
    Raw OCR text: {raw_text}

    Provide the output strictly in these two sections:
    
    CLEAN NOTES: 
    Fix grammar and spelling contextually.

    TO-DO LIST:
    Extract any action items as bullet points. 
    If there are absolutely no action items or tasks in the notes, explicitly write: "No tasks detected."
    """
    
    response = model.generate_content(prompt)
    return response.text