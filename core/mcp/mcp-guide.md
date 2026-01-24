# MCP Server Integration Guide

Model Context Protocol (MCP) servers extend Claude's capabilities with external tools.

## Available MCP Servers

### 1. Context7 (Documentation)

**Purpose:** Fetch latest library documentation.

**Setup (Claude Code CLI):**
```bash
claude mcp add --transport http context7 https://mcp.context7.com/mcp
```

**Setup (settings.json):**
```json
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp@latest"]
    }
  }
}
```

**Tools:**
- `mcp__context7__resolve-library-id` - Find library ID
- `mcp__context7__query-docs` - Query documentation

**Integration:** See `core/mcp/context7.md`

---

### 2. GitHub (Repository Operations)

**Purpose:** GitHub API operations (issues, PRs, repos).

**Setup:**
```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "<token>"
      }
    }
  }
}
```

**Common Tools:**
- `mcp__github__create_issue` - Create GitHub issue
- `mcp__github__create_pull_request` - Create PR
- `mcp__github__search_repositories` - Search repos
- `mcp__github__get_file_contents` - Read file from repo

**Crew Integration Points:**
| Agent | Use Case |
|-------|----------|
| `release` | Auto-create release PR |
| `fix` | Link bug to GitHub issue |
| `feature` | Reference issue in commits |

---

### 3. PostgreSQL (Database)

**Purpose:** Direct database queries and schema inspection.

**Setup:**
```json
{
  "mcpServers": {
    "postgres": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-postgres"],
      "env": {
        "DATABASE_URL": "postgresql://user:pass@host:5432/db"
      }
    }
  }
}
```

**Common Tools:**
- `mcp__postgres__query` - Execute SQL query
- `mcp__postgres__list_tables` - List all tables
- `mcp__postgres__describe_table` - Get table schema

**Crew Integration Points:**
| Agent | Use Case |
|-------|----------|
| `db` | Inspect current schema before migration |
| `fix` | Query data to reproduce bugs |
| `scan` | Analyze database structure |

**Security Warning:**
- Never expose production credentials
- Use read-only connections when possible
- Wrap destructive queries with confirmation

---

### 4. FileSystem (Extended File Access)

**Purpose:** File operations beyond working directory.

**Setup:**
```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "/allowed/path1",
        "/allowed/path2"
      ]
    }
  }
}
```

**Common Tools:**
- `mcp__filesystem__read_file` - Read file
- `mcp__filesystem__write_file` - Write file
- `mcp__filesystem__list_directory` - List directory
- `mcp__filesystem__search_files` - Search by pattern

**Crew Integration Points:**
| Agent | Use Case |
|-------|----------|
| `init` | Read config templates from shared location |
| `scan` | Analyze files outside project root |

---

### 5. Brave Search (Web Search)

**Purpose:** Web search for research tasks.

**Setup:**
```json
{
  "mcpServers": {
    "brave-search": {
      "command": "npx",
      "args": ["-y", "@anthropic/mcp-server-brave-search"],
      "env": {
        "BRAVE_API_KEY": "<api-key>"
      }
    }
  }
}
```

**Crew Integration Points:**
| Agent | Use Case |
|-------|----------|
| `fix` | Search for error solutions |
| `sec` | Search for vulnerability info |

---

## MCP Detection Protocol

Before using MCP tools, check availability:

```
1. Attempt tool call
2. If tool not found → Fallback to native tools
3. If tool found → Proceed with MCP operation
```

## Best Practices

1. **Graceful Degradation**
   - Always have fallback when MCP unavailable
   - Don't fail task if MCP server is down

2. **Rate Limiting**
   - Context7: Max 3 calls per task
   - GitHub: Respect API rate limits
   - PostgreSQL: Minimize query count

3. **Security**
   - Never log credentials
   - Use environment variables
   - Prefer read-only operations

4. **Caching**
   - Context7 has 15-min cache
   - Reuse results within session

## Combining MCP Servers

Example workflow using multiple MCPs:

```
Task: "Fix database connection error in production"

1. [PostgreSQL MCP] Check current connection status
2. [Context7 MCP] Query Prisma connection pooling docs
3. [GitHub MCP] Search for similar issues in repo
4. [Fix Agent] Apply solution with proper docs reference
```
