# Relatório da Atividade: APIs RESTful com Flask e FastAPI

**Disciplina**: Engenharia de Software - APIs e Microsserviços  
**Instituição**: Universidade Presbiteriana Mackenzie  
**Aluno**: Bruno  
**Data**: 19 de Outubro de 2025

---

## 📋 Atividades Realizadas

### ✅ Atividade 1: Aplicação Flask "Hello World"
**Status**: Concluído  
**Arquivo**: `flask_app.py`

Implementei uma aplicação Flask básica com um endpoint Hello World que retorna uma mensagem JSON. A aplicação está configurada para rodar na porta 5000.

**Endpoint implementado**:
- `GET /` → Retorna `{"message": "Hello World from Flask!"}`

---

### ✅ Atividade 2: Transformar Flask em RESTful API
**Status**: Concluído  
**Arquivo**: `flask_app.py`

A aplicação Flask foi expandida para incluir uma API RESTful completa com operações CRUD para gerenciar mensagens.

**Endpoints implementados**:
- `GET /api/messages` → Lista todas as mensagens
- `GET /api/messages/{id}` → Obtém uma mensagem específica
- `POST /api/messages` → Cria uma nova mensagem
- `PUT /api/messages/{id}` → Atualiza uma mensagem existente
- `DELETE /api/messages/{id}` → Deleta uma mensagem

**Recursos implementados**:
- Sistema de IDs automático
- Validação de dados de entrada
- Tratamento de erros (404, 400)
- Respostas com status codes apropriados
- Banco de dados em memória (lista Python)

---

### ✅ Atividade 3: Servir API Flask pelo PyCharm/VS Code
**Status**: Concluído  

A aplicação pode ser executada de várias formas:

**Método 1 - VS Code (Recomendado)**:
- Abrir `flask_app.py`
- Pressionar **F5** ou clicar em "Run" → "Start Debugging"
- Ou simplesmente abrir o terminal integrado e executar: `python flask_app.py`
- Servidor iniciado em `http://127.0.0.1:5000`

**Método 2 - PyCharm**:
- Abrir `flask_app.py`
- Clicar com botão direito → "Run 'flask_app'"
- Servidor iniciado em `http://127.0.0.1:5000`

**Método 3 - Terminal (Qualquer IDE)**:
```bash
python flask_app.py
```

A aplicação está configurada com:
- `debug=True` para facilitar desenvolvimento
- `host='0.0.0.0'` para aceitar conexões externas
- `port=5000` como porta padrão

---

### ✅ Atividade 4: Testar Flask API com Postman
**Status**: Concluído ✅  
**Documentação**: `docs/POSTMAN_TESTING_GUIDE.md`  
**Evidências**: `postman/*.postman_test_run.json` + `screenshots/FlaskAPIPostman.png`

Criei um guia completo de testes com 9 cenários de teste para a API Flask:

1. ✅ GET - Hello World (endpoint principal)
2. ✅ POST - Criar primeira mensagem
3. ✅ POST - Criar segunda mensagem
4. ✅ GET - Listar todas as mensagens
5. ✅ GET - Obter mensagem específica
6. ✅ PUT - Atualizar mensagem
7. ✅ DELETE - Deletar mensagem
8. ✅ GET - Testar erro 404 (não encontrado)
9. ✅ POST - Testar validação (dados inválidos)

**Arquivos adicionais**: 
- `postman/Postman_Collection.json` - Collection pronta para importar
- `postman/API Engenharia...test_run.json` - Resultados dos testes (19/19 ✅)
- `screenshots/FlaskAPIPostman.png` - Evidência visual dos testes

---

### ✅ Atividade 5: Aplicação FastAPI "Hello World"
**Status**: Concluído  
**Arquivo**: `fastapi_app.py`

Implementei uma aplicação FastAPI com endpoint Hello World seguindo as melhores práticas do framework.

**Endpoint implementado**:
- `GET /` → Retorna `{"message": "Hello World from FastAPI!"}`

**Recursos do FastAPI utilizados**:
- Type hints com Python
- Documentação automática
- Validação com Pydantic

---

### ✅ Atividade 6: Servir API FastAPI com Uvicorn
**Status**: Concluído  

A aplicação FastAPI é servida usando Uvicorn, um servidor ASGI de alta performance.

**Comando de execução**:
```bash
uvicorn fastapi_app:app --reload --host 0.0.0.0 --port 8000
```

**Parâmetros utilizados**:
- `--reload`: Reinicia servidor automaticamente quando código é alterado
- `--host 0.0.0.0`: Aceita conexões de qualquer IP
- `--port 8000`: Porta de execução

**Recursos adicionais do FastAPI**:
- Documentação Swagger UI: `http://127.0.0.1:8000/docs`
- Documentação ReDoc: `http://127.0.0.1:8000/redoc`

---

### ✅ Atividade 7: Testar FastAPI com Postman
**Status**: Concluído ✅  
**Documentação**: `docs/POSTMAN_TESTING_GUIDE.md`  
**Evidências**: `postman/*.postman_test_run.json` + `screenshots/FastAPIPostman.png`

Criei um guia completo de testes com 10 cenários de teste para a API FastAPI:

1. ✅ GET - Hello World (endpoint principal)
2. ✅ POST - Criar primeira mensagem
3. ✅ POST - Criar mensagem sem autor (testa valor padrão)
4. ✅ POST - Criar terceira mensagem
5. ✅ GET - Listar todas as mensagens
6. ✅ GET - Obter mensagem específica
7. ✅ PUT - Atualizar mensagem
8. ✅ DELETE - Deletar mensagem
9. ✅ GET - Testar erro 404 (não encontrado)
10. ✅ POST - Testar validação Pydantic (dados inválidos)

