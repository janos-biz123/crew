# Crew Documentation

## Overview

Crew is an intelligent engineering team for Claude Code, providing 12 specialized AI agents for software development tasks.

**Supports both single projects and monorepo environments.**

## Agents

### Feature Builder (`/crew feature`)
Implements new features using TDD (Red-Green-Refactor cycle).

### Bug Fixer (`/crew fix`)
Reproduces and fixes bugs using proof-based debugging.

### UI Specialist (`/crew ui`)
Creates and modifies UI components while respecting existing design systems.

### API Specialist (`/crew api`)
Develops backend APIs with proper logging and layered architecture.

### DB Specialist (`/crew db`)
Manages database migrations and schema changes safely.

### Security Auditor (`/crew sec`)
Scans for secrets, vulnerabilities, and insecure coding patterns.

### Builder (`/crew build`)
Builds artifacts (Docker images, dist bundles).

### Release Manager (`/crew release`)
Manages versioning, changelogs, and git tags.

### Verifier (`/crew verify`)
Runs full verification pipeline (Security -> Lint -> Test -> Build).
- `--all`: Verify all services in monorepo.

### Initializer (`/crew init`)
Sets up project configuration through interactive interview.

### Scanner (`/crew scan`)
Analyzes project structure and technology stack.

### Status (`/crew status`)
Shows current project status, git branch, and task progress.

## Configuration Files

After running `/crew init`, the following files are created:

### `.claude/crew_config.md`
Environment-specific configuration:
- Test Command
- Build Command
- Deploy Target
- Migration Policy

### `.claude/crew_style.md`
Project conventions:
- Code Style (Backend/Frontend)
- Naming Conventions
- Folder Structure

### `.claude/crew_state.md`
Current task state (automatically managed).

### `.claude/services.json` (Monorepo only)
Service registry with paths and configurations.

## Monorepo Support

Crew auto-detects monorepo environments and provides:

### Service-Specific Commands
```bash
/crew feature "<service>: <instruction>"
/crew fix "<service>: <bug>"
/crew status <service>
```

### Cross-Service Commands
```bash
/crew feature "<instruction> (<service-a> + <service-b>)"
```

### Supported Structures
- Polyrepo style (each service has own .git)
- True monorepo (single .git at root)
- Workspace-based (pnpm, yarn, npm workspaces)

## Git Workflow

All agents follow strict git discipline:

1. **Never commit to `main`**
2. **Branch naming**: `crew/feature/<name>`, `crew/fix/<issue>`
3. **Commit messages**: Follow conventional commits (`feat:`, `fix:`, etc.)

## TDD Workflow

The Feature Builder and other agents enforce TDD:

1. **Red**: Write failing test first
2. **Green**: Write minimal code to pass
3. **Refactor**: Clean up while keeping tests green

## Language Policy

- **Internal Processing**: English
- **User Communication**: Korean
