# Solution

```dockerfile
FROM eclipse-temurin:17-jdk-alpine
WORKDIR /app
COPY Calculator.java .
RUN javac Calculator.java
CMD ["java", "Calculator"]
```

**Build:** `docker build -t java-calc .`
**Run:** `docker run --rm java-calc`