# Solution

```dockerfile
FROM python:3.11-alpine
WORKDIR /app
COPY app.py .
ENV GREETING_NAME="Default User"
CMD ["python", "app.py"]
```

**Build:** `docker build -t py-env .`
**Run with custom env:** `docker run -e GREETING_NAME="Alice" py-env`