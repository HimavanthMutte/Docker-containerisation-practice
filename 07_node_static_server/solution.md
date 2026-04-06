# Solution

```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package.json .
RUN npm install
COPY . .
EXPOSE 3000
CMD ["npm", "start"]
```

**Build:** `docker build -t node-static .`
**Run:** `docker run -p 3000:3000 node-static`