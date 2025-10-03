from flask import Flask, request, jsonify, render_template
from deep_translator import GoogleTranslator
from gtts import gTTS
from io import BytesIO
import base64

app = Flask(__name__)

LANGS = {
    "id": "Indonesia",
    "en": "Inggris",
    "ar": "Arab",
    "ja": "Jepang",
    "ko": "Korea",
    "zh-cn": "China (Sederhana)",
    "fr": "Perancis",
    "de": "Jerman",
    "es": "Spanyol",
}

GTTS_LANG_MAP = {
    "zh-cn": "zh-CN",  # format yang gTTS harapkan
}

@app.route("/")
def index():
    return render_template("index.html", langs=LANGS)

@app.post("/api/translate-tts")
def translate_tts():
    data = request.get_json(force=True)
    text = (data.get("text") or "").strip()
    target = (data.get("target") or "en").strip().lower()
    if not text:
        return jsonify(error="empty text"), 400

    # translate
    translated = GoogleTranslator(source="auto", target=target).translate(text)

    # TTS ke MP3 (in-memory)
    tts_lang = GTTS_LANG_MAP.get(target, target)
    tts = gTTS(text=translated, lang=tts_lang)
    buf = BytesIO()
    tts.write_to_fp(buf)
    buf.seek(0)
    audio_b64 = base64.b64encode(buf.read()).decode("ascii")

    return jsonify(translated=translated, audio_b64=audio_b64)

if __name__ == "__main__":
    app.run(debug=True)
