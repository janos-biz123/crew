# Docker Detection Protocol

This protocol defines the strict rules for identifying the project technology stack.
The `docker_agent` MUST follow this guide to determine which Knowledge Modules to load.

## 🔍 Detection Rules

### 1. Primary Language (Select One)

| Language | Evidence Files | Grep Keywords (Content) | Module File |
| :--- | :--- | :--- | :--- |
| **Node.js** | `package.json`, `yarn.lock`, `pnpm-lock.yaml` | `"engines": { "node": ... }` | `agents/docker/node.md` |
| **Python** | `requirements.txt`, `Pipfile`, `pyproject.toml`, `poetry.lock` | - | `agents/docker/python.md` |
| **Go** | `go.mod` | - | `agents/docker/go.md` |
| **Java** | `pom.xml`, `build.gradle` | - | `agents/docker/java.md` |
| **General** | * (Fallback) | - | `agents/docker/core.md` |

### 2. Frameworks & Libraries (Select All That Apply)

| Tech | Trigger Condition | Critical Action | Module File |
| :--- | :--- | :--- | :--- |
| **Prisma** | File: `prisma/schema.prisma` OR Dep: `@prisma/client`, `prisma` | Handle binary targets & migrations | `agents/docker/prisma.md` |
| **Next.js** | Dep: `next` | Use standalone output & static handling | `agents/docker/node.md` (Subsection) |
| **NestJS** | Dep: `@nestjs/core` | Standard Node build | `agents/docker/node.md` |
| **Django** | Dep: `django` | Static files collection, WSGI/ASGI | `agents/docker/python.md` |
| **FastAPI** | Dep: `fastapi` | Uvicorn worker settings | `agents/docker/python.md` |

### 3. Infrastructure (Scan for Connections)

| Service | Connection String Patterns | Recommended Service Name |
| :--- | :--- | :--- |
| **PostgreSQL** | `postgres://`, `postgresql://`, `port: 5432` | `db` or `postgres` |
| **MySQL** | `mysql://`, `port: 3306` | `db` or `mysql` |
| **Redis** | `redis://`, `port: 6379` | `redis` or `cache` |
| **MongoDB** | `mongodb://`, `port: 27017` | `mongo` |

## 🧪 Execution Steps

1.  **List Files**: `ls -R` (limit depth 2) to find evidence files.
2.  **Read Content**: Read dependency files (`package.json`, `requirements.txt`) to check libraries.
3.  **Match Modules**: Create a list of modules to load based on the tables above.
4.  **Load Core**: ALWAYS load `agents/docker/core.md`.
