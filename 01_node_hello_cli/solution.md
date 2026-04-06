# Solution

```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY app.js .
CMD ["node", "app.js"]
```

**Build:** `docker build -t node-hello .`
**Run:** `docker run --rm node-hello`