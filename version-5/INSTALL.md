# Install guide: unit-converter

Needs Python 3.12. From the app folder:

1. `pip install --no-cache-dir -r requirements.txt`: install FastAPI and uvicorn
2. `uvicorn main:app --host 0.0.0.0 --port 8000`: start the app on port 8000. Keep --host 0.0.0.0: without it uvicorn only answers inside the container

- Only main.py and requirements.txt are needed.

## For the Dockerfiles

| File | Stage | Base image |
| --- | --- | --- |
| Dockerfile.single | the only stage | `python:3.12` |
| Dockerfile.multi | build stage | `python:3.12` |
| Dockerfile.multi | final stage | `python:3.12-slim` |

Multi-stage hint: In the build stage create a virtual environment with python -m venv /opt/venv and install the packages into it with /opt/venv/bin/pip install --no-cache-dir -r requirements.txt. Copy /opt/venv into the final stage and start the app with /opt/venv/bin/uvicorn (same options as above).
