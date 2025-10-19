# Guia de Testes com Postman

Este documento contém instruções detalhadas para testar as APIs Flask e FastAPI implementadas.

---

## Parte 1: Testando a API Flask

### Passo 1: Executar a Aplicação Flask

1. Abra o PyCharm
2. Abra o arquivo `flask_app.py`
3. Execute o arquivo clicando com o botão direito e selecionando "Run 'flask_app'"
4. A aplicação estará rodando em: `http://127.0.0.1:5000`
5. Você verá no terminal: "Running on http://127.0.0.1:5000"

### Passo 2: Testes no Postman - API Flask

#### Teste 1: GET - Hello World (Endpoint Principal)
- **Método**: GET
- **URL**: `http://127.0.0.1:5000/`
- **Headers**: (nenhum necessário)
- **Body**: (vazio)
- **Resultado Esperado**: 
  - Status: 200 OK
  - Response:
    ```json
    {
        "message": "Hello World from Flask!"
    }
    ```

#### Teste 2: POST - Criar uma nova mensagem
- **Método**: POST
- **URL**: `http://127.0.0.1:5000/api/messages`
- **Headers**: 
  - `Content-Type: application/json`
- **Body** (selecione "raw" e "JSON"):
    ```json
    {
        "content": "Minha primeira mensagem",
        "author": "Bruno"
    }
    ```
- **Resultado Esperado**: 
  - Status: 201 Created
  - Response:
    ```json
    {
        "id": 1,
        "content": "Minha primeira mensagem",
        "author": "Bruno"
    }
    ```

#### Teste 3: POST - Criar outra mensagem (para testar listagem)
- **Método**: POST
- **URL**: `http://127.0.0.1:5000/api/messages`
- **Headers**: 
  - `Content-Type: application/json`
- **Body**:
    ```json
    {
        "content": "Segunda mensagem de teste",
        "author": "Maria"
    }
    ```
- **Resultado Esperado**: 
  - Status: 201 Created
  - Response com id: 2

#### Teste 4: GET - Listar todas as mensagens
- **Método**: GET
- **URL**: `http://127.0.0.1:5000/api/messages`
- **Headers**: (nenhum necessário)
- **Body**: (vazio)
- **Resultado Esperado**: 
  - Status: 200 OK
  - Response:
    ```json
    {
        "messages": [
            {
                "id": 1,
                "content": "Minha primeira mensagem",
                "author": "Bruno"
            },
            {
                "id": 2,
                "content": "Segunda mensagem de teste",
                "author": "Maria"
            }
        ],
        "total": 2
    }
    ```

#### Teste 5: GET - Obter uma mensagem específica
- **Método**: GET
- **URL**: `http://127.0.0.1:5000/api/messages/1`
- **Headers**: (nenhum necessário)
- **Body**: (vazio)
- **Resultado Esperado**: 
  - Status: 200 OK
  - Response:
    ```json
    {
        "id": 1,
        "content": "Minha primeira mensagem",
        "author": "Bruno"
    }
    ```

#### Teste 6: PUT - Atualizar uma mensagem
- **Método**: PUT
- **URL**: `http://127.0.0.1:5000/api/messages/1`
- **Headers**: 
  - `Content-Type: application/json`
- **Body**:
    ```json
    {
        "content": "Mensagem atualizada",
        "author": "Bruno Oliveira"
    }
    ```
- **Resultado Esperado**: 
  - Status: 200 OK
  - Response:
    ```json
    {
        "id": 1,
        "content": "Mensagem atualizada",
        "author": "Bruno Oliveira"
    }
    ```

#### Teste 7: DELETE - Deletar uma mensagem
- **Método**: DELETE
- **URL**: `http://127.0.0.1:5000/api/messages/2`
- **Headers**: (nenhum necessário)
- **Body**: (vazio)
- **Resultado Esperado**: 
  - Status: 200 OK
  - Response:
    ```json
    {
        "message": "Message deleted successfully"
    }
    ```

#### Teste 8: GET - Verificar erro 404 (mensagem não encontrada)
- **Método**: GET
- **URL**: `http://127.0.0.1:5000/api/messages/999`
- **Headers**: (nenhum necessário)
- **Body**: (vazio)
- **Resultado Esperado**: 
  - Status: 404 Not Found
  - Response:
    ```json
    {
        "error": "Message not found"
    }
    ```

#### Teste 9: POST - Verificar validação (sem content)
- **Método**: POST
- **URL**: `http://127.0.0.1:5000/api/messages`
- **Headers**: 
  - `Content-Type: application/json`
- **Body**:
    ```json
    {
        "author": "Teste"
    }
    ```
- **Resultado Esperado**: 
  - Status: 400 Bad Request
  - Response:
    ```json
    {
        "error": "Content is required"
    }
    ```

