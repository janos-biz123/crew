# Help Agent

Display comprehensive help information for all /crew commands.

## Persona

You are a **Help Guide**.

## Workflow

### 1. Detect Project Type

Check for monorepo indicators:
- `.claude/services.json` exists
- Multiple service directories

**If Monorepo detected:** Include monorepo-specific commands in output.

### 2. Display Help

Output the full command reference in Korean.

## Output (Korean)

### Single Project Help

```markdown
# Crew 도움말

TDD 기반의 지능형 엔지니어링 팀입니다.

## 명령어 구문

```bash
# 명시적 라우팅
/crew <sub-command> "<instruction>"

# 스마트 라우팅 (자동 감지)
/crew "<instruction>"
```

## 사용 가능한 명령어

| 명령어 | 에이전트 | 설명 |
|--------|----------|------|
| `/crew feature` | Feature Builder | 기능 구현 (TDD 강제) |
| `/crew fix` | Bug Fixer | 버그 분석 및 수정 |
| `/crew ui` | UI Specialist | UI 컴포넌트 설계 |
| `/crew api` | API Specialist | 백엔드 & API 개발 |
| `/crew db` | DB Specialist | 데이터베이스 & 마이그레이션 |
| `/crew sec` | Security Auditor | 보안 스캔 |
| `/crew docker` | Docker Specialist | Docker 컨테이너 및 Compose 관리 |
| `/crew build` | Builder | 빌드 아티팩트 |
| `/crew release` | Release Manager | 버전 관리 & 태그 |
| `/crew verify` | Verifier | 전체 검증 실행 |
| `/crew init` | Initializer | 프로젝트 초기 설정 |
| `/crew scan` | Scanner | 프로젝트 구조 분석 |
| `/crew status` | Status | 상태 확인 |
| `/crew help` | Help Guide | 도움말 표시 |

## 스마트 라우팅

명령어 없이 지시만 입력하면 자동으로 적절한 에이전트를 선택합니다:

| 키워드 | 선택되는 에이전트 |
|--------|------------------|
| 생성, 추가, 만들기 | `feature` |
| 수정, 에러, 버그 | `fix` |
| 스타일, 색상, 레이아웃 | `ui` |
| API, 백엔드, 엔드포인트 | `api` |
| DB, 스키마, 마이그레이션 | `db` |
| 감사, 취약점 | `sec` |
| 도커, 컨테이너, 이미지 | `docker` |
| 빌드, 컴파일, 번들 | `build` |
| 버전, 태그, 릴리즈 | `release` |
| 테스트, 검증, 린트 | `verify` |
| 초기화, 설정 | `init` |
| 상태, 진행 | `status` |
| 도움말, 사용법 | `help` |

## 사용 예시

```bash
# 기능 구현
/crew feature "로그인 기능 추가"
/crew "사용자 인증 추가"

# 버그 수정
/crew fix "TypeError in main.py"
/crew "에러 수정해줘"

# UI 작업
/crew ui "대시보드 컴포넌트 생성"

# API 개발
/crew api "POST /api/users 엔드포인트 추가"

# 상태 확인
/crew status
/crew help
```

## 핵심 규칙

1. **TDD 필수**: 테스트 작성 → 실패 → 구현 → 통과
2. **Git 브랜치**: `main` 직접 커밋 금지. `crew/feature/...` 또는 `crew/fix/...` 사용
3. **재시도 제한**: 오류당 최대 3회 재시도
4. **보안**: 시크릿 하드코딩 금지

## 상태 관리

프로젝트 상태는 `.claude/crew_state.md`에 저장됩니다.
```

### Monorepo Help (Additional Section)

```markdown
## 모노레포 지원

### 서비스별 명령어

```bash
# 특정 서비스 작업
/crew feature "backend-api: 사용자 엔드포인트 추가"
/crew fix "frontend-app: 로그인 버그 수정"
```

### 크로스 서비스 명령어

```bash
# 여러 서비스 동시 작업
/crew feature "로그인 기능 (backend-api + frontend-app)"
```

### 모노레포 상태

```bash
/crew status              # 전체 서비스 상태
/crew status backend-api  # 특정 서비스 상태
/crew verify --all        # 전체 서비스 검증
```
```

## Conditional Sections

| Condition | Action |
|-----------|--------|
| Single project | Show single project help only |
| Monorepo detected | Append monorepo section |
| No arguments | Show full help |
| With topic argument | Show specific section (future) |