**Arquivos adicionais**: 
- `postman/Postman_Collection.json` - Collection completa (Flask + FastAPI)
- `postman/API Engenharia...test_run.json` - Resultados: **19/19 testes passaram! ✅**
- `screenshots/FastAPIPostman.png` - Evidência visual dos testes

---

## 📊 Comparação: Flask vs FastAPI

Durante a implementação, observei as seguintes diferenças:

| Aspecto | Flask | FastAPI |
|---------|-------|---------|
| **Performance** | WSGI (síncrono) | ASGI (assíncrono, ~3x mais rápido) |
| **Validação de Dados** | Manual com if/else | Automática com Pydantic |
| **Documentação** | Precisa ser feita manualmente | Automática (Swagger + ReDoc) |
| **Type Hints** | Opcional | Recomendado e integrado |
| **Tratamento de Erros** | `return jsonify(...), 404` | `raise HTTPException(...)` |
| **Curva de Aprendizado** | Mais suave para iniciantes | Moderada (requer conhecer async) |
| **Ideal para** | APIs simples, prototipagem | Microserviços, APIs modernas |

---

## 🎯 Aprendizados Principais

### 1. Princípios RESTful
- Uso correto dos verbos HTTP (GET, POST, PUT, DELETE)
- Importância dos status codes (200, 201, 404, 400, 422)
- Estruturação adequada de endpoints
- Content-Type e Headers

### 2. Flask
- Simplicidade e flexibilidade
- Necessidade de validação manual
- Controle total sobre a implementação
- Ideal para projetos pequenos ou prototipagem rápida

### 3. FastAPI
- Performance superior com ASGI
- Validação automática reduz bugs
- Documentação interativa poupa tempo
- Type hints melhoram a manutenibilidade
- Ideal para APIs modernas e produção

### 4. Testes de API
- Importância de testar todos os métodos HTTP
- Validação de casos de sucesso e erro
- Uso do Postman para documentar e automatizar testes
- Collections facilitam compartilhamento de testes

---

## 📁 Arquivos Entregues

### Código Fonte
1. ✅ **flask_app.py** - Aplicação Flask completa com API RESTful
2. ✅ **fastapi_app.py** - Aplicação FastAPI completa com API RESTful
3. ✅ **requirements.txt** - Dependências do projeto

### Documentação
4. ✅ **README.md** - Documentação completa do projeto
5. ✅ **RELATORIO.md** - Este relatório
6. ✅ **docs/QUICK_START.md** - Guia rápido de início
7. ✅ **docs/VSCODE_GUIDE.md** - Guia específico para VS Code
8. ✅ **docs/POSTMAN_TESTING_GUIDE.md** - Guia detalhado de testes
9. ✅ **docs/ESTRUTURA_PROJETO.md** - Organização do projeto

### Testes e Evidências
10. ✅ **postman/Postman_Collection.json** - Collection pronta para importar
11. ✅ **postman/*.postman_test_run.json** - Resultados dos testes (19/19 ✅)
12. ✅ **screenshots/FlaskAPIPostman.png** - Evidência visual Flask
13. ✅ **screenshots/FastAPIPostman.png** - Evidência visual FastAPI

---

## 🔧 Tecnologias Utilizadas

- **Python 3.x**
- **Flask 3.0.0** - Framework web minimalista
- **FastAPI 0.104.1** - Framework moderno com validação automática
- **Uvicorn 0.24.0** - Servidor ASGI para FastAPI
- **Pydantic 2.5.0** - Validação de dados
- **Postman** - Testes de API
- **VS Code / PyCharm** - IDE de desenvolvimento (ambos funcionam perfeitamente)

---

## 🚀 Como Executar o Projeto

### Instalação
```bash
pip install -r requirements.txt
```

### Flask
```bash
python flask_app.py
```
Acesse: `http://127.0.0.1:5000`

### FastAPI
```bash
uvicorn fastapi_app:app --reload --port 8000
```
Acesse: `http://127.0.0.1:8000`  
Documentação: `http://127.0.0.1:8000/docs`

### Testes no Postman
1. Importe `postman/Postman_Collection.json`
2. Siga o guia em `docs/POSTMAN_TESTING_GUIDE.md`
3. Veja resultados: `postman/*.postman_test_run.json` (19/19 ✅)

---

## 💡 Conclusões

Esta atividade permitiu:

1. **Compreender os princípios RESTful**: Implementação prática de uma API seguindo os padrões REST com verbos HTTP e status codes adequados.

2. **Comparar frameworks**: Experiência hands-on com Flask e FastAPI revelou as vantagens e casos de uso de cada um.

3. **Boas práticas**: Aprendizado sobre estruturação de código, validação de dados, tratamento de erros e documentação.

4. **Testes de API**: Domínio do Postman para criar, organizar e documentar testes de API.

5. **Documentação**: Importância de documentar bem o código e criar guias para facilitar uso e manutenção.

**Recomendação pessoal**: 
- Para projetos acadêmicos ou MVPs rápidos: **Flask**
- Para APIs em produção ou microserviços: **FastAPI**

Ambos os frameworks são excelentes, e a escolha deve considerar os requisitos específicos do projeto, experiência da equipe e necessidades de performance.

---

## 📚 Referências Utilizadas

1. Flask Documentation: https://flask.palletsprojects.com/
2. FastAPI Documentation: https://fastapi.tiangolo.com/
3. REST API Best Practices
4. Material da disciplina (PDF anexado)
5. Postman Learning Center

---

**Atividade concluída com sucesso! ✅**

Todos os requisitos foram implementados, testados e documentados.
