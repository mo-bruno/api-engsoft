# 📦 Estrutura do Projeto

```
api-engsoft/
│
├── � docs/                                 # Documentação do projeto
│   ├── POSTMAN_TESTING_GUIDE.md            # Guia detalhado de testes Postman
│   ├── QUICK_START.md                      # Guia rápido de início
│   ├── VSCODE_GUIDE.md                     # Guia específico para VS Code
│   └── ESTRUTURA_PROJETO.md                # Este arquivo
│
├── 📁 postman/                              # Arquivos do Postman
│   ├── Postman_Collection.json             # Collection importável
│   └── API Engenharia...test_run.json      # Resultados dos testes
│
├── 📁 screenshots/                          # Capturas de tela
│   ├── FlaskAPIPostman.png                 # Screenshot testes Flask
│   └── FastAPIPostman.png                  # Screenshot testes FastAPI
│
├── �📄 flask_app.py                          # Aplicação Flask com API RESTful
├── 📄 fastapi_app.py                        # Aplicação FastAPI com API RESTful
│
├── 📋 requirements.txt                      # Dependências Python
├── 📋 .gitignore                            # Arquivos ignorados pelo Git
│
├── 📖 README.md                             # Documentação completa do projeto
├── 📖 RELATORIO.md                          # Relatório final da atividade
│
└── 📚 7 Engenharia de Software.pdf         # Material da disciplina

```

---

## 🎯 Guia de Uso por Arquivo

### 🚀 Para Começar Rapidamente
1. Leia: **docs/QUICK_START.md**
2. **Usando VS Code?** Leia também: **docs/VSCODE_GUIDE.md** 
3. Instale dependências: `pip install -r requirements.txt`
4. Execute Flask: `python flask_app.py`
5. Execute FastAPI: `uvicorn fastapi_app:app --reload`

### 📖 Para Entender o Projeto Completo
- Leia: **README.md** (raiz do projeto)
- Contém: Instalação, execução, endpoints, comparações

### 🧪 Para Testar as APIs
1. Importe no Postman: **postman/Postman_Collection.json**
2. Siga o guia: **docs/POSTMAN_TESTING_GUIDE.md**
3. Teste todos os 19 endpoints (9 Flask + 10 FastAPI)
4. Veja os resultados: **postman/API Engenharia...test_run.json** ✅

### 📝 Para Entregar/Apresentar
- Arquivo principal: **RELATORIO.md** (raiz do projeto)
- Contém: Todas as atividades, comparações, aprendizados
- Screenshots: **screenshots/** (evidências dos testes)

### 💻 Para Desenvolver
- **flask_app.py**: Edite para modificar API Flask
- **fastapi_app.py**: Edite para modificar API FastAPI
- **requirements.txt**: Adicione novas dependências

---

## 📊 Resumo dos Endpoints Criados

### Flask API (porta 5000) - 6 endpoints
```
GET    /                           → Hello World
GET    /api/messages              → Listar todas
GET    /api/messages/{id}         → Buscar por ID
POST   /api/messages              → Criar nova
PUT    /api/messages/{id}         → Atualizar
DELETE /api/messages/{id}         → Deletar
```

### FastAPI (porta 8000) - 6 endpoints + documentação
```
GET    /                           → Hello World
GET    /api/messages              → Listar todas
GET    /api/messages/{id}         → Buscar por ID
POST   /api/messages              → Criar nova
PUT    /api/messages/{id}         → Atualizar
DELETE /api/messages/{id}         → Deletar

BONUS:
GET    /docs                      → Documentação Swagger UI
GET    /redoc                     → Documentação ReDoc
```

---

## ✅ Checklist de Entrega

- [x] Flask "Hello World" implementado
- [x] Flask transformado em RESTful API
- [x] Flask servido pelo PyCharm
- [x] FastAPI "Hello World" implementado
- [x] FastAPI com métodos REST
- [x] FastAPI servido com Uvicorn
- [x] Guia completo de testes Postman
- [x] Collection Postman pronta para importar
- [x] Documentação completa
- [x] Relatório da atividade
- [x] Código comentado e limpo
- [x] Requirements.txt com dependências

---

## 🎓 Conteúdo de Aprendizado

### Conceitos Implementados:
✅ REST API principles  
✅ HTTP methods (GET, POST, PUT, DELETE)  
✅ Status codes (200, 201, 404, 400, 422)  
✅ JSON responses  
✅ Request validation  
✅ Error handling  
✅ CRUD operations  
✅ In-memory database  
✅ API documentation  
✅ API testing with Postman  

### Frameworks Dominados:
✅ Flask - Minimalista e flexível  
✅ FastAPI - Moderno com validação automática  
✅ Uvicorn - Servidor ASGI de alta performance  

---

## 💡 Dicas Importantes

1. **Sempre execute um framework por vez** (Flask OU FastAPI)
2. **Use portas diferentes** (5000 para Flask, 8000 para FastAPI)
3. **Importe a Collection do Postman** para facilitar testes
4. **Teste primeiro o endpoint /** antes dos outros
5. **Consulte /docs no FastAPI** para ver documentação interativa

---

## 📞 Suporte

Se tiver dúvidas:
1. Leia o **QUICK_START.md** primeiro
2. Consulte o **README.md** para detalhes
3. Veja exemplos no **POSTMAN_TESTING_GUIDE.md**
4. Verifique o **RELATORIO.md** para entender as escolhas

---

**Projeto completo e pronto para uso! 🎉**
