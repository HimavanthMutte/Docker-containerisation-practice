# Solution

```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package.json .
RUN npm install
COPY server.js .
EXPOSE 3000
CMD ["npm", "start"]
```

**Build:** `docker build -t node-quote .`
**Run:** `docker run -p 3000:3000 node-quote`