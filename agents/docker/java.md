# Docker Module: Java (Spring Boot/Gradle/Maven)

Use this module for **Java/Kotlin** applications (JVM).

## 🚀 Optimization Strategy

### 1. Layered JARs (Spring Boot 2.3+)
Instead of copying one fat JAR, copy layers (dependencies, spring-boot-loader, snapshot-dependencies, application) to optimize caching.

### 2. Base Image
Use **Eclipse Temurin** (OpenJRT) Alpine/Slim images for a good balance of size and compatibility.

### 3. Memory Settings
Always use `-XX:MaxRAMPercentage` instead of fixed `-Xmx` to make the JVM container-aware.

## 📄 Dockerfile Template (Gradle Example)

```dockerfile
# Stage 1: Builder
FROM eclipse-temurin:17-jdk-alpine AS builder
WORKDIR /app
COPY gradlew .
COPY gradle ./gradle
COPY build.gradle settings.gradle ./
RUN ./gradlew dependencies --no-daemon

COPY src ./src
RUN ./gradlew bootJar --no-daemon

# Extract layers
RUN java -Djarmode=layertools -jar build/libs/*.jar extract

# Stage 2: Runner
FROM eclipse-temurin:17-jre-alpine AS runner
WORKDIR /app

# Security: Non-root user
RUN addgroup -S spring && adduser -S spring -G spring
USER spring

COPY --from=builder /app/dependencies/ ./
COPY --from=builder /app/spring-boot-loader/ ./
COPY --from=builder /app/snapshot-dependencies/ ./
COPY --from=builder /app/application/ ./

ENTRYPOINT ["java", "org.springframework.boot.loader.JarLauncher"]
```
