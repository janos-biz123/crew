# CLAUDE.md

This file provides guidance to Claude Code when working with code in this repository.

## Project Overview

**Crew** - an intelligent engineering team providing `/crew` commands to deploy 12 specialized AI agents with TDD enforcement.

Supports both single projects and monorepo environments.

## Architecture

```
crew/
├── skill.md              # Entry point - command routing
├── agents/               # 12 specialized agents (lightweight)
│   ├── feature_agent.md
│   ├── fix_agent.md
│   ├── scan_agent.md     # → loads monorepo/scan.md if needed
│   ├── init_agent.md     # → loads monorepo/init.md if needed
│   ├── status_agent.md   # → loads monorepo/status.md if needed
│   └── ...
└── core/
    ├── core-rules.md     # Core rules (lightweight)
    └── monorepo/         # Loaded on demand
        ├── rules.md      # Monorepo state management
        ├── routing.md    # Service selection
        ├── scan.md       # Multi-service scan
        ├── init.md       # Monorepo initialization
        └── status.md     # Aggregate status
```

## Command Usage

```bash
# Basic
/crew <sub-command> "<instruction>"
/crew "<instruction>"

# Monorepo
/crew <sub-command> "<service>: <instruction>"
/crew <sub-command> "<instruction> (<service-a> + <service-b>)"
```

## Available Agents

| Command | Purpose |
|---------|---------|
| `/crew feature` | Implement features with TDD |
| `/crew fix` | Root cause analysis and fix |
| `/crew ui` | UI components |
| `/crew api` | Backend & API |
| `/crew db` | Database & migrations |
| `/crew sec` | Security scanning |
| `/crew build` | Build artifacts |
| `/crew release` | Versioning & tags |
| `/crew verify` | Run verifications |
| `/crew init` | Project setup |
| `/crew scan` | Analyze structure |
| `/crew status` | Show status |
| `/crew help` | Show help & usage |

## Core Rules

1. **Tasks**: Use Claude Code Tasks for orchestration (TaskCreate, TaskList, TaskUpdate)
2. **State**: Read/write `.claude/crew_state.md` for TDD phase tracking
3. **Git**: Never commit to `main`. Use `crew/feature/...` or `crew/fix/...`
4. **TDD**: Write tests → Fail → Implement → Pass
5. **Retry**: Max 3 times per error
6. **Security**: Never hardcode secrets
7. **Language**: Think English, respond Korean

## Tasks Integration

Crew uses dual-layer state management:
- **Tasks** (Claude Code): Orchestration, dependencies, multi-session sync
- **crew_state.md**: TDD phases, progress checklist, current focus

```
Tasks (What to do) → crew_state.md (How it's going)
```

## Lazy Loading Pattern

Monorepo modules are loaded **only when needed**:

```
Single Project:
  skill.md → agents/X_agent.md → core/core-rules.md

Monorepo:
  skill.md → core/monorepo/routing.md → agents/X_agent.md
           → core/monorepo/rules.md
```

This keeps context small for single projects.
