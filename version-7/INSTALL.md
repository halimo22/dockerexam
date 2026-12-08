# Install guide: inventory-api

Needs Python 3.12. From the app folder:

1. `pip install --no-cache-dir -r requirements.txt`: install Flask and gunicorn
2. `gunicorn --workers 2 --bind 0.0.0.0:8080 app:app`: start the app on port 8080 with 2 workers

- Only app.py and requirements.txt are needed.

## For the Dockerfiles

| File | Stage | Base image |
| --- | --- | --- |
| Dockerfile.single | the only stage | `python:3.12` |
| Dockerfile.multi | build stage | `python:3.12` |
| Dockerfile.multi | final stage | `python:3.12-slim` |

Multi-stage hint: In the build stage turn the requirements into ready-made wheel files with pip wheel --no-cache-dir --wheel-dir /wheels -r requirements.txt. In the final stage copy /wheels and install them with pip install --no-cache-dir /wheels/*.whl, deleting /wheels in the same RUN.
