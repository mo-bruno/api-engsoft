from flask import Flask, jsonify, request

app = Flask(__name__)

# Simula um banco de dados em memória
messages = []
message_id_counter = 1


# Endpoint básico Hello World
@app.route('/')
def hello_world():
    return jsonify({"message": "Hello World from Flask!"})


# GET - Listar todas as mensagens
@app.route('/api/messages', methods=['GET'])
def get_messages():
    return jsonify({"messages": messages, "total": len(messages)}), 200


# GET - Obter uma mensagem específica por ID
@app.route('/api/messages/<int:id>', methods=['GET'])
def get_message(id):
    message = next((msg for msg in messages if msg['id'] == id), None)
    if message:
        return jsonify(message), 200
    return jsonify({"error": "Message not found"}), 404


# POST - Criar uma nova mensagem
@app.route('/api/messages', methods=['POST'])
def create_message():
    global message_id_counter
    data = request.get_json()
    
    if not data or 'content' not in data:
        return jsonify({"error": "Content is required"}), 400
    
    new_message = {
        "id": message_id_counter,
        "content": data['content'],
        "author": data.get('author', 'Anonymous')
    }
    messages.append(new_message)
    message_id_counter += 1
    
    return jsonify(new_message), 201


# PUT - Atualizar uma mensagem existente
@app.route('/api/messages/<int:id>', methods=['PUT'])
def update_message(id):
    data = request.get_json()
    message = next((msg for msg in messages if msg['id'] == id), None)
    
    if not message:
        return jsonify({"error": "Message not found"}), 404
    
    if 'content' in data:
        message['content'] = data['content']
    if 'author' in data:
        message['author'] = data['author']
    
    return jsonify(message), 200


# DELETE - Deletar uma mensagem
@app.route('/api/messages/<int:id>', methods=['DELETE'])
def delete_message(id):
    global messages
    message = next((msg for msg in messages if msg['id'] == id), None)
    
    if not message:
        return jsonify({"error": "Message not found"}), 404
    
    messages = [msg for msg in messages if msg['id'] != id]
    return jsonify({"message": "Message deleted successfully"}), 200


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
