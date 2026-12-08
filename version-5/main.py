"""unit-converter: converts km/mi, kg/lb and c/f. Served by uvicorn on port 8000."""
import getpass
import os
import socket

from fastapi import FastAPI, HTTPException

app = FastAPI(title="unit-converter")

RATES = {
    ("km", "mi"): lambda v: v * 0.621371,
    ("mi", "km"): lambda v: v / 0.621371,
    ("kg", "lb"): lambda v: v * 2.20462,
    ("lb", "kg"): lambda v: v / 2.20462,
    ("c", "f"): lambda v: v * 9 / 5 + 32,
    ("f", "c"): lambda v: (v - 32) * 5 / 9,
}


@app.get("/")
def index():
    return {
        "service": "unit-converter",
        "message": os.environ.get("APP_MESSAGE", "not set"),
        "user": getpass.getuser(),
        "workdir": os.getcwd(),
        "hostname": socket.gethostname(),
    }


@app.get("/convert")
def convert(value: float, src: str, dst: str):
    fn = RATES.get((src.lower(), dst.lower()))
    if fn is None:
        raise HTTPException(400, f"cannot convert {src} to {dst}")
    return {"value": value, "from": src, "to": dst, "result": round(fn(value), 4)}


@app.get("/health")
def health():
    return {"status": "ok"}
