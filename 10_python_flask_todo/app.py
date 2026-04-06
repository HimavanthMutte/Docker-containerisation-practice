from flask import Flask, jsonify, request
app = Flask(__name__)
todos = []
@app.route('/todos', methods=['GET', 'POST'])
def handle_todos():
    if request.method == 'POST':
        todos.append(request.json.get('task', ''))
        return jsonify({'status': 'added'})
    return jsonify(todos)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)