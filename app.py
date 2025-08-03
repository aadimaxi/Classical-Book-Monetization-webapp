from flask import Flask, request, send_file, render_template
import requests
import os

app = Flask(__name__)

AUDIO_FOLDER = "static/audio"
os.makedirs(AUDIO_FOLDER, exist_ok=True)

@app.route("/", methods=["GET"])
def index():
    try:
        voices_resp = requests.get("http://localhost:5500/api/voices")
        voices_resp.raise_for_status()
        voices = [v["id"] for v in voices_resp.json() if "female" in v.get("gender", "").lower()]
        voices = voices or ["espeak:en-us+f3"]
    except:
        voices = ["espeak:en-us+f3", "larynx:en-us:amy", "glow-speak:en-us:mary_ann"]

    return render_template("index.html", voices=voices)

@app.route("/speak", methods=["POST"])
def generate_audio():
    text = request.form.get("text", "")
    voice = request.form.get("voice", "espeak:en-us+f3")

    if not text.strip():
        return "Error: No input text provided.", 400

    text = text[:250]  # limit length

    try:
        response = requests.get(
            "http://localhost:5500/api/tts",
            params={"text": text, "voice": voice}
        )
        response.raise_for_status()
    except Exception as e:
        return f"OpenTTS error: {e}", 500

    audio_path = os.path.join(AUDIO_FOLDER, "output.wav")
    with open(audio_path, "wb") as f:
        f.write(response.content)

    return send_file(audio_path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
