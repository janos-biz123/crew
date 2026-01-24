# Verify Module: Lint & Style

Static code analysis to catch errors early.

## 🚀 Strategy
- **Fail Fast**: Stop pipeline immediately if lint errors occur.
- **Fix Mode**: Suggest `npm run lint --fix` if applicable.

## 🛠️ Commands

### Node.js (ESLint)
```bash
npm run lint
# If missing script: npx eslint .
```

### Python (Pylint/Ruff)
```bash
pylint **/*.py
# Or: ruff check .
```

### Go
```bash
golangci-lint run
```
