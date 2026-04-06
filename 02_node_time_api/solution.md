# Solution

```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY server.js .
EXPOSE 3000
CMD ["node", "server.js"]
```

**Build:** `docker build -t node-time .`
**Run:** `docker run -p 3000:3000 node-time`