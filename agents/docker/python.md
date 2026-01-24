# Docker Module: Python

Use this module for **Python** applications (Django, Flask, FastAPI, scripts).

## 🚀 Optimization Strategy

### 1. Environment Variables
- `PYTHONDONTWRITEBYTECODE=1`: Prevent `.pyc` files (useless in containers).
- `PYTHONUNBUFFERED=1`: Real-time logging (stdout/stderr).

### 2. Dependency Management
- **Pip**: Use `--no-cache-dir` OR BuildKit cache mount.
- **Poetry**: Export to `requirements.txt` or configure virtualenvs in project.

### 3. System Dependencies
Check for libraries needing C compilation (`psycopg2` -> `libpq-dev`, `Pillow` -> `libjpeg-dev`).

## 📄 Dockerfile Template (Production)

```dockerfile
# Stage 1: Builder
FROM python:3.11-slim AS builder
WORKDIR /app

# Install build dependencies (if needed)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc libpq-dev && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install --user --no-warn-script-location -r requirements.txt

# Stage 2: Runner
FROM python:3.11-slim AS runner
WORKDIR /app

# Install runtime dependencies (minimal)
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq5 && \
    rm -rf /var/lib/apt/lists/*

# Copy installed packages from builder
COPY --from=builder /root/.local /root/.local
ENV PATH=/root/.local/bin:$PATH

# Settings
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY . .

# Run as non-root (Optional but recommended)
RUN useradd -m appuser
USER appuser

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "app:app"]
```

```