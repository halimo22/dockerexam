# Install guide: todo-ts

Needs Node.js 22. From the app folder:

1. `npm ci`: install all packages, TypeScript too (uses package-lock.json)
2. `npm run build`: compile src/*.ts into dist/ (uses tsconfig.json)
3. `npm ci --omit=dev`: only the production packages, to run it
4. `export NODE_ENV=production`: run Express in production mode
5. `node dist/server.js`: start the app on port 4000

- To run, only dist/, package.json, package-lock.json and the production packages are needed: no TypeScript, no src/.
- Set NODE_ENV=production after the build: before npm ci it makes npm skip TypeScript.

## For the Dockerfiles

| File | Stage | Base image |
| --- | --- | --- |
| Dockerfile.single | the only stage | `node:22` |
| Dockerfile.multi | build stage | `node:22-alpine` |
| Dockerfile.multi | final stage | `node:22-alpine` |

Multi-stage hint: Compile in the build stage. In the final stage install only the production packages and copy the dist/ folder from the build stage.
