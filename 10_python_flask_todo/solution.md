# Solution

```dockerfile
FROM python:3.11-alpine
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .
EXPOSE 5000
CMD ["python", "app.py"]
```

**Build:** `docker build -t py-flask .`
**Run:** `docker run -p 5000:5000 py-flask`