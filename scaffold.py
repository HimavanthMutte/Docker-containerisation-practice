import os
import time

base_dir = r"c:\Users\himum\OneDrive\Desktop\Docker_Practice"

files = {
    # Node.js
    "01_node_hello_cli/app.js": "console.log('Hello, Docker World!');",
    "02_node_time_api/server.js": "const http = require('http');\nconst server = http.createServer((req, res) => {\n    res.writeHead(200, { 'Content-Type': 'application/json' });\n    res.end(JSON.stringify({ time: new Date().toISOString() }));\n});\nserver.listen(process.env.PORT || 3000, () => console.log('Listening'));",
    "03_node_express_echo/package.json": '{\n  "name": "echo",\n  "main": "server.js",\n  "scripts": {"start": "node server.js"},\n  "dependencies": {"express": "^4.18.2"}\n}',
    "03_node_express_echo/server.js": "const express = require('express'); const app = express(); app.use(express.json()); app.post('/echo', (req, res) => res.json(req.body)); app.listen(3000, () => console.log('Listening'));",
    "04_node_quote_api/package.json": '{\n  "name": "quotes",\n  "main": "server.js",\n  "scripts": {"start": "node server.js"},\n  "dependencies": {"express": "^4.18.2"}\n}',
    "04_node_quote_api/server.js": "const express = require('express'); const app = express(); const quotes = ['Life is short, use Docker.']; app.get('/quote', (req, res) => res.json({quote: quotes[0]})); app.listen(3000, () => console.log('Listening'));",
    "05_node_ascii_art/package.json": '{\n  "name": "ascii",\n  "main": "server.js",\n  "scripts": {"start": "node server.js"},\n  "dependencies": {"express": "^4.18.2", "figlet": "^1.6.0"}\n}',
    "05_node_ascii_art/server.js": "const express = require('express'); const figlet = require('figlet'); const app = express(); app.get('/ascii', (req, res) => { figlet(req.query.text || 'Docker', (err, data) => res.send(`<pre>${data}</pre>`)); }); app.listen(3000, () => console.log('Listening'));",
    "06_node_chat/package.json": '{\n  "name": "chat",\n  "main": "server.js",\n  "scripts": {"start": "node server.js"},\n  "dependencies": {"express": "^4.18.2", "socket.io": "^4.7.2"}\n}',
    "06_node_chat/server.js": "const express = require('express'); const http = require('http'); const { Server } = require('socket.io'); const app = express(); const server = http.createServer(app); const io = new Server(server); app.get('/', (req, res) => res.sendFile(__dirname + '/public/index.html')); io.on('connection', (socket) => socket.on('chat message', (msg) => io.emit('chat message', msg))); server.listen(3000, () => console.log('Listening'));",
    "06_node_chat/public/index.html": "<!DOCTYPE html><html><body><ul id='messages'></ul><form id='form'><input id='input' /><button>Send</button></form><script src='/socket.io/socket.io.js'></script><script>var socket = io(); document.getElementById('form').onsubmit = function(e){ e.preventDefault(); socket.emit('chat message', document.getElementById('input').value); }; socket.on('chat message', function(msg){ var li = document.createElement('li'); li.textContent = msg; document.getElementById('messages').appendChild(li); });</script></body></html>",
    "07_node_static_server/package.json": '{\n  "name": "static-server",\n  "main": "server.js",\n  "scripts": {"start": "node server.js"},\n  "dependencies": {"express": "^4.18.2"}\n}',
    "07_node_static_server/server.js": "const express = require('express'); const app = express(); app.use(express.static('public')); app.listen(3000, () => console.log('Listening'));",
    "07_node_static_server/public/index.html": "<html><head><link rel='stylesheet' href='style.css'></head><body><h1>Hello Docker</h1></body></html>",
    "07_node_static_server/public/style.css": "body { background: #f0f0f0; color: #333; font-family: sans-serif; text-align: center; margin-top: 50px; }",
    
    # Python
    "08_python_number_guess/app.py": "import random\nprint('Generating 5 random numbers:', [random.randint(1, 100) for _ in range(5)])",
    "09_python_env_printer/app.py": "import os\nprint('GREETING_NAME =', os.environ.get('GREETING_NAME', 'Not Set'))",
    "10_python_flask_todo/requirements.txt": "Flask==3.0.0",
    "10_python_flask_todo/app.py": "from flask import Flask, jsonify, request\napp = Flask(__name__)\ntodos = []\n@app.route('/todos', methods=['GET', 'POST'])\ndef handle_todos():\n    if request.method == 'POST':\n        todos.append(request.json.get('task', ''))\n        return jsonify({'status': 'added'})\n    return jsonify(todos)\nif __name__ == '__main__':\n    app.run(host='0.0.0.0', port=5000)",
    "11_python_weather_cli/requirements.txt": "requests==2.31.0",
    "11_python_weather_cli/app.py": "import requests\nres = requests.get('https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current_weather=true')\nif res.status_code == 200:\n    print(res.json()['current_weather'])",
    "12_python_md_to_html/requirements.txt": "fastapi==0.104.1\nuvicorn==0.24.0",
    "12_python_md_to_html/app.py": "from fastapi import FastAPI, Request\nimport uvicorn\napp = FastAPI()\n@app.post('/convert')\nasync def convert(request: Request):\n    text = (await request.body()).decode()\n    return {'html': f'<p>{text}</p>'} \nif __name__ == '__main__':\n    uvicorn.run(app, host='0.0.0.0', port=8000)",
    "13_python_ml_server/requirements.txt": "fastapi==0.104.1\nuvicorn==0.24.0",
    "13_python_ml_server/app.py": "from fastapi import FastAPI\nimport uvicorn\napp = FastAPI()\n@app.get('/predict')\ndef predict():\n    return {'prediction': 'dummy class A'}\nif __name__ == '__main__':\n    uvicorn.run(app, host='0.0.0.0', port=8000)",
    "14_python_pdf_watermark/requirements.txt": "Flask==3.0.0",
    "14_python_pdf_watermark/app.py": "from flask import Flask\napp = Flask(__name__)\n@app.route('/')\ndef status():\n    return 'PDF Watermarker Ready'\nif __name__ == '__main__':\n    app.run(host='0.0.0.0', port=5000)",

    # Java
    "15_java_calculator/Calculator.java": "public class Calculator {\n    public static void main(String[] args) {\n        System.out.println(\"Calculator running\");\n    }\n}",
    "16_java_sysinfo/SysInfo.java": "public class SysInfo {\n    public static void main(String[] args) {\n        System.out.println(\"OS: \" + System.getProperty(\"os.name\"));\n    }\n}",
    "17_java_spring_status/src/main/java/com/example/StatusApplication.java": "package com.example;\npublic class StatusApplication {\n    public static void main(String[] args) {\n        System.out.println(\"Spring Boot Status App\");\n    }\n}",
    "17_java_spring_status/pom.xml": "<?xml version=\"1.0\" encoding=\"UTF-8\"?><project><modelVersion>4.0.0</modelVersion><groupId>com.example</groupId><artifactId>status</artifactId><version>1.0</version></project>",
    "18_java_url_shortener/src/main/java/com/example/UrlApplication.java": "package com.example;\npublic class UrlApplication {\n    public static void main(String[] args) {\n        System.out.println(\"Spring Boot URL App\");\n    }\n}",
    "18_java_url_shortener/pom.xml": "<?xml version=\"1.0\" encoding=\"UTF-8\"?><project><modelVersion>4.0.0</modelVersion><groupId>com.example</groupId><artifactId>url</artifactId><version>1.0</version></project>",
    "19_java_task_scheduler/src/main/java/com/example/SchedulerApplication.java": "package com.example;\npublic class SchedulerApplication {\n    public static void main(String[] args) {\n        System.out.println(\"Spring Boot Scheduler App\");\n    }\n}",
    "19_java_task_scheduler/pom.xml": "<?xml version=\"1.0\" encoding=\"UTF-8\"?><project><modelVersion>4.0.0</modelVersion><groupId>com.example</groupId><artifactId>scheduler</artifactId><version>1.0</version></project>",
    "20_java_image_resizer/src/main/java/com/example/ResizerApplication.java": "package com.example;\npublic class ResizerApplication {\n    public static void main(String[] args) {\n        System.out.println(\"Spring Boot Resizer App\");\n    }\n}",
    "20_java_image_resizer/pom.xml": "<?xml version=\"1.0\" encoding=\"UTF-8\"?><project><modelVersion>4.0.0</modelVersion><groupId>com.example</groupId><artifactId>resizer</artifactId><version>1.0</version></project>",
}

import time
for filepath, content in files.items():
    full_path = os.path.join(base_dir, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w', encoding='utf-8') as f:
        f.write(content)

print(f"Successfully created {len(files)} files in {base_dir}")
