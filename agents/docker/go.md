# Docker Module: Go (Golang)

Use this module for **Go** applications.

## 🚀 Optimization Strategy

### 1. Multi-Stage Build (Static Compilation)
Go is perfect for minimal images (Distroless/Scratch).
- **builder**: Full Go environment, compile to static binary.
- **runner**: Scratch or Distroless (no OS, just binary).

### 2. Dependency Caching
Use `--mount=type=cache` for `go mod`.

```dockerfile
RUN --mount=type=cache,target=/go/pkg/mod go mod download
```

### 3. Build Flags
Use flags to reduce binary size and ensure static linking.
`CGO_ENABLED=0 GOOS=linux go build -ldflags="-s -w" -o main .`

## 📄 Dockerfile Template (Production)

```dockerfile
# Stage 1: Builder
FROM golang:1.21-alpine AS builder
WORKDIR /app

# Install build tools if CGO is needed
# RUN apk add --no-cache gcc musl-dev

COPY go.mod go.sum ./
RUN --mount=type=cache,target=/go/pkg/mod go mod download

COPY . .
RUN CGO_ENABLED=0 GOOS=linux go build -ldflags="-s -w" -o /main .

# Stage 2: Runner
FROM gcr.io/distroless/static-debian11 AS runner
WORKDIR /
COPY --from=builder /main /main

# Security: Distroless runs as non-root by default (uid 65532)
USER 65532:65532

ENTRYPOINT ["/main"]
```
