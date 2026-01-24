# Verify Module: Security Scan

Vulnerability and secret scanning.

## 🚀 Strategy
- **Dependency Scan**: Check for known CVEs in libraries.
- **Secret Scan**: Check for hardcoded keys.

## 🛠️ Commands

### NPM Audit
```bash
npm audit --audit-level=high
```

### Python Safety
```bash
pip-audit
# Or: safety check
```

### General (Secret Scan)
Invoke `/crew sec` logic or `trivy fs .` if available.

### Container Scan (If Build Artifact exists)
If `build.artifact` is a Docker image:
```bash
trivy image <build.artifact>
# Or: docker scout quickview <build.artifact>
```

