from flask import Flask, request, send_file, jsonify
import requests
from io import BytesIO

app = Flask(__name__)

@app.route("/tiktok")
def tiktok():
    url = request.args.get("url")
    if not url:
        return jsonify({"error": "no url"}), 400

    # Backend API (стабильный)
    api = "https://tikcdn.io/api/v1/video"

    try:
        r = requests.get(api, params={"url": url}, timeout=20)
        r.raise_for_status()
        j = r.json()
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    try:
        video_url = j["data"]["play"]
    except:
        return jsonify({"error": "no mp4"}), 500

    try:
        video = requests.get(video_url, timeout=20).content
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    return send_file(
        BytesIO(video),
        mimetype="video/mp4",
        download_name="video.mp4"
    )

@app.route("/")
def home():
    return "TikTok backend is running!"