# MCP Detector

Detect project environment and recommend appropriate MCP servers.

## Detection Protocol

### Step 1: Scan Project Markers

| Check | Files/Indicators | MCP Recommendation |
|-------|------------------|-------------------|
| Git/GitHub | `.git/`, `origin` remote contains "github.com" | GitHub MCP |
| PostgreSQL | `DATABASE_URL` contains "postgres", `docker-compose.yml` with postgres | PostgreSQL MCP |
| MySQL | `DATABASE_URL` contains "mysql" | (future) MySQL MCP |
| MongoDB | `DATABASE_URL` contains "mongodb" | (future) MongoDB MCP |
| Any project | Always | Context7 MCP |

### Step 2: Check Existing MCP Configuration

Verify if MCP servers are already configured:

```
Locations to check:
1. ~/.claude/settings.json → mcpServers
2. Project .claude/settings.json → mcpServers
3. Environment variables (GITHUB_TOKEN, DATABASE_URL, etc.)
```

### Step 3: Generate Recommendations

**Output Structure:**
```
Detected: {what was found}
Status: {configured | not configured}
Recommendation: {setup command or confirmation}
```

## Detection Logic

### Git/GitHub Detection

```
1. Check if .git/ exists
2. Run: git remote get-url origin
3. If contains "github.com" → Recommend GitHub MCP
4. Check for GITHUB_TOKEN or GITHUB_PERSONAL_ACCESS_TOKEN
```

### Database Detection

```
1. Check files:
   - prisma/schema.prisma → parse datasource provider
   - docker-compose.yml → search for postgres/mysql image
   - .env, .env.local → DATABASE_URL pattern

2. Parse DATABASE_URL:
   - postgresql:// → PostgreSQL MCP
   - mysql:// → MySQL (note: no official MCP yet)
   - mongodb:// → MongoDB (note: no official MCP yet)
```

### Framework Detection (for Context7)

```
1. Check package.json dependencies:
   - react, next, vue, svelte, angular → Frontend framework
   - express, fastify, nestjs, koa → Backend framework
   - prisma, typeorm, drizzle → ORM

2. Store detected stack for Context7 auto-suggestions
```

## MCP Status Check

### Test MCP Availability

```
For each recommended MCP:
1. Attempt minimal tool call
2. If success → "✅ 설정됨"
3. If fail → "❌ 설정 필요"
```

### Configuration Commands

**Context7:**
```bash
claude mcp add --transport http context7 https://mcp.context7.com/mcp
```

**GitHub:**
```bash
claude mcp add github -e GITHUB_PERSONAL_ACCESS_TOKEN=<token> -- npx -y @modelcontextprotocol/server-github
```

**PostgreSQL:**
```bash
claude mcp add postgres -e DATABASE_URL=<url> -- npx -y @modelcontextprotocol/server-postgres
```

## Output Format (Korean)

### Recommendation Output

```
🔍 **MCP 서버 추천**

프로젝트 분석 결과, 다음 MCP 서버가 유용할 것 같습니다:

| MCP | 상태 | 용도 |
|-----|------|------|
| Context7 | {status} | 라이브러리 문서 조회 |
| GitHub | {status} | Issue/PR 관리 |
| PostgreSQL | {status} | DB 스키마 조회 |

**설정 방법:**
{setup commands for unconfigured MCPs}

설정하시겠습니까? (Y/n)
```

### Status Icons

| Status | Icon | Meaning |
|--------|------|---------|
| Configured & Working | ✅ | Ready to use |
| Not Configured | ❌ | Setup needed |
| Configured but Error | ⚠️ | Check configuration |
| Not Applicable | ➖ | Not needed for this project |

## Integration with crew_config.md

After user confirms MCP setup, record in `.claude/crew_config.md`:

```markdown
## MCP Servers
- **Context7**: ✅ Enabled
- **GitHub**: ✅ Enabled (repo: owner/repo)
- **PostgreSQL**: ❌ Not configured

## Detected Stack
- **Framework**: Next.js 15
- **ORM**: Prisma
- **Database**: PostgreSQL
```

This allows other agents to know which MCP tools are available.
