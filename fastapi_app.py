from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

# Modelo de dados usando Pydantic
class Message(BaseModel):
    content: str
    author: Optional[str] = "Anonymous"


class MessageResponse(BaseModel):
    id: int
    content: str
    author: str


# Simula um banco de dados em memória
messages_db = []
message_id_counter = 1


# Endpoint básico Hello World
@app.get("/")
def hello_world():
    return {"message": "Hello World from FastAPI!"}


# GET - Listar todas as mensagens
@app.get("/api/messages", response_model=dict)
def get_messages():
    return {"messages": messages_db, "total": len(messages_db)}


# GET - Obter uma mensagem específica por ID
@app.get("/api/messages/{id}", response_model=MessageResponse)
def get_message(id: int):
    message = next((msg for msg in messages_db if msg['id'] == id), None)
    if message:
        return message
    raise HTTPException(status_code=404, detail="Message not found")


# POST - Criar uma nova mensagem
@app.post("/api/messages", response_model=MessageResponse, status_code=201)
def create_message(message: Message):
    global message_id_counter
    
    new_message = {
        "id": message_id_counter,
        "content": message.content,
        "author": message.author
    }
    messages_db.append(new_message)
    message_id_counter += 1
    
    return new_message


# PUT - Atualizar uma mensagem existente
@app.put("/api/messages/{id}", response_model=MessageResponse)
def update_message(id: int, message: Message):
    existing_message = next((msg for msg in messages_db if msg['id'] == id), None)
    
    if not existing_message:
        raise HTTPException(status_code=404, detail="Message not found")
    
    existing_message['content'] = message.content
    existing_message['author'] = message.author
    
    return existing_message


# DELETE - Deletar uma mensagem
@app.delete("/api/messages/{id}")
def delete_message(id: int):
    global messages_db
    message = next((msg for msg in messages_db if msg['id'] == id), None)
    
    if not message:
        raise HTTPException(status_code=404, detail="Message not found")
    
    messages_db = [msg for msg in messages_db if msg['id'] != id]
    return {"message": "Message deleted successfully"}
