from flask import Flask, request, jsonify
from flask_cors import CORS
from redact import redact_text
from db import initialize_db, check_file_exists, insert_file
import os, hashlib

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
PROCESSED_FOLDER = "processed"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PROCESSED_FOLDER, exist_ok=True)

initialize_db()  # Ensure DB/table exists

def sha256_file(filepath):
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            h.update(chunk)
    return h.hexdigest()

@app.route("/upload", methods=["POST"])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['file']
    filename = file.filename
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    file.save(filepath)

    file_hash = sha256_file(filepath)

    # Check for duplicates
    existing_redacted = check_file_exists(file_hash)
    if existing_redacted:
        processed_path = os.path.join(PROCESSED_FOLDER, existing_redacted)
        with open(processed_path, "r", encoding="utf-8") as f:
            content = f.read()
        return jsonify({
            "message": "Duplicate file. Returning existing redacted content.",
            "redacted": content
        })

    # New file: read, redact, save
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    redacted_content = redact_text(content)
    redacted_filename = f"redacted_{filename}"
    processed_path = os.path.join(PROCESSED_FOLDER, redacted_filename)
    with open(processed_path, "w", encoding="utf-8") as f:
        f.write(redacted_content)

    insert_file(filename, file_hash, redacted_filename)

    return jsonify({
        "message": "File uploaded and redacted successfully.",
        "redacted": redacted_content
    })

if __name__ == "__main__":
    app.run(port=5000, debug=True)
