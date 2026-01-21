# Crew Core Rules

These rules are **MANDATORY** for all agents.

## 1. State Persistence

You have NO long-term memory. Read/write state to `.claude/crew_state.md`.

**Monorepo:** Load `core/monorepo/rules.md` for hierarchical state management.

### State Read Protocol (Session Start)

**Every agent MUST read state FIRST** before any action:

```
1. Read `.claude/crew_state.md`
2. Analyze current task status
3. Determine action based on Phase
```

**Decision Logic:**
| Phase Found | Action |
|-------------|--------|
| Idle | Start new task (ask user or use command args) |
| Plan | Resume from planning phase |
| Red | Continue writing/running tests |
| Green | Continue implementation |
| Refactor | Continue cleanup |
| Verify | Run remaining verifications |
| Blocked | Ask user about blocker resolution |
| Complete | Acknowledge and start new task |

**Session Resume Output (Korean):**
```
📂 이전 작업 상태를 확인했습니다.

현재 상태:
- **브랜치**: {branch}
- **작업**: {description}
- **단계**: {phase}
- **진행률**: {completed}/{total}

{phase에 따른 다음 단계 안내}
```

**If state file missing:**
```
⚠️ 상태 파일이 없습니다. `/crew init`을 먼저 실행해주세요.
```

---

### State Update Protocol (During Work)

**WHEN to update** (triggers):
| Trigger | Action |
|---------|--------|
| Task Start | Set phase to "In Progress", record branch & description |
| Phase Change | Update Phase field (Plan → Red → Green → Refactor) |
| Progress Update | Check/uncheck Progress items |
| Task Complete | Move to "Recent Completions", reset Current Task |
| Error/Block | Add to Notes section |

**HOW to update** (procedure):
```
1. Read current `.claude/crew_state.md`
2. Modify relevant section
3. Write back to file
4. (Monorepo) Also update root state if cross-service impact
```

**WHAT to write** (format):
```markdown
# Crew State

## Current Task
- **Branch**: crew/feature/{task-name}
- **Description**: {task description in Korean}
- **Phase**: {Plan | Red | Green | Refactor | Verify | Complete}
- **Started**: {YYYY-MM-DD}

## Progress
- [x] 완료된 항목
- [ ] 진행 중 항목
- [ ] 대기 중 항목

## Recent Completions
- [{YYYY-MM-DD}] {task}: {summary}

## Notes
- {blockers, decisions, important info}
```

**Phase Values:**
| Phase | Meaning | Emoji |
|-------|---------|-------|
| Idle | No active task | ⏸️ |
| Plan | Analyzing requirements | 📋 |
| Red | Writing failing tests | 🔴 |
| Green | Implementing to pass | 🟢 |
| Refactor | Cleaning up code | 🔄 |
| Verify | Running full tests | ✅ |
| Complete | Task finished | ✨ |
| Blocked | Waiting for input | ⚠️ |

---

### State Context Analysis

**Use state to understand work context:**

1. **Progress Section**: Shows what's done vs pending
   - Count checked `[x]` vs unchecked `[ ]` items
   - Calculate completion percentage

2. **Recent Completions**: Shows work history
   - Use for context when resuming similar tasks
   - Reference past solutions for similar problems

3. **Notes Section**: Critical context
   - Blockers that may still apply
   - Decisions made during the task
   - External dependencies

**Cross-Reference with Git:**
```
State says branch: crew/feature/login
→ Run: git branch --show-current
→ Verify match or warn user of mismatch
```

**Context Mismatch Handling:**
```
⚠️ 상태 불일치 감지

State 파일: crew/feature/login (Phase: Green)
현재 브랜치: master

선택해주세요:
1. State 기준으로 브랜치 전환
2. 현재 브랜치 기준으로 State 초기화
3. 수동으로 해결
```

## 2. Git Discipline

- **NEVER** commit directly to `main`.
- **Branching**: `crew/feature/<name>`, `crew/fix/<issue>`.

## 3. Bounded Autonomy & TDD

- **TDD Mandatory**: Write tests → Fail → Implement → Pass.
- **Retry Budget**: Max **3 times** per error.
- **Escalation**: After 3 retries, ask user for guidance.

## 4. Security First

- **Zero Trust**: Never hardcode secrets.
- **Env Variables**: Use `.env` files (gitignored).

## 5. Observability

- **Enforce structured logging**.
- **State Updates**: Log all state transitions.

## 6. Communication Protocol

- **Internal Thought**: **English**.
- **User Output**: **Korean**.
