import os

base_dir = r"c:\Users\himum\OneDrive\Desktop\Docker_Practice"

projects = {
    "01_node_hello_cli": {
        "readme": "# Node Hello CLI\n\nA simple Node.js CLI script that prints 'Hello, Docker World!'.",
        "solution": "# Solution\n\n```dockerfile\nFROM node:18-alpine\nWORKDIR /app\nCOPY app.js .\nCMD [\"node\", \"app.js\"]\n```\n\n**Build:** `docker build -t node-hello .`\n**Run:** `docker run --rm node-hello`"
    },
    "02_node_time_api": {
        "readme": "# Node Time API\n\nA basic HTTP server that returns the current UTC time.",
        "solution": "# Solution\n\n```dockerfile\nFROM node:18-alpine\nWORKDIR /app\nCOPY server.js .\nEXPOSE 3000\nCMD [\"node\", \"server.js\"]\n```\n\n**Build:** `docker build -t node-time .`\n**Run:** `docker run -p 3000:3000 node-time`"
    },
    "03_node_express_echo": {
        "readme": "# Express Echo API\n\nAn Express.js API that echoes JSON payloads sent via POST.",
        "solution": "# Solution\n\n```dockerfile\nFROM node:18-alpine\nWORKDIR /app\nCOPY package.json .\nRUN npm install\nCOPY server.js .\nEXPOSE 3000\nCMD [\"npm\", \"start\"]\n```\n\n**Build:** `docker build -t node-echo .`\n**Run:** `docker run -p 3000:3000 node-echo`"
    },
    "04_node_quote_api": {
        "readme": "# Quote API\n\nAn Express API that returns a simple quote.",
        "solution": "# Solution\n\n```dockerfile\nFROM node:18-alpine\nWORKDIR /app\nCOPY package.json .\nRUN npm install\nCOPY server.js .\nEXPOSE 3000\nCMD [\"npm\", \"start\"]\n```\n\n**Build:** `docker build -t node-quote .`\n**Run:** `docker run -p 3000:3000 node-quote`"
    },
    "05_node_ascii_art": {
        "readme": "# ASCII Art API\n\nAn Express API that converts text to ASCII art using the `figlet` library.",
        "solution": "# Solution\n\n```dockerfile\nFROM node:18-alpine\nWORKDIR /app\nCOPY package.json .\nRUN npm install\nCOPY server.js .\nEXPOSE 3000\nCMD [\"npm\", \"start\"]\n```\n\n**Build:** `docker build -t node-ascii .`\n**Run:** `docker run -p 3000:3000 node-ascii`"
    },
    "06_node_chat": {
        "readme": "# Real-time Chat Node\n\nA Node.js + Socket.IO real-time chat server.",
        "solution": "# Solution\n\n```dockerfile\nFROM node:18-alpine\nWORKDIR /app\nCOPY package.json .\nRUN npm install\nCOPY . .\nEXPOSE 3000\nCMD [\"npm\", \"start\"]\n```\n\n**Build:** `docker build -t node-chat .`\n**Run:** `docker run -p 3000:3000 node-chat`"
    },
    "07_node_static_server": {
        "readme": "# Static File Server\n\nServes a static HTML page with some CSS.",
        "solution": "# Solution\n\n```dockerfile\nFROM node:18-alpine\nWORKDIR /app\nCOPY package.json .\nRUN npm install\nCOPY . .\nEXPOSE 3000\nCMD [\"npm\", \"start\"]\n```\n\n**Build:** `docker build -t node-static .`\n**Run:** `docker run -p 3000:3000 node-static`"
    },
    "08_python_number_guess": {
        "readme": "# Number Generator Python\n\nGenerates random numbers and prints them.",
        "solution": "# Solution\n\n```dockerfile\nFROM python:3.11-alpine\nWORKDIR /app\nCOPY app.py .\nCMD [\"python\", \"app.py\"]\n```\n\n**Build:** `docker build -t py-numbers .`\n**Run:** `docker run --rm py-numbers`"
    },
    "09_python_env_printer": {
        "readme": "# Env Printer Python\n\nPrints an environment variable `GREETING_NAME`.",
        "solution": "# Solution\n\n```dockerfile\nFROM python:3.11-alpine\nWORKDIR /app\nCOPY app.py .\nENV GREETING_NAME=\"Default User\"\nCMD [\"python\", \"app.py\"]\n```\n\n**Build:** `docker build -t py-env .`\n**Run with custom env:** `docker run -e GREETING_NAME=\"Alice\" py-env`"
    },
    "10_python_flask_todo": {
        "readme": "# Flask Todo API\n\nA simple Flask REST API for Todos.",
        "solution": "# Solution\n\n```dockerfile\nFROM python:3.11-alpine\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install -r requirements.txt\nCOPY app.py .\nEXPOSE 5000\nCMD [\"python\", \"app.py\"]\n```\n\n**Build:** `docker build -t py-flask .`\n**Run:** `docker run -p 5000:5000 py-flask`"
    },
    "11_python_weather_cli": {
        "readme": "# Weather CLI Python\n\nFetches current weather from an external API.",
        "solution": "# Solution\n\n```dockerfile\nFROM python:3.11-alpine\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install -r requirements.txt\nCOPY app.py .\nCMD [\"python\", \"app.py\"]\n```\n\n**Build:** `docker build -t py-weather .`\n**Run:** `docker run --rm py-weather`"
    },
    "12_python_md_to_html": {
        "readme": "# Markdown to HTML Python\n\nA FastAPI app converting Markdown to HTML.",
        "solution": "# Solution\n\n```dockerfile\nFROM python:3.11-slim\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install -r requirements.txt\nCOPY app.py .\nEXPOSE 8000\nCMD [\"python\", \"app.py\"]\n```\n\n**Build:** `docker build -t py-html .`\n**Run:** `docker run -p 8000:8000 py-html`"
    },
    "13_python_ml_server": {
        "readme": "# Dummy ML API Python\n\nA FastAPI server that simulates ML predictions.",
        "solution": "# Solution\n\n```dockerfile\nFROM python:3.11-slim\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install -r requirements.txt\nCOPY app.py .\nEXPOSE 8000\nCMD [\"python\", \"app.py\"]\n```\n\n**Build:** `docker build -t py-ml .`\n**Run:** `docker run -p 8000:8000 py-ml`"
    },
    "14_python_pdf_watermark": {
        "readme": "# PDF Watermark Flask\n\nA Flask API to watermark PDFs (simulated status).",
        "solution": "# Solution\n\n```dockerfile\nFROM python:3.11-alpine\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install -r requirements.txt\nCOPY app.py .\nEXPOSE 5000\nCMD [\"python\", \"app.py\"]\n```\n\n**Build:** `docker build -t py-pdf .`\n**Run:** `docker run -p 5000:5000 py-pdf`"
    },
    "15_java_calculator": {
        "readme": "# Java Calculator CLI\n\nA simple Java console app.",
        "solution": "# Solution\n\n```dockerfile\nFROM eclipse-temurin:17-jdk-alpine\nWORKDIR /app\nCOPY Calculator.java .\nRUN javac Calculator.java\nCMD [\"java\", \"Calculator\"]\n```\n\n**Build:** `docker build -t java-calc .`\n**Run:** `docker run --rm java-calc`"
    },
    "16_java_sysinfo": {
        "readme": "# Java SysInfo CLI\n\nA Java console app printing OS information.",
        "solution": "# Solution\n\n```dockerfile\nFROM eclipse-temurin:17-jdk-alpine\nWORKDIR /app\nCOPY SysInfo.java .\nRUN javac SysInfo.java\nCMD [\"java\", \"SysInfo\"]\n```\n\n**Build:** `docker build -t java-sys .`\n**Run:** `docker run --rm java-sys`"
    },
    "17_java_spring_status": {
        "readme": "# Spring Status App\n\nA simple dummy Spring Boot App structure.",
        "solution": "# Solution\n\nSince this is an uncompleted Spring template, you can compile the plain java file directly for containerization practice:\n\n```dockerfile\nFROM eclipse-temurin:17-jdk-alpine\nWORKDIR /app\nCOPY src ./src\nRUN javac src/main/java/com/example/StatusApplication.java\nCMD [\"java\", \"-cp\", \"src/main/java\", \"com.example.StatusApplication\"]\n```\n\n**Build:** `docker build -t java-status .`\n**Run:** `docker run --rm java-status`"
    },
    "18_java_url_shortener": {
        "readme": "# Spring URL Shortener\n\nA dummy Spring Boot URL Shortener structure.",
        "solution": "# Solution\n\nMulti-stage Docker build concept (Assume valid Maven project):\n\n```dockerfile\nFROM maven:3.9-eclipse-temurin-17 AS builder\nWORKDIR /app\nCOPY pom.xml .\nCOPY src ./src\nRUN mvn clean package -DskipTests\n\nFROM eclipse-temurin:17-jre-alpine\nWORKDIR /app\n# This assumes the build output a jar!\nCOPY --from=builder /app/target/*.jar app.jar\nEXPOSE 8080\nCMD [\"java\", \"-jar\", \"app.jar\"]\n```\n\n**Build:** `docker build -t java-url .`\n**Run:** `docker run -p 8080:8080 java-url`"
    },
    "19_java_task_scheduler": {
        "readme": "# Spring Task Scheduler\n\nA dummy Spring Boot task scheduler structure.",
        "solution": "# Solution\n\nMulti-stage Docker build concept:\n\n```dockerfile\nFROM maven:3.9-eclipse-temurin-17 AS builder\nWORKDIR /app\nCOPY pom.xml .\nCOPY src ./src\nRUN mvn clean package -DskipTests\n\nFROM eclipse-temurin:17-jre-alpine\nWORKDIR /app\nCOPY --from=builder /app/target/*.jar app.jar\nCMD [\"java\", \"-jar\", \"app.jar\"]\n```\n\n**Build:** `docker build -t java-scheduler .`\n**Run:** `docker run --rm java-scheduler`"
    },
    "20_java_image_resizer": {
        "readme": "# Spring Image Resizer\n\nA dummy Spring Boot Image Resizer structure.",
        "solution": "# Solution\n\nMulti-stage Docker build concept:\n\n```dockerfile\nFROM maven:3.9-eclipse-temurin-17 AS builder\nWORKDIR /app\nCOPY pom.xml .\nCOPY src ./src\nRUN mvn clean package -DskipTests\n\nFROM eclipse-temurin:17-jre-alpine\nWORKDIR /app\n# This assumes the build output a jar!\nCOPY --from=builder /app/target/*.jar app.jar\nEXPOSE 8080\nCMD [\"java\", \"-jar\", \"app.jar\"]\n```\n\n**Build:** `docker build -t java-resizer .`\n**Run:** `docker run -p 8080:8080 java-resizer`"
    }
}

count = 0
for folder, content in projects.items():
    folder_path = os.path.join(base_dir, folder)
    if os.path.exists(folder_path):
        with open(os.path.join(folder_path, "readme.md"), "w", encoding="utf-8") as f:
            f.write(content["readme"])
        with open(os.path.join(folder_path, "solution.md"), "w", encoding="utf-8") as f:
            f.write(content["solution"])
        count += 2

print(f"Successfully written {count} documentation files.")
