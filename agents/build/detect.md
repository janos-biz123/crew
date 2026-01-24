# Build Detection Protocol

Rules to identify the build strategy.

## 🔍 Rules

| Strategy | Trigger Files | Module |
| :--- | :--- | :--- |
| **Docker** | `Dockerfile`, `docker-compose.yml` | `agents/build/docker.md` |
| **NPM (JS/TS)** | `package.json` (check `scripts.build`) | `agents/build/npm.md` |
| **Go** | `go.mod` | `agents/build/go.md` |
| **Python** | `pyproject.toml`, `setup.py` | `agents/build/python.md` |

## 🧪 Execution Steps
1. **Check Docker**: Dockerfile takes precedence for "Container Builds".
2. **Check Native**: If no Docker, look for language-specific build configs.
3. **Priority**: Docker > Native. If both exist, ask user or default to Docker if `/crew docker` was used recently.
