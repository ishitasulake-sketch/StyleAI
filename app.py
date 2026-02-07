from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
from PIL import Image
import numpy as np
from groq import Groq

load_dotenv()

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"

@app.route("/")
def index():
    return render_template("index.html")

# ---------- Skin tone detection ----------
def detect_skin_tone(image_path):
    img = Image.open(image_path).convert("RGB")
    w, h = img.size
    crop = img.crop((w*0.3, h*0.3, w*0.7, h*0.7))
    avg = int(np.mean(np.array(crop)))

    if avg > 200:
        return "Fair"
    elif avg > 160:
        return "Medium"
    elif avg > 120:
        return "Olive"
    else:
        return "Deep"

# ---------- AI analysis ----------
def get_ai_advice(tone, gender, style):
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    prompt = f"""
You are a professional fashion stylist.

User Profile:
- Skin Tone: {tone}
- Gender: {gender}
- Preferred Style: {style}

Analyze skin tone and style together.

Respond EXACTLY in this structure:

Color Tone Analysis:
- 1–2 lines explaining why these colors suit the skin tone.

Clothing Recommendations (Based on Selected Style):
- Suggest 2–3 clothing items that match the recommended colors and the chosen style.

Accessory Suggestions:
- Suggest accessories (shoes, watch, jewelry, bag, etc.) that complete the outfit.

Recommended Colors:
• Color1
• Color2
• Color3
• Color4
• Color5


Rules:
- Keep advice practical and concise
- Recommendations MUST match the selected style
- No long paragraphs
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=450,
        temperature=0.6
    )

    return response.choices[0].message.content

@app.route("/analyze", methods=["POST"])
def analyze():
    image = request.files["image"]
    gender = request.form["gender"]
    style = request.form["style"]

    path = os.path.join(app.config["UPLOAD_FOLDER"], image.filename)
    image.save(path)

    tone = detect_skin_tone(path)
    advice = get_ai_advice(tone, gender, style)

    return jsonify({
        "skin_tone": tone,
        "advice": advice
    })

if __name__ == "__main__":
    app.run(debug=True)
