# Docker Module: Prisma

Use this module when **Prisma ORM** is detected in the project (e.g., `schema.prisma`, `@prisma/client`).

## 🚨 Critical Checkpoints

### 1. Alpine Linux Compatibility
**Problem**: Alpine uses `musl` libc, but standard Prisma binaries expect `glibc`.
**Detection**: Base image is `alpine` AND `schema.prisma` is missing `binaryTargets`.
**Fix**: User MUST add `linux-musl` to `schema.prisma`.

```prisma
generator client {
  provider = "prisma-client-js"
  binaryTargets = ["native", "linux-musl"]
}
```

### 2. The "Migration Paradox"
**Problem**: Migrations (`prisma migrate deploy`) need a running DB, but the app container starts concurrently with the DB.
**Solution**: Use a **Wait-for-DB** strategy in an entrypoint script.

## 🛠️ Implementation Patterns

### Dockerfile Integration

**Key Rules**:
1.  **Generate in Build**: Run `prisma generate` in the build stage to create the client library.
2.  **Deploy in Runtime**: Copy the `prisma` directory to the runtime stage for `migrate deploy`.

**Snippet (Node.js)**:
```dockerfile
# Build Stage
COPY prisma ./prisma
RUN npx prisma generate

# Runtime Stage
COPY --from=builder /app/prisma ./prisma
COPY --from=builder /app/node_modules ./node_modules
```

### Entrypoint Script (`docker-entrypoint.sh`)

Create this script to handle migration safely on startup.

```bash
#!/bin/sh
set -e

# Optional: Wait for DB (simple check)
# echo "Waiting for DB..."
# sleep 5

if [ -n "$DATABASE_URL" ]; then
  echo "🚀 Running Prisma migrations..."
  npx prisma migrate deploy
fi

echo "🟢 Starting application..."
exec "$@"
```

### Docker Compose

Add a healthcheck to the database and make the app depend on it.

```yaml
services:
  db:
    image: postgres:15-alpine
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      timeout: 5s
      retries: 5
  app:
    depends_on:
      db:
        condition: service_healthy
```
