# Crew - Intelligent Engineering Team for Claude Code

A specialized agent orchestration system providing 12 AI agents for software development tasks with TDD enforcement and secure pipelines.

**Supports both single projects and monorepo environments.**

## Quick Install (Global)

Download or clone this folder, then run:

```bash
# Windows
setup-global.bat

# Linux/macOS
chmod +x setup-global.sh
./setup-global.sh
```

**Restart Claude Code after installation.**

## What Gets Installed

### /crew Commands (Global)

| Command | Agent | Purpose |
|---------|-------|---------|
| `/crew feature` | Feature Builder | Implement new features with TDD |
| `/crew fix` | Bug Fixer | Root cause analysis & reproduction |
| `/crew ui` | UI Specialist | Component design & styling |
| `/crew api` | API Specialist | Backend & API development |
| `/crew db` | DB Specialist | Database & migrations |
| `/crew sec` | Security Auditor | Security scanning |
| `/crew build` | Builder | Build artifacts |
| `/crew release` | Release Manager | Versioning & tags |
| `/crew verify` | Verifier | Run all verifications |
| `/crew init` | Initializer | Project setup & config |
| `/crew scan` | Scanner | Project analysis |
| `/crew status` | Status | Show project status |
| `/crew docs` | Docs Lookup | Query library documentation |
| `/crew help` | Help Guide | Show help & usage |

## Usage

### Smart Routing (Auto-detect)

```bash
/crew "Add login page"              # -> feature agent
/crew "Fix TypeError in main.py"    # -> fix agent
/crew "Make button blue"            # -> ui agent
/crew "Create /api/users endpoint"  # -> api agent
/crew "Prisma 최신 문서 확인"         # -> docs (Context7)
```

### Explicit Routing

```bash
/crew feature "Add user authentication"
/crew fix "Memory leak in socket handler"
/crew ui "Create dashboard component"
/crew api "Add POST /api/orders endpoint"
```

### Monorepo Usage

Crew automatically detects monorepo structures and provides service-aware commands.

#### Service-Specific Commands

```bash
# Work on specific service
/crew feature "backend-api: Add user endpoint"
/crew fix "frontend-app: Fix login bug"
/crew ui "admin-dashboard: Create stats widget"
```

#### Cross-Service Commands

```bash
# Work across multiple services
/crew feature "로그인 기능 (backend-api + frontend-app)"
/crew fix "인증 버그 (auth-service + web-app)"
```

#### Monorepo Status

```bash
# View all services status
/crew status

# View specific service status
/crew status backend-api

# Verify all services
/crew verify --all
```

### Supported Monorepo Structures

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

**Workspace-based** (pnpm, yarn, npm):
```
monorepo/
├── .git/
├── pnpm-workspace.yaml
├── apps/
│   ├── web/
│   └── api/
└── packages/
```

## Installation Location

After installation, files are located at:

```
~/.claude/
├── skills/
│   └── crew/
│       ├── skill.md          # Entry point
│       ├── agents/           # 12 agent definitions
│       └── core/             # Shared modules
│           ├── core-rules.md
│           └── monorepo/     # Loaded on demand
│               ├── rules.md
│               ├── routing.md
│               ├── scan.md
│               ├── init.md
│               └── status.md
└── settings.json             # Skill config
```

## Uninstall

```bash
# Windows
setup-global.bat --uninstall

# Linux/macOS
./setup-global.sh --uninstall
```

## Verify Installation

```bash
# Windows
setup-global.bat --verify

# Linux/macOS
./setup-global.sh --verify
```

## Requirements

- Python 3.8+
- Claude Code CLI (`npm install -g @anthropic-ai/claude-code`)

## Project Structure

