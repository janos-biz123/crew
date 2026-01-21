# Monorepo Status

Extended status reporting for monorepo environments.

## Status Modes

### All Services (`/crew status`)

1. Read root `.claude/crew_state.md` (overview)
2. Read `.claude/services.json`
3. Aggregate status from each service

### Specific Service (`/crew status <service>`)

1. Navigate to service directory
2. Read `<service>/.claude/crew_state.md`
3. Run git commands in service directory

## Output Templates (Korean)

### Overview Output

```markdown
# 모노레포 상태 개요

## 프로젝트 정보
- **타입**: 모노레포
- **서비스 수**: {count}개
- **활성 작업**: {active_count}개

## 서비스별 현황

### 🔧 백엔드
| 서비스 | 브랜치 | 작업 | 상태 |
|--------|--------|------|------|
| {service} | {branch} | {task} | {emoji} |

### 🖥️ 프론트엔드
| 서비스 | 브랜치 | 작업 | 상태 |
|--------|--------|------|------|
| {service} | {branch} | {task} | {emoji} |

### 📦 공유 모듈
| 모듈 | 브랜치 | 작업 | 상태 |
|------|--------|------|------|
| {module} | main | - | ✅ Clean |

## 활성 작업 요약
1. [{service}] {task_description} - {phase}

## 최근 완료
- [{date}] {service}: {completed_task}

## 권장 사항
(제안: "{recommendation}")
```

### Service-Specific Output

```markdown
# 서비스 상태: {service_name}

## 컨텍스트
- **서비스**: {service_name}
- **타입**: {service_type}
- **프레임워크**: {framework}
- **브랜치**: `{branch_name}`
- **최근 커밋**: `{commit_message}`

## 현재 작업
- **태스크**: {task_description}
- **단계**: {phase}
- **시작일**: {start_date}

## 진행 상황
- [x] 완료된 항목
- [ ] 진행 중 항목

## 파일 변경
- `M` {modified_file}
- `A` {added_file}

## 관련 서비스
- **의존**: {depends_on}
- **영향**: {affects}

## 권장 사항
(제안: "{recommendation}")
```

## Status Emoji Legend

| Emoji | Meaning |
|-------|---------|
| ✅ | Clean / Completed |
| 🔄 | In Progress |
| ⏸️ | Paused |
| ⚠️ | Issues / Blocked |
| 🆕 | New / Not Started |

## Aggregation Logic

```
1. Read .claude/services.json for service list
2. For each service:
   - Check {service}/.claude/crew_state.md
   - Run: cd {service} && git branch --show-current
   - Run: cd {service} && git status -s | head -5
3. Combine into overview table
4. Identify active tasks
5. Generate recommendations
```

## Recommendations Engine

| Condition | Recommendation |
|-----------|----------------|
| Uncommitted changes | "변경사항을 커밋하세요" |
| Tests pending | "테스트를 실행하세요: `/crew verify`" |
| Long-running task | "작업이 {n}일 이상 진행 중입니다" |
| Clean state | "새 작업 시작 준비 완료: `/crew feature`" |
| Multiple active | "여러 작업 진행 중. 하나씩 완료 권장" |
