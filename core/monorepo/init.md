# Monorepo Initialization

Extended initialization logic for monorepo environments.

## Detection Prompt

When monorepo is detected:

```
"모노레포 프로젝트가 감지되었습니다.

📦 감지된 서비스: {count}개
{service_list}

다음 중 선택해주세요:
1. 전체 모노레포 초기화 (루트 + 모든 서비스)
2. 특정 서비스만 초기화
3. 루트만 초기화 (서비스 개별 관리)

선택:"
```

## Additional Interview Questions

For monorepo, ask these additional questions (Korean):

- **Service Scope**: "주로 작업하는 서비스가 있나요?"
- **Cross-Service**: "서비스 간 연동 작업이 빈번한가요?"
- **Shared State**: "공유 상태 관리가 필요한가요?"

## Directory Structure

```
monorepo-root/
├── .claude/
│   ├── crew_config.md      # Global config
│   ├── crew_style.md       # Global style guide
│   ├── crew_state.md       # Overview state
│   └── services.json       # Service registry
├── service-a/
│   └── .claude/
│       └── crew_state.md   # Service-specific state
└── service-b/
    └── .claude/
        └── crew_state.md   # Service-specific state
```

## Config Templates

### crew_config.md (Monorepo)

```markdown
# Crew Configuration (Monorepo)

## Project Info
- **Name**: {project_name}
- **Type**: Monorepo
- **Services**: {service_count}
- **Style**: Polyrepo / True Monorepo

## Default Service
- **Primary**: {primary_service}
- **Reason**: 가장 자주 작업하는 서비스

## Cross-Service Settings
- **API First**: Backend 변경 시 Frontend 연동 체크
- **Shared Types**: 공유 모듈 타입 동기화

## Service Commands
| Service | Test | Build | Dev |
|---------|------|-------|-----|
| {service} | {test_cmd} | {build_cmd} | {dev_cmd} |
```

### crew_style.md (Monorepo)

```markdown
# Crew Style Guide (Monorepo)

## Code Conventions

### General
- **Indentation**: {indent_style}
- **Quotes**: {quote_style}
- **Semicolons**: {semicolon_style}

### Naming
| Type | Convention | Example |
|------|------------|---------|
| Variables | camelCase | `userName`, `isActive` |
| Functions | camelCase | `getUserById`, `handleSubmit` |
| Components | PascalCase | `LoginPage.jsx`, `UserCard.vue` |
| Constants | UPPER_SNAKE | `MAX_RETRY_COUNT`, `API_BASE_URL` |

## Git Workflow

### Branch Naming
- `crew/feature/<description>` - New features
- `crew/fix/<description>` - Bug fixes
- `crew/refactor/<description>` - Refactoring

### Commit Message Format
```
{commit_format}
```

## Service-Specific Rules

| Service | Special Rules |
|---------|---------------|
| {backend_services} | 3-Layer Architecture (Controller → Service → Model) |
| {frontend_services} | Component-based, State management pattern |
```

### services.json

```json
{
  "type": "monorepo",
  "style": "polyrepo",
  "services": [
    {
      "name": "service-name",
      "path": "./service-name",
      "type": "backend",
      "framework": "express",
      "hasGit": true,
      "commands": {
        "test": "npm test",
        "build": "npm run build",
        "dev": "npm run dev"
      }
    }
  ],
  "relationships": [
    {
      "from": "backend",
      "to": "frontend",
      "type": "api-consumer"
    }
  ]
}
```

### crew_state.md (Root - Monorepo Overview)

```markdown
# Crew Monorepo State

## Active Tasks
| Service | Branch | Task | Status | Updated |
|---------|--------|------|--------|---------|
| - | - | - | ⏸️ Idle | {date} |

## Recent Completions
(없음)

## Cross-Service Work
(없음)

## Notes
- 모노레포 초기화 완료: {date}
- 등록된 서비스: {service_count}개
```

### crew_state.md (Service-Specific)

Create this file in each service's `.claude/` directory:

```markdown
# Crew State - {service_name}

## Current Task
- **Branch**: -
- **Description**: -
- **Phase**: Idle
- **Started**: -

## Progress
- [ ] 대기 중

## Recent Completions
(없음)

## Dependencies
- **Upstream**: (이 서비스가 의존하는 서비스)
- **Downstream**: (이 서비스에 의존하는 서비스)

## Notes
- 서비스 초기화 완료: {date}
```

## Completion Message

```
✅ 모노레포 초기화 완료!

📦 등록된 서비스: {count}개
{service_summary}

📁 생성된 파일:
- 루트:
  - .claude/crew_config.md (환경 설정)
  - .claude/crew_style.md (코드 스타일)
  - .claude/crew_state.md (상태 관리)
  - .claude/services.json (서비스 레지스트리)
- 각 서비스:
  - {service}/.claude/crew_state.md (서비스별 상태)

🚀 사용법:
- `/crew status` - 전체 현황
- `/crew feature "<service>: <기능>"` - 특정 서비스 작업
- `/crew feature "<기능> (<service-a> + <service-b>)"` - 크로스 서비스 작업
```