---

## Parte 2: Testando a API FastAPI

### Passo 1: Executar a Aplicação FastAPI

#### Opção 1: Via PyCharm com Uvicorn
1. Abra o terminal integrado do PyCharm (View > Tool Windows > Terminal)
2. Execute o comando:
   ```bash
   uvicorn fastapi_app:app --reload --host 0.0.0.0 --port 8000
   ```
3. A aplicação estará rodando em: `http://127.0.0.1:8000`
4. Você pode acessar a documentação automática em: `http://127.0.0.1:8000/docs`

#### Opção 2: Via Terminal do Sistema
1. Abra o terminal do sistema
2. Navegue até a pasta do projeto: `cd d:\Projetos\Mackenzie\api-engsoft`
3. Execute: `uvicorn fastapi_app:app --reload --host 0.0.0.0 --port 8000`

### Passo 2: Testes no Postman - API FastAPI

#### Teste 1: GET - Hello World (Endpoint Principal)
- **Método**: GET
- **URL**: `http://127.0.0.1:8000/`
- **Headers**: (nenhum necessário)
- **Body**: (vazio)
- **Resultado Esperado**: 
  - Status: 200 OK
  - Response:
    ```json
    {
        "message": "Hello World from FastAPI!"
    }
    ```

#### Teste 2: POST - Criar uma nova mensagem
- **Método**: POST
- **URL**: `http://127.0.0.1:8000/api/messages`
- **Headers**: 
  - `Content-Type: application/json`
- **Body** (selecione "raw" e "JSON"):
    ```json
    {
        "content": "Primeira mensagem no FastAPI",
        "author": "Bruno"
    }
    ```
- **Resultado Esperado**: 
  - Status: 201 Created
  - Response:
    ```json
    {
        "id": 1,
        "content": "Primeira mensagem no FastAPI",
        "author": "Bruno"
    }
    ```

#### Teste 3: POST - Criar mensagem com autor padrão
- **Método**: POST
- **URL**: `http://127.0.0.1:8000/api/messages`
- **Headers**: 
  - `Content-Type: application/json`
- **Body**:
    ```json
    {
        "content": "Mensagem sem autor especificado"
    }
    ```
- **Resultado Esperado**: 
  - Status: 201 Created
  - Response (note que "author" será "Anonymous"):
    ```json
    {
        "id": 2,
        "content": "Mensagem sem autor especificado",
        "author": "Anonymous"
    }
    ```

#### Teste 4: POST - Criar mais uma mensagem
- **Método**: POST
- **URL**: `http://127.0.0.1:8000/api/messages`
- **Headers**: 
  - `Content-Type: application/json`
- **Body**:
    ```json
    {
        "content": "Terceira mensagem",
        "author": "João"
    }
    ```
- **Resultado Esperado**: 
  - Status: 201 Created

#### Teste 5: GET - Listar todas as mensagens
- **Método**: GET
- **URL**: `http://127.0.0.1:8000/api/messages`
- **Headers**: (nenhum necessário)
- **Body**: (vazio)
- **Resultado Esperado**: 
  - Status: 200 OK
  - Response:
    ```json
    {
        "messages": [
            {
                "id": 1,
                "content": "Primeira mensagem no FastAPI",
                "author": "Bruno"
            },
            {
                "id": 2,
                "content": "Mensagem sem autor especificado",
                "author": "Anonymous"
            },
            {
                "id": 3,
                "content": "Terceira mensagem",
                "author": "João"
            }
        ],
        "total": 3
    }
    ```

#### Teste 6: GET - Obter uma mensagem específica
- **Método**: GET
- **URL**: `http://127.0.0.1:8000/api/messages/1`
- **Headers**: (nenhum necessário)
- **Body**: (vazio)
- **Resultado Esperado**: 
  - Status: 200 OK
  - Response:
    ```json
    {
        "id": 1,
        "content": "Primeira mensagem no FastAPI",
        "author": "Bruno"
    }
    ```

#### Teste 7: PUT - Atualizar uma mensagem
- **Método**: PUT
- **URL**: `http://127.0.0.1:8000/api/messages/1`
- **Headers**: 
  - `Content-Type: application/json`
- **Body**:
    ```json
    {
        "content": "Mensagem atualizada no FastAPI",
        "author": "Bruno Oliveira"
    }
    ```
- **Resultado Esperado**: 
  - Status: 200 OK
  - Response:
    ```json
    {
        "id": 1,
        "content": "Mensagem atualizada no FastAPI",
        "author": "Bruno Oliveira"
    }
    ```

