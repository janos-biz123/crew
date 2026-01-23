# Context7 Documentation Helper

Fetch up-to-date library documentation using Context7 MCP server.

## Activation Triggers

Activate Context7 lookup when detecting:

| Trigger Type | Keywords/Patterns |
|--------------|-------------------|
| Explicit request | "docs", "documentation", "official", "latest API" |
| Version mention | "v19", "v15", "React 19", "Next.js 15" |
| API changes | "deprecated", "breaking change", "migration" |
| New library | "first time using", "how to setup" |
| Library errors | Error message contains library name |

## Usage Protocol

### Step 1: Resolve Library ID

```
Tool: mcp__context7__resolve-library-id
Parameters:
  - libraryName: "{library name}" (e.g., "react", "next.js", "prisma")
  - query: "{user's task or question}"
```

**Selection Criteria:**
- Prioritize exact name matches
- Higher Code Snippet count = better coverage
- Prefer High/Medium reputation sources

### Step 2: Query Documentation

```
Tool: mcp__context7__query-docs
Parameters:
  - libraryId: "{ID from Step 1}" (e.g., "/vercel/next.js")
  - query: "{specific question}"
```

**Query Examples:**
- Good: "How to set up JWT authentication in Express.js"
- Good: "React useEffect cleanup function examples"
- Bad: "auth" or "hooks" (too vague)

## Rate Limiting

**Max 3 calls per task:**
- 1x resolve-library-id
- 2x query-docs (if needed)

If budget exhausted → Use best available information.

## Integration Points

### Feature Agent (Phase 1: Plan)

```
Before planning:
1. Detect libraries from package.json or user request
2. If docs might help → Context7 lookup
3. Apply latest patterns to implementation plan
```

### Fix Agent (Phase 1: Investigate)

```
When library-related error:
1. Identify library from error/stack trace
2. Query migration guides or known issues
3. Check version compatibility
```

### DB Agent (Step 1: Detect Tool)

```
After detecting ORM:
1. Query latest schema syntax
2. Get migration best practices
3. Apply to generated migrations
```

### Init Agent (Phase 2: Interview)

```
After framework detection:
1. Query recommended project structure
2. Get configuration best practices
3. Apply to generated configs
```

## Output Format (Korean)

```
📚 **문서 참조 완료**

- **라이브러리**: {name} {version}
- **참조 내용**: {summary}
- **적용 사항**: {how it affects implementation}
```

## Common Library IDs

| Library | Typical ID |
|---------|------------|
| React | /facebook/react |
| Next.js | /vercel/next.js |
| Vue | /vuejs/vue |
| Express | /expressjs/express |
| Prisma | /prisma/prisma |
| TypeORM | /typeorm/typeorm |
| Tailwind | /tailwindlabs/tailwindcss |
| NestJS | /nestjs/nest |

**Note:** Always use `resolve-library-id` first for exact current ID.
