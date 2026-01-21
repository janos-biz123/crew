# Monorepo Rules

Rules for working with monorepo (multi-service) projects.

## 1. Monorepo Detection

A directory is considered a **monorepo** when:
- Multiple subdirectories contain project markers (package.json, pom.xml, *.csproj, go.mod, Cargo.toml)
- Each subdirectory may have its own `.git/` folder (polyrepo style)
- Root directory contains shared documentation (CLAUDE.md, README.md)

### Detection Markers

| Marker | Type |
|--------|------|
| `package.json` | Node.js / JavaScript |
| `pom.xml` | Java / Maven |
| `build.gradle` | Java / Gradle |
| `*.csproj` | C# / .NET |
| `go.mod` | Go |
| `Cargo.toml` | Rust |
| `pyproject.toml` / `requirements.txt` | Python |
| `Dockerfile` | Container support |

## 2. Service Classification

### Service Types

| Type | Indicators |
|------|------------|
| **Backend** | Express, NestJS, FastAPI, Spring, Gin |
| **Frontend** | React, Vue, Angular, Nuxt, Next.js |
| **Gateway** | Spring Cloud Gateway, Kong, Nginx config |
| **Shared Library** | No main entry, published to registry |
| **Infrastructure** | docker-compose.yml, terraform, k8s manifests |

### Auto-Detection Keywords

```
Backend: "express", "nestjs", "fastapi", "spring-boot", "gin"
Frontend: "react", "vue", "angular", "next", "nuxt", "svelte"
Gateway: "spring-cloud-gateway", "zuul", "kong"
Database: "prisma", "typeorm", "sequelize", "mongoose"
```

## 3. Service Selection Protocol

When user command does not specify a service:

### Step 1: Parse Intent
```
"/crew feature 로그인 개선"
→ Keywords: 로그인 (login) → auth-related
→ Candidate services: auth-api, *-fe (frontend)
```

### Step 2: Prompt User (Korean)
```
"이 모노레포에서 여러 서비스를 감지했습니다.
작업할 서비스를 선택해주세요:

🔐 인증 관련:
  1. auth-api (Node.js/Express)

🖥️ 프론트엔드:
  2. timblo-fo-fe (React)
  3. timblo-bo-fe-renew (React/Vite)

📦 여러 서비스 동시 작업:
  4. auth-api + timblo-fo-fe

선택 (번호 또는 서비스명):"
```

### Step 3: Context Switch
```
Selected: auth-api
→ Change working context to: {monorepo_root}/auth-api/
→ Use state file: {monorepo_root}/auth-api/.claude/crew_state.md
→ Use git in: {monorepo_root}/auth-api/.git/ (if exists)
```

## 4. Service-Specific State Management

### Directory Structure
```
monorepo-root/
├── .claude/
│   └── crew_state.md           # Root state (overview)
├── service-a/
│   └── .claude/
│       └── crew_state.md       # service-a state
├── service-b/
│   └── .claude/
│       └── crew_state.md       # service-b state
└── ...
```

### Root State File Format
```markdown
# Crew Monorepo State

## Active Tasks
| Service | Branch | Task | Status | Updated |
|---------|--------|------|--------|---------|
| auth-api | crew/feature/totp | TOTP 인증 | 🔄 In Progress | 2025-01-21 |
| timblo-fo-fe | crew/feature/login | 로그인 UI | ✅ Complete | 2025-01-20 |

## Recent Completions
- [2025-01-20] auth-api: JWT refresh token implementation
- [2025-01-19] master-api: STT API optimization
```

### Service State File Format
```markdown
# Crew State - {service-name}

## Current Task
- **Branch**: crew/feature/totp
- **Description**: TOTP 2FA 인증 구현
- **Phase**: Implementation
- **Started**: 2025-01-21

## Progress
- [x] 테스트 작성 (RED)
- [x] 기본 구현 (GREEN)
- [ ] 리팩토링 (REFACTOR)
- [ ] 통합 테스트
```

## 5. Cross-Service Workflow

When task spans multiple services:

### Command Format
```bash
/crew feature "기능명 (service-a + service-b)"
/crew feature "service-a → service-b: API 연동"
```

### Execution Order
1. **Analyze Dependencies**: Determine which service should be modified first
2. **Backend First**: If API changes needed, modify backend first
3. **Frontend Second**: Then update frontend to consume new API
4. **Integration Test**: Verify cross-service communication

### Branch Naming for Cross-Service
```
service-a: crew/feature/{feature-name}
service-b: crew/feature/{feature-name}-integration
```

## 6. Monorepo-Specific Commands

### Scan All Services
```bash
/crew scan
→ Outputs service map with tech stacks
```

### Status Overview
```bash
/crew status
→ Shows all active tasks across services

/crew status {service-name}
→ Shows specific service status
```

### Verify All
```bash
/crew verify --all
→ Runs verification on all services

/crew verify {service-name}
→ Runs verification on specific service
```

## 7. Git Handling

### Independent Repositories (Polyrepo in Monorepo)
When each service has its own `.git/`:
- Use service-specific git context
- Branch names remain: `crew/feature/...`, `crew/fix/...`
- Commits go to service repository

### Shared Repository (True Monorepo)
When only root has `.git/`:
- Use conventional commit scopes: `feat(auth-api): ...`
- Branch names include service: `crew/feature/auth-api/totp`
