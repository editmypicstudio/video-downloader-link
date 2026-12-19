
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "name": "Video Downloader Link",
        "status": "Backend is running"
    })

@app.route("/api/download", methods=["POST"])
def download():
    data = request.get_json(silent=True) or {}
    url = data.get("url", "").strip()

    if not url.startswith(("https://", "http://")):
        return jsonify({
            "error": "Please enter a valid video URL"
        }), 400

    return jsonify({
        "status": "received",
        "message": "Use the platform's official or authorized download option.",
        "url": url
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
  
