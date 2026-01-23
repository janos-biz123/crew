# /crew - Intelligent Engineering Crew

Your engineering team with TDD enforcement, secure pipelines, and persistent state management.

## Command Syntax

```bash
# Explicit routing
/crew <sub-command> "<instruction>"

# Smart routing (auto-detects agent)
/crew "<instruction>"
```

## Smart Routing (Auto-Detection)

If no sub-command provided, analyze the intent:

| Keywords | Agent |
|----------|-------|
| Create, Add, Build, Make | `feature` |
| Fix, Error, Broken, Crash, Bug | `fix` |
| Style, Color, Layout, Component | `ui` |
| API, Backend, Endpoint, Route | `api` |
| DB, Schema, Migration, Table | `db` |
| Audit, Scan, Vulnerability | `sec` |
| Build, Compile, Bundle, Docker | `build` |
| Version, Tag, Changelog, Release | `release` |
| Test, Verify, Check, Lint | `verify` |
| Init, Setup, Configure | `init` |
| Status, Progress, State | `status` |

**If unsure**: "이 작업은 `[Agent]` 에이전트에게 적합해 보입니다. 진행할까요?"

## Routing Table

| Sub-command | Agent File | Purpose |
|-------------|------------|---------|
| `feature` | `agents/feature_agent.md` | Implement features with TDD |
| `fix` | `agents/fix_agent.md` | Reproduce and fix bugs |
| `ui` | `agents/ui_agent.md` | UI components |
| `api` | `agents/api_agent.md` | Backend & API |
| `db` | `agents/db_agent.md` | Database & migrations |
| `sec` | `agents/sec_agent.md` | Security scanning |
| `build` | `agents/build_agent.md` | Build artifacts |
| `release` | `agents/release_agent.md` | Versioning & tags |
| `verify` | `agents/verify_agent.md` | Run verifications |
| `init` | `agents/init_agent.md` | Project setup |
| `scan` | `agents/scan_agent.md` | Analyze structure |
| `status` | `agents/status_agent.md` | Show status |

## Execution Instructions

### Step 0: Tasks Orchestration (Claude Code Tasks)

Before starting any work, integrate with Claude Code's Tasks system:

**A. Session Start - Check Existing Tasks:**
```
1. Use TaskList to see all tasks
2. Look for tasks with status "in_progress" or "pending"
3. If in_progress task exists → Resume that work
4. If only pending tasks → Pick one and start
5. If no tasks → Proceed with user's command
```

**B. Starting New Work:**
```
1. Use TaskCreate:
   - subject: "{agent_type}: {brief description}"
   - description: Full instruction from user
   - activeForm: "{Korean present continuous}" (e.g., "로그인 기능 구현 중")
2. Use TaskUpdate: status → "in_progress"
3. Proceed to Step 1
```

**C. Work Completion:**
```
1. Use TaskUpdate: status → "completed"
2. Use TaskList to find next available task
3. Suggest: "✅ 완료! 다음 작업: {next task}" or "모든 작업 완료!"
```

**D. Creating Dependencies (Optional):**
```
When user specifies order:
"/crew feature A 완료 후 B 진행"
→ Create Task B with blockedBy: [Task A ID]
```

---

### Step 1: Detect Project Type

Check if monorepo:
- `.claude/services.json` exists → Monorepo
- Multiple subdirectories with project markers → Monorepo
- Otherwise → Single project

### Step 2: Load Appropriate Logic

**Single Project:**
1. Load Agent: Read `agents/{command}_agent.md`
2. Execute: Follow workflow (Analyze → Plan → Implement → Verify)
3. State: Update `.claude/crew_state.md`

**Monorepo:**
1. Load: Read `core/monorepo/routing.md` for service selection
2. Parse Service: Extract from command or prompt user
3. Switch Context: Change to service directory
4. Load Agent: Read `agents/{command}_agent.md`
5. Execute: Follow workflow with service context
6. Update States: Service state AND root overview

## Critical Rules

1. **Language**: Think in English, respond in **Korean**
2. **State**: Commit after each successful step
3. **Git**: Never commit to `main`. Use `crew/feature/...` or `crew/fix/...`
4. **TDD**: Write tests → Fail → Implement → Pass
5. **Security**: Never hardcode secrets
6. **Bounded**: Max **3 retries** per error

## Interactive Menu

**Single Project:**
```
🤖 **Crew Ready**

무엇을 도와드릴까요?

- `/crew feature "기능명"` : 기능 구현 (TDD)
- `/crew fix "버그설명"` : 버그 수정
- `/crew init` : 초기 설정
- `/crew status` : 상태 확인
- `/crew verify` : 전체 검증
```

**Monorepo:** (Load `core/monorepo/routing.md` for full menu)

## Monorepo Support

For monorepo environments, additional modules are loaded on demand:

| Module | When Loaded |
|--------|-------------|
| `core/monorepo/routing.md` | Service selection, cross-service flow |
| `core/monorepo/scan.md` | Multi-service scan |
| `core/monorepo/init.md` | Monorepo initialization |
| `core/monorepo/status.md` | Aggregate status |
| `core/monorepo/rules.md` | Monorepo-specific rules |

### Quick Reference

```bash
# Service-specific
/crew feature "<service>: <instruction>"

# Cross-service
/crew feature "<instruction> (<service-a> + <service-b>)"

# Status
/crew status              # All services
/crew status <service>    # Specific service
```
