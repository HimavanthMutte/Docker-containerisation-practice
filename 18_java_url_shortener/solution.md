# Solution

Multi-stage Docker build concept (Assume valid Maven project):

```dockerfile
FROM maven:3.9-eclipse-temurin-17 AS builder
WORKDIR /app
COPY pom.xml .
COPY src ./src
RUN mvn clean package -DskipTests

FROM eclipse-temurin:17-jre-alpine
WORKDIR /app
# This assumes the build output a jar!
COPY --from=builder /app/target/*.jar app.jar
EXPOSE 8080
CMD ["java", "-jar", "app.jar"]
```

**Build:** `docker build -t java-url .`
**Run:** `docker run -p 8080:8080 java-url`