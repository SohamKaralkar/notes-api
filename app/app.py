"""
notes-api — the seed app for the Kubernetes course portfolio.

Deliberately small. Job is to be a real service we can put on Kubernetes,
not to be impressive code. This file grows across lectures:

  L09 — reads LOG_LEVEL from env (ConfigMap), API_KEY from env (Secret)
  L10 — persists notes to a file under DATA_DIR (PVC)
  L11 — adds /healthz and /ready endpoints (probes)
  L22 — adds /metrics (Prometheus)
  L24 — emits structured JSON logs (Loki)
  L29 — adds /ask endpoint (RAG)
"""

import os
from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory store for the seed version. Replaced by file-backed storage in L10.
_notes: list[dict] = []


@app.get("/notes")
def list_notes():
    return jsonify(_notes)


@app.post("/notes")
def add_note():
    body = request.get_json(silent=True) or {}
    text = body.get("text", "").strip()
    if not text:
        return jsonify({"error": "text is required"}), 400
    note = {"id": len(_notes) + 1, "text": text}
    _notes.append(note)
    return jsonify(note), 201


@app.get("/")
def root():
    return "notes-api — try GET /notes or POST /notes with {\"text\":\"...\"}\n"


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    app.run(host="0.0.0.0", port=port)
