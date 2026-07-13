import os
import sys

# ==================================================
# Add project root to Python path
# ==================================================
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, PROJECT_ROOT)

# ==================================================
# Imports
# ==================================================
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from core.brain import Brain

# ==================================================
# Create Flask App
# ==================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)

CORS(app)

# ==================================================
# Initialize AI
# ==================================================
brain = Brain()

# ==================================================
# Home Page
# ==================================================
@app.route("/")
def home():
    return render_template("index.html")

# ==================================================
# Chat API
# ==================================================
@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        message = data.get("message", "").strip()

        print("=" * 50)
        print("User:", message)

        reply = brain.process(message)

        print("AI:", reply)
        print("=" * 50)

        return jsonify({
            "success": True,
            "reply": reply
        })

    except Exception as e:
        print("ERROR:", e)
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

# ==================================================
# Health Check
# ==================================================
@app.route("/health")
def health():
    return jsonify({
        "status": "running"
    })

# ==================================================
# Start Server
# ==================================================
if __name__ == "__main__":
    print("Template Folder:", app.template_folder)
    print("Static Folder  :", app.static_folder)

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )