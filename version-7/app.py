"""inventory-api: a small stock-keeping API. gunicorn serves it on port 8080."""
import getpass
import os
import socket

from flask import Flask, jsonify, request

app = Flask(__name__)
STOCK = {"widget": 12, "gadget": 3, "sprocket": 40}


@app.get("/")
def index():
    return jsonify(
        service="inventory-api",
        message=os.environ.get("APP_MESSAGE", "not set"),
        user=getpass.getuser(),
        workdir=os.getcwd(),
        hostname=socket.gethostname(),
        workers=os.environ.get("WORKERS"),
    )


@app.get("/items")
def items():
    return jsonify(STOCK)


@app.post("/items/<name>")
def add(name):
    STOCK[name] = STOCK.get(name, 0) + int((request.get_json(silent=True) or {}).get("qty", 1))
    return jsonify({name: STOCK[name]}), 201


@app.get("/health")
def health():
    return jsonify(status="ok")
