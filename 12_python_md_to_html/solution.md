# Solution

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .
EXPOSE 8000
CMD ["python", "app.py"]
```

**Build:** `docker build -t py-html .`
**Run:** `docker run -p 8000:8000 py-html`