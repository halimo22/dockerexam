# Install guide: quote-service

Needs Node.js 22. From the app folder:

1. `npm ci --omit=dev`: install the exact versions in package-lock.json, production packages only (needs package.json and package-lock.json)
2. `export NODE_ENV=production`: run Express in production mode
3. `node src/server.js`: start the app on port 3000

- The code is in src/.

## For the Dockerfiles

| File | Stage | Base image |
| --- | --- | --- |
| Dockerfile.single | the only stage | `node:22` |
| Dockerfile.multi | build stage | `node:22` |
| Dockerfile.multi | final stage | `node:22-alpine` |

Multi-stage hint: Install the packages in the build stage, then copy only the node_modules folder into the final stage, together with package.json and src/.
