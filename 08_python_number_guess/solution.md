# Solution

```dockerfile
FROM python:3.11-alpine
WORKDIR /app
COPY app.py .
CMD ["python", "app.py"]
```

**Build:** `docker build -t py-numbers .`
**Run:** `docker run --rm py-numbers`