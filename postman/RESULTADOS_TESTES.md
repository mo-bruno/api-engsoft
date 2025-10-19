# 📊 Resultados dos Testes - Postman

**Data**: 19 de Outubro de 2025  
**Aluno**: Bruno  
**Atividade**: APIs RESTful com Flask e FastAPI

---

## ✅ Resumo Executivo

| Métrica | Resultado |
|---------|-----------|
| **Total de Testes** | 19 |
| **Testes Passados** | 19 ✅ |
| **Testes Falhados** | 0 |
| **Taxa de Sucesso** | 100% |
| **Tempo Total** | 58ms |
| **Status** | ✅ TODOS OS TESTES PASSARAM |

---

## 🧪 Detalhamento dos Testes

### Flask API (Porta 5000) - 9 Testes

| # | Teste | Método | Endpoint | Status | Tempo |
|---|-------|--------|----------|--------|-------|
| 1 | Hello World | GET | `/` | ✅ 200 OK | 6ms |
| 2 | Criar Mensagem | POST | `/api/messages` | ✅ 201 CREATED | 3ms |
| 3 | Segunda Mensagem | POST | `/api/messages` | ✅ 201 CREATED | 3ms |
| 4 | Listar Todas | GET | `/api/messages` | ✅ 200 OK | 3ms |
| 5 | Mensagem Específica | GET | `/api/messages/1` | ✅ 200 OK | 3ms |
| 6 | Atualizar Mensagem | PUT | `/api/messages/1` | ✅ 200 OK | 3ms |
| 7 | Deletar Mensagem | DELETE | `/api/messages/2` | ✅ 200 OK | 3ms |
| 8 | Erro 404 | GET | `/api/messages/999` | ✅ 404 NOT FOUND | 2ms |
| 9 | Erro Validação | POST | `/api/messages` | ✅ 400 BAD REQUEST | 3ms |

**Subtotal**: 9/9 testes passaram ✅

---

### FastAPI (Porta 8000) - 10 Testes

| # | Teste | Método | Endpoint | Status | Tempo |
|---|-------|--------|----------|--------|-------|
| 1 | Hello World | GET | `/` | ✅ 200 OK | 3ms |
| 2 | Criar Mensagem | POST | `/api/messages` | ✅ 201 Created | 4ms |
| 3 | Mensagem Sem Autor | POST | `/api/messages` | ✅ 201 Created | 3ms |
| 4 | Terceira Mensagem | POST | `/api/messages` | ✅ 201 Created | 2ms |
| 5 | Listar Todas | GET | `/api/messages` | ✅ 200 OK | 3ms |
| 6 | Mensagem Específica | GET | `/api/messages/1` | ✅ 200 OK | 3ms |
| 7 | Atualizar Mensagem | PUT | `/api/messages/1` | ✅ 200 OK | 3ms |
| 8 | Deletar Mensagem | DELETE | `/api/messages/2` | ✅ 200 OK | 3ms |
| 9 | Erro 404 | GET | `/api/messages/999` | ✅ 404 Not Found | 2ms |
| 10 | Erro Validação Pydantic | POST | `/api/messages` | ✅ 422 Unprocessable | 3ms |

**Subtotal**: 10/10 testes passaram ✅

---

## 📈 Análise de Performance

### Comparação de Tempo de Resposta

| API | Tempo Médio | Tempo Mínimo | Tempo Máximo |
|-----|-------------|--------------|--------------|
| **Flask** | 3.2ms | 2ms | 6ms |
| **FastAPI** | 2.9ms | 2ms | 4ms |

### Observações:
- ✅ FastAPI demonstrou resposta ligeiramente mais rápida
- ✅ Ambas as APIs responderam em menos de 10ms
- ✅ Performance excelente para ambos os frameworks
- ✅ Diferença de performance mínima em operações simples

---

## 🎯 Status Codes Validados

### Flask API
- ✅ `200 OK` - Operações GET e PUT bem-sucedidas
- ✅ `201 CREATED` - POST criou recursos com sucesso
- ✅ `400 BAD REQUEST` - Validação funcionando corretamente
- ✅ `404 NOT FOUND` - Erro de recurso não encontrado funcionando

