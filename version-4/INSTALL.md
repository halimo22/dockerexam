# Install guide: dice-roller

Needs Go 1.23. From the app folder:

1. `go mod download`: download the dependencies listed in go.mod
2. `CGO_ENABLED=0 go build -o dice .`: compile main.go into one static program called dice (CGO_ENABLED=0: it needs no system libraries)
3. `./dice`: start it on port 9090

- Only go.mod and main.go are needed to build. Nothing else is needed to run.

## For the Dockerfiles

| File | Stage | Base image |
| --- | --- | --- |
| Dockerfile.single | the only stage | `golang:1.23` |
| Dockerfile.multi | build stage | `golang:1.23` |
| Dockerfile.multi | final stage | `scratch` |

Multi-stage hint: scratch is completely empty: no shell, no users, no files. Copy only the dice program into it. The final stage cannot use RUN, and CMD/ENTRYPOINT must be exec form.
