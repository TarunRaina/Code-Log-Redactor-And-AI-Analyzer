from flask import Flask, request, jsonify
from flask_cors import CORS
from redact import redact_text
from rules import analyze_log
import os

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
PROCESSED_FOLDER = "processed"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PROCESSED_FOLDER, exist_ok=True)

@app.route("/upload", methods=["POST"])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['file']
    filename = file.filename
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    file.save(filepath)

    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # Redact
    redacted_text = redact_text(content)

    # Save redacted
    processed_path = os.path.join(PROCESSED_FOLDER, filename)
    with open(processed_path, "w", encoding="utf-8") as f:
        f.write(redacted_text)

    # Run rule-based analyzer
    analysis = analyze_log(redacted_text)

    # Return JSON
    return jsonify({
        "redacted_log": redacted_text,
        "analysis": analysis
    })

if __name__ == "__main__":
    app.run(port=5000, debug=True)