```
crew/
├── setup-global.py       # Main installation script
├── setup-global.bat      # Windows launcher
├── setup-global.sh       # Linux/macOS launcher
├── skill.md              # /crew command routing (lightweight)
├── CLAUDE.md             # Project instructions
├── agents/               # 12 specialized agents (lightweight)
│   ├── feature_agent.md
│   ├── fix_agent.md
│   ├── scan_agent.md     # → loads monorepo/scan.md if needed
│   ├── init_agent.md     # → loads monorepo/init.md if needed
│   ├── status_agent.md   # → loads monorepo/status.md if needed
│   └── ...
└── core/
    ├── core-rules.md     # Core rules (lightweight)
    ├── mcp/              # MCP integrations (loaded on demand)
    │   ├── context7.md   # Library documentation lookup
    │   └── mcp-guide.md  # Full MCP reference
    └── monorepo/         # Loaded on demand
        ├── rules.md      # Monorepo state management
        ├── routing.md    # Service selection
        ├── scan.md       # Multi-service scan
        ├── init.md       # Monorepo initialization
        └── status.md     # Aggregate status
```

## Lazy Loading

Monorepo modules are loaded **only when needed**:

- **Single Project**: Uses only lightweight base files
- **Monorepo**: Loads additional modules from `core/monorepo/`

This keeps context small for single projects while fully supporting monorepos.

## Core Rules

1. **Tasks Integration**: Use Claude Code Tasks for orchestration
2. **TDD Mandatory**: Write tests -> Fail -> Implement -> Pass
3. **Git Discipline**: Never commit to `main`. Use `crew/feature/...` or `crew/fix/...`
4. **Bounded Autonomy**: Max 3 retries per error
5. **Security First**: Never hardcode secrets
6. **Observability**: Enforce structured logging
7. **Monorepo Awareness**: Auto-detect and manage service contexts
8. **MCP Integration**: Context7 for docs lookup (max 3 calls/task)

## Claude Code Tasks Integration

Crew uses a dual-layer state management system:

### Architecture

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

### Features

- **Multi-task orchestration**: Register multiple features as Tasks
- **Dependency management**: `blockedBy` to order tasks
- **Session sharing**: Multiple Claude sessions can share the same Task List
- **Auto-resume**: Tasks persist across sessions

### Multi-Session Collaboration

```bash
# Share task list across multiple Claude sessions
CLAUDE_CODE_TASK_LIST_ID=my-project claude
```

## State Management

### Single Project
```
project/
└── .claude/
    └── crew_state.md
```

### Monorepo
```
monorepo/
├── .claude/
│   ├── crew_state.md      # Overview
│   └── services.json      # Service registry
├── service-a/
│   └── .claude/
│       └── crew_state.md  # Service-a state
└── service-b/
    └── .claude/
        └── crew_state.md  # Service-b state
```

## Language Policy

- **Internal processing**: English
- **User communication**: Korean

All agents think in English but respond to users in Korean.

## MCP Integration

Crew supports Model Context Protocol (MCP) servers for extended capabilities.

### Auto-Detection (During `/crew init`)

Crew automatically detects your project environment and recommends appropriate MCP servers:

| Detected | Recommendation |
|----------|---------------|
| `.git/` + github.com remote | GitHub MCP |
| PostgreSQL in DATABASE_URL | PostgreSQL MCP |
| Prisma/TypeORM/Drizzle | PostgreSQL MCP |
| React/Next.js/Vue/etc. | Context7 MCP |

```bash
/crew init              # Full init with MCP detection
/crew init --mcp        # Only MCP detection
```

### Context7 (Documentation)

Automatically fetch latest library documentation when:
- User mentions "docs", "latest", "official"
- Version keywords detected (v19, v15, etc.)
- Library-related errors occur

```bash
/crew docs "React Server Components"
/crew feature "Next.js 15 App Router로 페이지 만들어줘"  # Auto Context7
```

### Optional MCP Servers

See `core/mcp/mcp-guide.md` for additional integrations:

| MCP Server | Purpose |
|------------|---------|
| GitHub | Issues, PRs, repository operations |
| PostgreSQL | Direct database queries |
| FileSystem | Extended file access |
| Brave Search | Web search for research |

### Setup Context7

```bash
# Claude Code CLI
claude mcp add --transport http context7 https://mcp.context7.com/mcp

# Or via settings.json
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp@latest"]
    }
  }
}
```

## License

MIT
