import os
import tempfile
from flask import Flask, request, jsonify
from flask_cors import CORS

# Flask app
app = Flask(__name__)
# Allow frontend to call backend
CORS(app, resources={r"/*": {"origins": os.environ.get("CORS_ORIGIN", "*")}})

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"ok": True})

@app.route("/process_pdf", methods=["POST"])
def process_pdf():
    if not request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files.get("file")
    if not file:
        return jsonify({"error": "No file field found"}), 400

    # Save temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        file.save(tmp.name)
        tmp_path = tmp.name

    # TODO: Replace with your OCR logic
    # Example: run pdf2image + pytesseract here

    os.remove(tmp_path)
    return jsonify({"status": "success", "message": "PDF received and processed (stub)."})


# Entry point for Render
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
