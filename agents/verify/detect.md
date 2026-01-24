# Verify Detection Protocol

Rules to identify testing and linting tools.

## 🔍 Rules

| Type | Trigger Files | Module |
| :--- | :--- | :--- |
| **Lint (JS/TS)** | `.eslintrc*`, `eslint.config.js` | `agents/verify/lint.md` |
| **Lint (Python)** | `.pylintrc`, `pyproject.toml` (pylint/ruff) | `agents/verify/lint.md` |
| **Unit (JS/TS)** | `jest.config.js`, `vitest.config.*` | `agents/verify/unit.md` |
| **Unit (Python)** | `pytest.ini`, `tests/` folder | `agents/verify/unit.md` |
| **E2E/Integration** | `cypress.config.js`, `playwright.config.ts` | `agents/verify/e2e.md` |
| **Security** | `package.json`, `requirements.txt` | `agents/verify/security.md` |

## 🧪 Execution Priority
1. **Security** (Fastest, High Impact)
2. **Lint** (Fast, Static)
3. **Unit** (Medium, Logic)
4. **Integration/E2E** (Slow, System)
