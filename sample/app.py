"""hello-api: the practice app. gunicorn serves it on port 5000."""
import getpass
import os

from flask import Flask

app = Flask(__name__)


@app.get("/")
def index():
    return {"service": "hello-api", "message": os.environ.get("APP_MESSAGE", "not set"), "user": getpass.getuser()}