### FastAPI
- ✅ `200 OK` - Operações GET, PUT e DELETE bem-sucedidas
- ✅ `201 Created` - POST criou recursos com sucesso
- ✅ `404 Not Found` - Erro de recurso não encontrado funcionando
- ✅ `422 Unprocessable Content` - Validação Pydantic funcionando

---

## 🔍 Testes de Funcionalidades

### CRUD Completo - Flask ✅
- ✅ **Create**: POST cria novas mensagens com ID automático
- ✅ **Read**: GET lista todas e busca específicas por ID
- ✅ **Update**: PUT atualiza mensagens existentes
- ✅ **Delete**: DELETE remove mensagens do banco em memória

### CRUD Completo - FastAPI ✅
- ✅ **Create**: POST cria com validação Pydantic
- ✅ **Read**: GET com type hints e response models
- ✅ **Update**: PUT com validação automática
- ✅ **Delete**: DELETE com tratamento de exceções

### Validações ✅
- ✅ Flask: Validação manual de campos obrigatórios
- ✅ FastAPI: Validação automática com Pydantic Models
- ✅ Ambos: Tratamento adequado de erros 404

### Banco de Dados em Memória ✅
- ✅ Sistema de IDs automático funcionando
- ✅ Persistência durante execução da aplicação
- ✅ Operações CRUD não interferem entre si

---

## 📸 Evidências Visuais

### Screenshots Disponíveis:
1. **FlaskAPIPostman.png** - Testes da API Flask
   - Mostra requisições e respostas
   - Evidencia status codes corretos
   - Demonstra estrutura JSON

2. **FastAPIPostman.png** - Testes da API FastAPI
   - Mostra requisições e respostas
   - Evidencia validação Pydantic
   - Demonstra documentação automática

---

## 🎓 Cobertura de Testes

### Métodos HTTP Testados
- ✅ **GET** - 8 testes (4 Flask + 4 FastAPI)
- ✅ **POST** - 7 testes (3 Flask + 4 FastAPI)
- ✅ **PUT** - 2 testes (1 Flask + 1 FastAPI)
- ✅ **DELETE** - 2 testes (1 Flask + 1 FastAPI)

### Cenários Testados
- ✅ Casos de sucesso (criação, leitura, atualização, deleção)
- ✅ Casos de erro (404, 400, 422)
- ✅ Validação de dados de entrada
- ✅ Valores padrão (FastAPI - author="Anonymous")
- ✅ Listagem completa de recursos
- ✅ Busca por ID específico

---

## 🏆 Conclusões

### Pontos Fortes - Flask
1. ✅ Todos os endpoints funcionando perfeitamente
2. ✅ Validação manual implementada corretamente
3. ✅ Status codes apropriados
4. ✅ Respostas JSON bem estruturadas
5. ✅ Tratamento de erros adequado

### Pontos Fortes - FastAPI
1. ✅ Todos os endpoints funcionando perfeitamente
2. ✅ Validação automática Pydantic funcional
3. ✅ Status codes RESTful corretos
4. ✅ Performance ligeiramente superior
5. ✅ Documentação automática (/docs, /redoc)

### Resultado Final
🎉 **PROJETO 100% FUNCIONAL E TESTADO**

- ✅ Todas as 7 atividades concluídas
- ✅ 19/19 testes passaram
- ✅ 100% de taxa de sucesso
- ✅ Ambas as APIs totalmente funcionais
- ✅ Documentação completa
- ✅ Evidências coletadas

---

## 📦 Arquivos de Evidência

1. **Postman_Collection.json** - Collection importável com todos os testes
2. **API Engenharia...test_run.json** - Resultados detalhados da execução
3. **FlaskAPIPostman.png** - Screenshot dos testes Flask
4. **FastAPIPostman.png** - Screenshot dos testes FastAPI

---

**Projeto validado e pronto para entrega! ✅**

Data do teste: 19/10/2025 às 14:58:36 UTC  
Executado por: Bruno Oliveira  
Disciplina: Engenharia de Software - APIs e Microsserviços  
Instituição: Universidade Presbiteriana Mackenzie
