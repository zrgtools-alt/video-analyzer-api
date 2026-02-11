from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return "Video Analyzer API Running"

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    url = data.get("url")

    if not url:
        return jsonify({"error": "No URL provided"}), 400

    # Simple example response (testing purpose)
    return jsonify({
        "title": "Test Video",
        "qualities": [
            {"quality": "720p", "url": url},
            {"quality": "480p", "url": url}
        ]
    })

if __name__ == "__main__":
    app.run()