# Monorepo Routing

Routing logic for monorepo environments. Load this when monorepo is detected.

## Detection Logic

```
1. Check for .claude/services.json (initialized monorepo)
2. Check for multiple subdirectories with project markers
3. If monorepo detected, enable service selection mode
```

## Service Selection Protocol

When monorepo is detected and service not specified:

### Step 1: Parse Command for Service Hints

```
"/crew feature backend-api: Add endpoint" → service: backend-api
"/crew fix bug (api + frontend)" → services: [api, frontend]
"/crew ui button style" → service: (needs selection)
```

### Step 2: Smart Service Inference

Infer service based on keywords and detected service types:

| Keywords | Inferred Service Type |
|----------|----------------------|
| 인증, 로그인, JWT, 토큰, auth | Backend (auth-related) |
| UI, 컴포넌트, 스타일, 버튼, 페이지 | Frontend |
| API, 엔드포인트, 백엔드, 서버 | Backend |
| DB, 스키마, 마이그레이션, 테이블 | Database/Shared |
| 게이트웨이, 라우팅, 프록시 | Gateway |
| 공통, 공유, 라이브러리 | Shared Library |

### Step 3: Prompt if Ambiguous (Korean)

Dynamically generate prompt based on detected services:
```
"이 모노레포에서 작업할 서비스를 선택해주세요:

🔧 백엔드:
  {numbered list of backend services}

🖥️ 프론트엔드:
  {numbered list of frontend services}

📦 공유 모듈:
  {numbered list of shared modules}

🔗 여러 서비스:
  N. {backend} + {frontend} (크로스 서비스)

선택 (번호 또는 서비스명):"
```

## Execution Flows

### Monorepo Flow

1. **Detect Monorepo**: Check for `.claude/services.json` or multiple service directories
2. **Parse Service**: Extract service name from command or prompt user
3. **Switch Context**: Change working directory to service folder
4. **Load Agent**: Read the corresponding Agent File
5. **Execute**: Follow workflow with service-specific context
6. **Update States**: Update both service state AND root overview state

### Cross-Service Flow

1. **Parse Services**: Extract all service names from command
2. **Plan Order**: Determine execution order (usually backend first)
3. **Execute Sequentially**: Run agent workflow for each service
4. **Verify Integration**: Check cross-service communication
5. **Update All States**: Update all affected service states and root overview

## Interactive Menu (Monorepo)

```text
🤖 **Crew Ready** (Monorepo Mode)

📦 감지된 서비스: {count}개
{service_list_summary}

무엇을 도와드릴까요?

**서비스 지정 작업:**
- `/crew feature "<service>: <기능명>"` : 특정 서비스 기능
- `/crew fix "<service>: <버그설명>"` : 특정 서비스 버그

**크로스 서비스 작업:**
- `/crew feature "<기능명> (<backend> + <frontend>)"` : 백엔드 + 프론트

**전체 관리:**
- `/crew status` : 모든 서비스 현황
- `/crew status <service>` : 특정 서비스 현황
- `/crew verify --all` : 전체 검증
- `/crew scan` : 서비스 맵 재분석
```

## Supported Structures

Crew supports various monorepo patterns:

**Polyrepo Style** (each service has own .git):
```
monorepo/
├── service-a/.git/
├── service-b/.git/
└── shared/.git/
```

**True Monorepo** (single .git at root):
```
monorepo/
├── .git/
├── packages/
│   ├── service-a/
│   └── service-b/
└── libs/
```

**Workspace-based** (pnpm, yarn, npm workspaces):
```
monorepo/
├── .git/
├── pnpm-workspace.yaml
├── apps/
│   ├── web/
│   └── api/
└── packages/
```
