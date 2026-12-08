"""notes-api: a tiny notes service. Notes are saved in $DATA_DIR/notes.json."""
import getpass
import json
import os
import socket

from flask import Flask, jsonify, request

app = Flask(__name__)
DATA_DIR = os.environ.get("DATA_DIR", "/data")
NOTES_FILE = os.path.join(DATA_DIR, "notes.json")


def load_notes():
    try:
        with open(NOTES_FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []


@app.get("/")
def index():
    return jsonify(
        service="notes-api",
        message=os.environ.get("APP_MESSAGE", "not set"),
        version=os.environ.get("APP_VERSION", "dev"),
        user=getpass.getuser(),
        workdir=os.getcwd(),
        hostname=socket.gethostname(),
        api_key_set=bool(os.environ.get("API_KEY")),
    )


@app.get("/notes")
def list_notes():
    return jsonify(load_notes())


@app.post("/notes")
def add_note():
    key = os.environ.get("API_KEY")
    if key and request.headers.get("X-API-Key") != key:
        return jsonify(error="missing or wrong X-API-Key"), 401
    notes = load_notes()
    notes.append({"id": len(notes) + 1, "text": (request.get_json(silent=True) or {}).get("text", "")})
    with open(NOTES_FILE, "w") as f:
        json.dump(notes, f)
    return jsonify(notes[-1]), 201


@app.get("/health")
def health():
    return jsonify(status="ok")
