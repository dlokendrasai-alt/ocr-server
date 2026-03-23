from flask import Flask, request
import google.generativeai as genai
import os

app = Flask(__name__)

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")

@app.route('/')
def home():
    return "Server Running"

@app.route('/upload', methods=['POST'])
def upload():
    image = request.data

    try:
        response = model.generate_content([
            "Read this prescription and return only medicine names like Azithromycin or Paracetamol.",
            {"mime_type": "image/jpeg", "data": image}
        ])

        text = response.text.lower()
        print("OCR TEXT:", text)

        has_azi = any(word in text for word in ["azit", "azith", "azithromycin"])
        has_para = any(word in text for word in ["para", "paracet", "paracetamol"])

        if has_azi and has_para:
            return "B"
        elif has_azi:
            return "A"
        elif has_para:
            return "P"
        else:
            return "N"

    except Exception as e:
        print("ERROR:", e)
        return "N"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)