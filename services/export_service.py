import os

def save_txt(content, filename="digital_notes"):
    os.makedirs("outputs", exist_ok=True)
    filepath = f"outputs/{filename}.txt"
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    return filepath