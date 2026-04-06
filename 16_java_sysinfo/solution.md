# Solution

```dockerfile
FROM eclipse-temurin:17-jdk-alpine
WORKDIR /app
COPY SysInfo.java .
RUN javac SysInfo.java
CMD ["java", "SysInfo"]
```

**Build:** `docker build -t java-sys .`
**Run:** `docker run --rm java-sys`