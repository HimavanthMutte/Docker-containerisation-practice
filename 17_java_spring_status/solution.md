# Solution

Since this is an uncompleted Spring template, you can compile the plain java file directly for containerization practice:

```dockerfile
FROM eclipse-temurin:17-jdk-alpine
WORKDIR /app
COPY src ./src
RUN javac src/main/java/com/example/StatusApplication.java
CMD ["java", "-cp", "src/main/java", "com.example.StatusApplication"]
```

**Build:** `docker build -t java-status .`
**Run:** `docker run --rm java-status`