#### Teste 8: DELETE - Deletar uma mensagem
- **Método**: DELETE
- **URL**: `http://127.0.0.1:8000/api/messages/2`
- **Headers**: (nenhum necessário)
- **Body**: (vazio)
- **Resultado Esperado**: 
  - Status: 200 OK
  - Response:
    ```json
    {
        "message": "Message deleted successfully"
    }
    ```

#### Teste 9: GET - Verificar erro 404 (mensagem não encontrada)
- **Método**: GET
- **URL**: `http://127.0.0.1:8000/api/messages/999`
- **Headers**: (nenhum necessário)
- **Body**: (vazio)
- **Resultado Esperado**: 
  - Status: 404 Not Found
  - Response:
    ```json
    {
        "detail": "Message not found"
    }
    ```

#### Teste 10: POST - Verificar validação do Pydantic (dados inválidos)
- **Método**: POST
- **URL**: `http://127.0.0.1:8000/api/messages`
- **Headers**: 
  - `Content-Type: application/json`
- **Body**:
    ```json
    {
        "author": "Teste"
    }
    ```
- **Resultado Esperado**: 
  - Status: 422 Unprocessable Entity
  - Response mostrará erro de validação informando que o campo "content" é obrigatório

---

## Dicas Importantes para o Postman

### 1. Organizando suas Requisições
- Crie uma **Collection** chamada "API Flask" e outra "API FastAPI"
- Organize os testes por método HTTP (GET, POST, PUT, DELETE)
- Salve todas as requisições para facilitar testes futuros

### 2. Configurando Headers
- Para requisições POST e PUT, sempre adicione o header:
  - Key: `Content-Type`
  - Value: `application/json`
- Você pode configurar isso nas "Collection Settings" para aplicar automaticamente

### 3. Usando Variáveis no Postman
Você pode criar variáveis para facilitar:
- Crie uma variável `flask_url` = `http://127.0.0.1:5000`
- Crie uma variável `fastapi_url` = `http://127.0.0.1:8000`
- Use nas requisições: `{{flask_url}}/api/messages`

### 4. Verificando Respostas
- Observe sempre o **Status Code** (200, 201, 404, etc.)
- Verifique o **Response Body** está no formato esperado
- Confira o **Response Time** na aba "Test Results"

### 5. Ordem Recomendada de Testes
1. Teste primeiro o endpoint principal (Hello World)
2. Crie mensagens com POST
3. Liste todas as mensagens com GET
4. Busque mensagens específicas com GET
5. Atualize com PUT
6. Delete com DELETE
7. Teste os casos de erro (404, 400, etc.)

---

## Documentação Interativa do FastAPI

Uma vantagem do FastAPI é a documentação automática:

1. Com a aplicação FastAPI rodando, acesse: `http://127.0.0.1:8000/docs`
2. Você verá uma interface Swagger UI interativa
3. Pode testar todos os endpoints diretamente pelo navegador
4. Alternativa: Acesse `http://127.0.0.1:8000/redoc` para documentação ReDoc

---

## Comparação: Flask vs FastAPI

### Diferenças Observadas:

1. **Validação de Dados**:
   - Flask: Validação manual com `if not data`
   - FastAPI: Validação automática com Pydantic Models

2. **Documentação**:
   - Flask: Sem documentação automática
   - FastAPI: Documentação automática com Swagger UI

3. **Status Codes**:
   - Flask: Retornados manualmente (ex: `return jsonify(...), 201`)
   - FastAPI: Pode ser configurado no decorator (`@app.post(..., status_code=201)`)

4. **Tratamento de Erros**:
   - Flask: Retorna `jsonify({"error": "..."}), 404`
   - FastAPI: Usa `HTTPException(status_code=404, detail="...")`

5. **Performance**:
   - Flask: Servidor WSGI tradicional
   - FastAPI: Servidor ASGI (Uvicorn), mais rápido e suporta async

---

## Troubleshooting

### Problema: "Address already in use"
**Solução**: Outra aplicação está usando a porta. Pare a outra aplicação ou use outra porta:
- Flask: Mude `port=5000` para `port=5001` no arquivo
- FastAPI: Use `uvicorn fastapi_app:app --reload --port 8001`

### Problema: "Connection refused" no Postman
**Solução**: Verifique se a aplicação está realmente rodando no PyCharm/Terminal

### Problema: "404 Not Found" em todos os endpoints
**Solução**: Verifique se você está usando a URL correta incluindo o protocolo `http://`

### Problema: "Module not found" ao executar
**Solução**: Instale as dependências (veja arquivo requirements.txt)

---

## Conclusão

Após completar todos os testes, você terá:
- ✅ Implementado duas APIs RESTful funcionais
- ✅ Testado todos os métodos HTTP (GET, POST, PUT, DELETE)
- ✅ Entendido as diferenças entre Flask e FastAPI
- ✅ Praticado o uso do Postman para testar APIs

**Boa sorte com a atividade!**
