# Verify Module: Unit Tests

Logic verification using test frameworks.

## 🚀 Strategy
- **Coverage**: Check if coverage meets threshold (if configured).
- **Isolation**: Tests should not depend on external live services (mock DBs).

## 🛠️ Commands

### Jest / Vitest
```bash
npm test
# Or: npm test -- --coverage
```

### Pytest
```bash
pytest
# Or: pytest --cov=.
```

### Go Test
```bash
go test ./...
```
