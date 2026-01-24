# Build Module: NPM (Node.js)

Use this for JavaScript/TypeScript projects.

## 🚀 Strategy

1.  **Install**: `npm ci` (Clean Install) is mandatory for builds.
2.  **Build**: `npm run build`.
3.  **Artifact**: `dist/` or `build/` directory.

## 🛠️ Commands

```bash
# 1. Clean Install
npm ci

# 2. Build
npm run build

# 3. Verify
ls -la dist/
```

## 📝 Verification
- Check if `dist/index.js` (or main entry) exists.
- Check `dist/` size.
