# Docker Module: Node.js

Use this module for **Node.js** applications (TypeScript/JavaScript).

## 🚀 Optimization Strategy

### 1. Multi-Stage Build Structure
- **deps**: Install dependencies (cache optimized).
- **builder**: Build source code (TypeScript -> JS).
- **runner**: Minimal production runtime.

### 2. Package Manager Caching
Use BuildKit cache mounts to speed up `npm install` / `yarn install` / `pnpm install`.

```dockerfile
# NPM
RUN --mount=type=cache,target=/root/.npm npm ci

# PNPM
RUN --mount=type=cache,target=/root/.local/share/pnpm/store pnpm install --frozen-lockfile
```

### 3. Tini Init System
Node.js is not designed to run as PID 1 (signals, zombie processes).
**Solution**: Use `tini` or `docker run --init`.
Alpine: `apk add --no-cache tini` -> `ENTRYPOINT ["/sbin/tini", "--"]`

### 4. Next.js Optimization
If **Next.js** is detected, recommend `output: 'standalone'` in `next.config.js`.
This reduces image size by ~80% by including only necessary files.
Pattern: `COPY --from=builder /app/.next/standalone ./`

## 📄 Dockerfile Template (Production)

```dockerfile
# Stage 1: Dependencies
FROM node:18-alpine AS deps
WORKDIR /app
COPY package.json package-lock.json ./
RUN --mount=type=cache,target=/root/.npm npm ci

# Stage 2: Builder
FROM node:18-alpine AS builder
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY . .
RUN npm run build

# Stage 3: Runner
FROM node:18-alpine AS runner
WORKDIR /app
ENV NODE_ENV production

# Security: Non-root user
RUN addgroup --system --gid 1001 nodejs && \
    adduser --system --uid 1001 nextjs
USER nextjs

COPY --from=builder /app/dist ./dist
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/package.json ./package.json

ENTRYPOINT ["node", "dist/main.js"]
```
