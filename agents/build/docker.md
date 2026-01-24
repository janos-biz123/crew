# Build Module: Docker

Use this for building Container Images.

## 🚀 Strategy

1.  **Context**: Use current directory (`.`) or service directory in monorepo.
2.  **Tagging**:
    - `latest`: For dev/testing.
    - `sha-<hash>`: Git short hash (immutable).
    - `vX.Y.Z`: Release tags.
3.  **Cache**: Use `--cache-from` if CI environment detected.

## 🛠️ Commands

### Build & Tag
```bash
# Get Git Hash
GIT_HASH=$(git rev-parse --short HEAD)

# Build
docker build -t <app-name>:${GIT_HASH} -t <app-name>:latest .
```

### Multi-Platform (Advanced)
If `buildx` is available:
```bash
docker buildx build --platform linux/amd64,linux/arm64 -t <app-name>:${GIT_HASH} .
```

## 📝 Verification
- Check `docker images | grep <app-name>`
- Report size: `docker inspect -f "{{ .Size }}" <image_id>`
