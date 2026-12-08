# Install guide: countdown-api

Needs Node.js 22. From the app folder:

1. `npm ci --omit=dev`: install the exact production packages (needs package.json and package-lock.json)
2. `export NODE_ENV=production`: run Express in production mode
3. `node src/server.js`: start the app on port 3500

- The code is in src/.

## For the Dockerfiles

| File | Stage | Base image |
| --- | --- | --- |
| Dockerfile.single | the only stage | `node:22` |
| Dockerfile.multi | build stage | `node:22-slim` |
| Dockerfile.multi | final stage | `gcr.io/distroless/nodejs22-debian12:nonroot` |

Multi-stage hint: Install the packages and copy the code in the build stage, then copy the whole app folder into the final stage. distroless has no shell and no npm; its entrypoint is already node, so CMD is only the script: CMD ["src/server.js"].
