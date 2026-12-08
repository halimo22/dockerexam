# Install guide: notes-api

Needs Python 3.12. From the app folder:

1. `pip install --no-cache-dir -r requirements.txt`: install Flask and gunicorn
2. `mkdir -p /data`: the folder where notes are saved
3. `export DATA_DIR=/data`: tells the app where to save notes
4. `gunicorn --bind 0.0.0.0:5000 app:app`: start the app on port 5000

- Only app.py and requirements.txt are needed.

## For the Dockerfiles

| File | Stage | Base image |
| --- | --- | --- |
| Dockerfile.single | the only stage | `python:3.12` |
| Dockerfile.multi | build stage | `python:3.12` |
| Dockerfile.multi | final stage | `python:3.12-slim` |

Multi-stage hint: Install the packages into their own folder in the build stage with pip install --no-cache-dir --prefix=/install -r requirements.txt, then copy /install to /usr/local in the final stage.
