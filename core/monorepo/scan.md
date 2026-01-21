# Monorepo Scan

Extended scan logic for monorepo environments. Load when monorepo is detected.

## Monorepo Detection

A directory is considered a **monorepo** when:
- Multiple subdirectories contain project markers
- Each subdirectory may have its own `.git/` folder
- Root directory contains shared documentation

## Scan Process

```bash
for each subdirectory:
  - Check for project markers (package.json, pom.xml, etc.)
  - Detect framework/language
  - Check for independent .git/
  - Classify service type (Backend, Frontend, Gateway, Shared)
```

## Service Classification

| Indicator | Classification |
|-----------|----------------|
| `express`, `nestjs`, `fastapi` | Backend |
| `react`, `vue`, `angular`, `next`, `nuxt` | Frontend |
| `spring-cloud-gateway`, `kong` | Gateway |
| `prisma`, `typeorm` (no main) | Shared Library |
| `docker-compose.yml` only | Infrastructure |

## Output Format (Korean)

```markdown
# 모노레포 분석 결과

## 개요
- **프로젝트 타입**: 모노레포 (Polyrepo 스타일)
- **서비스 수**: {count}개
- **독립 Git**: 각 서비스별 독립 저장소

## 서비스 맵

### 🔧 백엔드 서비스
| 서비스 | 프레임워크 | 포트 | 독립 Git |
|--------|------------|------|----------|
| {name} | {framework} | {port} | ✓/✗ |

### 🖥️ 프론트엔드
| 서비스 | 프레임워크 | 빌드 도구 | 독립 Git |
|--------|------------|-----------|----------|
| {name} | {framework} | {build_tool} | ✓/✗ |

### 📦 공유 모듈
| 모듈 | 용도 | 레지스트리 |
|------|------|-----------|
| {name} | {purpose} | {registry} |

## 권장 사항
- 서비스 지정: `/crew feature "<service>: <기능명>"`
- 크로스 서비스: `/crew feature "<기능명> (<service-a> + <service-b>)"`
- 전체 상태: `/crew status`
```

## Detection Script (Pseudo)

```
function detectServices(rootPath):
    services = []

    for dir in listDirectories(rootPath):
        if isExcluded(dir):
            continue

        markers = findProjectMarkers(dir)
        if markers.length > 0:
            service = {
                name: dir.name,
                path: dir.path,
                type: classifyType(markers),
                framework: detectFramework(markers),
                hasGit: exists(dir/.git),
                port: detectPort(markers)
            }
            services.push(service)

    return services

function classifyType(markers):
    deps = readDependencies(markers)

    if hasAny(deps, ["express", "nestjs", "fastapi", "spring-boot"]):
        return "Backend"
    if hasAny(deps, ["react", "vue", "angular", "next", "nuxt"]):
        return "Frontend"
    if hasAny(deps, ["spring-cloud-gateway"]):
        return "Gateway"
    if hasAny(deps, ["prisma", "typeorm"]) and !hasMainEntry(markers):
        return "Shared Library"

    return "Unknown"
```

## Excluded Directories

Do not scan:
- `node_modules/`, `.git/`, `dist/`, `build/`, `out/`
- `.cache/`, `.next/`, `.nuxt/`, `coverage/`
- `__pycache__/`, `target/`, `vendor/`
