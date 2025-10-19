# 🚀 Guia Rápido de Início

## Instalação e Execução - Passo a Passo

### 1️⃣ Instalar Dependências

Abra o terminal no PyCharm ou PowerShell na pasta do projeto e execute:

```powershell
pip install Flask fastapi uvicorn[standard]
```

Ou use o arquivo requirements.txt:

```powershell
pip install -r requirements.txt
```

---

### 2️⃣ Executar a API Flask

**Opção A - Via VS Code:**
1. Abra o arquivo `flask_app.py`
2. Abra o terminal integrado (**Ctrl+`**)
3. Execute: `python flask_app.py`
4. Acesse: `http://127.0.0.1:5000`

**Opção B - Via PyCharm:**
1. Abra o arquivo `flask_app.py`
2. Clique com botão direito → **Run 'flask_app'**
3. Acesse: `http://127.0.0.1:5000`

**Opção C - Via Terminal:**
```powershell
python flask_app.py
```

📌 **Usando VS Code?** Veja o guia completo em `docs/VSCODE_GUIDE.md`

**Teste no navegador:**
- Abra: `http://127.0.0.1:5000/`
- Você verá: `{"message": "Hello World from Flask!"}`

---

### 3️⃣ Executar a API FastAPI

**Via Terminal (VS Code, PyCharm ou PowerShell):**
```powershell
uvicorn fastapi_app:app --reload --host 0.0.0.0 --port 8000
```

💡 **Dica VS Code**: Pressione **Ctrl+`** para abrir o terminal integrado

**Teste no navegador:**
- Abra: `http://127.0.0.1:8000/`
- Você verá: `{"message": "Hello World from FastAPI!"}`

**Documentação Automática:**
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

---

### 4️⃣ Testar com Postman

**Opção A - Importar Collection (Recomendado):**
1. Abra o Postman
2. Click em **Import**
3. Selecione o arquivo `postman/Postman_Collection.json`
4. Todos os testes estarão prontos para usar!

**Opção B - Testes Manuais:**
Consulte o arquivo **docs/POSTMAN_TESTING_GUIDE.md** para:
- Instruções detalhadas de cada teste
- Exemplos de requisições
- Respostas esperadas
- Casos de erro

---

## 📋 Resumo dos Endpoints

### Flask (porta 5000)
```
GET    http://127.0.0.1:5000/                  → Hello World
GET    http://127.0.0.1:5000/api/messages      → Listar mensagens
GET    http://127.0.0.1:5000/api/messages/1    → Buscar mensagem
POST   http://127.0.0.1:5000/api/messages      → Criar mensagem
PUT    http://127.0.0.1:5000/api/messages/1    → Atualizar mensagem
DELETE http://127.0.0.1:5000/api/messages/1    → Deletar mensagem
```

### FastAPI (porta 8000)
```
GET    http://127.0.0.1:8000/                  → Hello World
GET    http://127.0.0.1:8000/api/messages      → Listar mensagens
GET    http://127.0.0.1:8000/api/messages/1    → Buscar mensagem
POST   http://127.0.0.1:8000/api/messages      → Criar mensagem
PUT    http://127.0.0.1:8000/api/messages/1    → Atualizar mensagem
DELETE http://127.0.0.1:8000/api/messages/1    → Deletar mensagem
```

---

## 🧪 Exemplo Rápido de Teste no Postman

### Criar uma mensagem (POST):
1. Método: **POST**
2. URL: `http://127.0.0.1:5000/api/messages` (Flask) ou `http://127.0.0.1:8000/api/messages` (FastAPI)
3. Headers: `Content-Type: application/json`
4. Body (raw JSON):
```json
{
    "content": "Minha primeira mensagem",
    "author": "Bruno"
}
```
5. Click **Send**
6. Resposta esperada (201 Created):
```json
{
    "id": 1,
    "content": "Minha primeira mensagem",
    "author": "Bruno"
}
```

---

## ❓ Problemas Comuns

### "Module not found"
```powershell
pip install Flask fastapi uvicorn[standard]
```

### "Port already in use"
Mude a porta no código ou use:
```powershell
# Flask
python flask_app.py  # Edite o arquivo para usar port=5001

# FastAPI
uvicorn fastapi_app:app --reload --port 8001
```

### Aplicação não conecta
Verifique se está rodando no terminal do PyCharm

---

## 📚 Arquivos Importantes

- **flask_app.py** → Código da API Flask
- **fastapi_app.py** → Código da API FastAPI
- **docs/POSTMAN_TESTING_GUIDE.md** → Guia completo de testes
- **docs/VSCODE_GUIDE.md** → Guia para VS Code
- **README.md** → Documentação detalhada
- **requirements.txt** → Dependências do projeto
- **postman/** → Collection e resultados dos testes
- **screenshots/** → Evidências visuais

---

**Pronto para começar! 🎉**

Siga a ordem:
1. Instale as dependências
2. Execute Flask
3. Teste no Postman (veja POSTMAN_TESTING_GUIDE.md)
4. Execute FastAPI
5. Teste no Postman novamente
