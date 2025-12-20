from flask import Blueprint, request, jsonify
from .logic import analyze_text

main = Blueprint("main", __name__)

@main.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Flask app is running 🚀",
        "usage": "POST text to /analyze"
    })

if not text or text.strip() == "":
    return {"error": "Input text cannot be empty"}, 400


@main.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()

    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400

    text = data["text"]
    result = analyze_text(text)

    return jsonify(result)
