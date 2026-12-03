from flask import Blueprint, current_app, jsonify, render_template, request
from werkzeug.utils import secure_filename
from pathlib import Path
from datetime import datetime, timezone
import sqlite3
import uuid

main = Blueprint("main", __name__)
ALLOWED = {"jpg", "jpeg", "png", "webp"}

def db():
    path = Path(current_app.root_path).parent / "data" / "resort.db"
    path.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("""CREATE TABLE IF NOT EXISTS scans (
        id TEXT PRIMARY KEY, filename TEXT NOT NULL, created_at TEXT NOT NULL,
        stream TEXT, material TEXT, confidence REAL, status TEXT NOT NULL
    )""")
    conn.commit()
    return conn

@main.get("/")
def home():
    return render_template("index.html")

@main.get("/api/health")
def health():
    return jsonify({"status": "ok", "classifier_ready": False,
                    "message": "The application is running. The trained image model has not been connected yet."})

@main.post("/api/scan")
def scan():
    image = request.files.get("image")
    if not image or not image.filename:
        return jsonify({"error": "Choose an image first."}), 400
    ext = image.filename.rsplit(".", 1)[-1].lower() if "." in image.filename else ""
    if ext not in ALLOWED:
        return jsonify({"error": "Use a JPG, PNG or WEBP image."}), 400
    scan_id = str(uuid.uuid4())
    safe_name = secure_filename(image.filename)
    stored_name = f"{scan_id}_{safe_name}"
    image.save(Path(current_app.config["UPLOAD_FOLDER"]) / stored_name)
    now = datetime.now(timezone.utc).isoformat()
    conn = db()
    conn.execute("INSERT INTO scans (id, filename, created_at, status) VALUES (?, ?, ?, ?)",
                 (scan_id, stored_name, now, "awaiting_model"))
    conn.commit()
    conn.close()
    return jsonify({
        "scan_id": scan_id,
        "status": "awaiting_model",
        "model_ready": False,
        "message": "Image received. The AI model is not connected yet, so RE:SORT will not guess its category. The next development step is connecting and testing the classifier."
    }), 202

@main.get("/api/dashboard")
def dashboard():
    conn = db()
    total = conn.execute("SELECT COUNT(*) FROM scans").fetchone()[0]
    recent = conn.execute("SELECT id, filename, created_at, stream, material, confidence, status FROM scans ORDER BY created_at DESC LIMIT 8").fetchall()
    by_stream = conn.execute("SELECT stream, COUNT(*) AS count FROM scans WHERE stream IS NOT NULL GROUP BY stream").fetchall()
    conn.close()
    return jsonify({"total_scans": total, "classified_scans": sum(x["count"] for x in by_stream),
                    "by_stream": {x["stream"]: x["count"] for x in by_stream},
                    "recent": [dict(x) for x in recent]})

@main.post("/api/assistant")
def assistant():
    payload = request.get_json(silent=True) or {}
    question = (payload.get("message") or "").strip().lower()
    if not question:
        return jsonify({"reply": "Ask me about an item or how to dispose of it."}), 400
    from services.rules import answer_question
    return jsonify({"reply": answer_question(question)})
