# Build Module: Go

Use this for Go projects.

## 🚀 Strategy

1. **Build**: `go build -o main .`
2. **Artifact**: Binary file (`main` or specified output)

## 🛠️ Commands

```bash
# Build (Static linking)
CGO_ENABLED=0 GOOS=linux go build -ldflags="-s -w" -o main .

# Verify
ls -la main
```
