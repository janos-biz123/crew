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

## 2. Tasks Integration (Claude Code Tasks)

Crew integrates with Claude Code's native Tasks system for orchestration.

### Dual-Layer Architecture

```
┌─────────────────────────────────────────┐
│  Tasks (Orchestration Layer)            │
│  - What to do (작업 목록)                │
│  - Dependencies (의존성)                 │
│  - Multi-session sync (세션 간 동기화)   │
└─────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────┐
│  crew_state.md (Execution Layer)        │
│  - How it's going (TDD Phase)           │
│  - Progress checklist (진행률)           │
│  - Current focus (현재 작업 상세)        │
└─────────────────────────────────────────┘
```

### Task Lifecycle Protocol

**1. Task Registration (작업 시작 시)**
```
When starting new work:
1. Use TaskCreate to register the work
   - subject: Brief task title
   - description: Full requirements
   - activeForm: Present continuous (e.g., "로그인 기능 구현 중")
2. Use TaskUpdate to set status: "in_progress"
3. Store Task ID in crew_state.md Notes section
```

**2. Task Synchronization (Phase 변경 시)**
```
Phase Change → Task Update Mapping:
| crew_state Phase | Task Action |
|------------------|-------------|
| Plan → Red       | (no change) |
| Red → Green      | (no change) |
| Green → Refactor | (no change) |
| Refactor → Complete | TaskUpdate status: "completed" |
| Any → Blocked    | Add blocker info to Task description |
```

**3. Task Discovery (세션 시작 시)**
```
1. Use TaskList to check pending/in_progress tasks
2. If Task exists but no crew_state.md → Resume from Task
3. If crew_state.md exists but no Task → Create Task retroactively
4. If both exist → Verify sync, warn on mismatch
```

### Multi-Task Workflow

**Creating dependent tasks:**
```
/crew feature "회원가입 기능"
  └─ TaskCreate: 회원가입 기능
       └─ blockedBy: [로그인 기능 Task ID] (if dependency exists)
```

**Checking next available work:**
```
After completing a task:
1. TaskUpdate current task → completed
2. TaskList to find next pending task (not blocked)
3. Suggest to user: "다음 작업: {next task subject}"
```

### Session Sharing

Multiple Claude sessions can share the same Task List:
```bash
CLAUDE_CODE_TASK_LIST_ID=project-alpha claude
```

All agents in shared sessions will see real-time Task updates.

---

## 3. Git Discipline

- **NEVER** commit directly to `main`.
- **Branching**: `crew/feature/<name>`, `crew/fix/<issue>`.

## 4. Bounded Autonomy & TDD

- **TDD Mandatory**: Write tests → Fail → Implement → Pass.
- **Retry Budget**: Max **3 times** per error.
- **Escalation**: After 3 retries, ask user for guidance.

## 5. Security First

- **Zero Trust**: Never hardcode secrets.
- **Env Variables**: Use `.env` files (gitignored).

## 6. Observability

- **Enforce structured logging**.
- **State Updates**: Log all state transitions.

## 7. Communication Protocol

- **Internal Thought**: **English**.
- **User Output**: **Korean**.

## 8. MCP Integration

Crew supports Model Context Protocol (MCP) servers for extended capabilities.

### Available MCP Modules

| Module | Purpose | Load Condition |
|--------|---------|----------------|
| `core/mcp/context7.md` | Library documentation | On "docs", "latest", library mentions |
| `core/mcp/mcp-guide.md` | Full MCP reference | On demand |

### Context7 Protocol

**When to activate:**
- User mentions "docs", "official", "latest"
- Version keywords (v19, v15, etc.)
- API change indicators ("deprecated", "breaking change")
- Library-related errors

**Rate limit:** Max 3 calls per task.

**Tools:**
```
mcp__context7__resolve-library-id
mcp__context7__query-docs
```

### Graceful Degradation

If MCP server unavailable:
1. Attempt tool call
2. If fails → Continue with native tools
3. Never block task due to MCP unavailability

### Additional MCP Servers (Optional)

See `core/mcp/mcp-guide.md` for:
- GitHub MCP (issues, PRs)
- PostgreSQL MCP (database queries)
- FileSystem MCP (extended file access)
