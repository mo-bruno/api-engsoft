# 🚀 Guia Completo para VS Code

## Por que o VS Code funciona perfeitamente?

O VS Code é totalmente capaz de executar APIs Python e oferece várias vantagens:
- ✅ Terminal integrado
- ✅ Extensões Python poderosas
- ✅ Debug integrado
- ✅ Leve e rápido
- ✅ Gratuito e open source
- ✅ Integração com Git

**Você NÃO precisa do PyCharm!** 😊

---

## 📥 Configuração Inicial no VS Code

### 1. Instalar Extensão Python
1. Abra o VS Code
2. Vá em Extensions (Ctrl+Shift+X)
3. Procure por "Python" (da Microsoft)
4. Clique em **Install**

### 2. Selecionar Interpretador Python
1. Abra o Command Palette (Ctrl+Shift+P)
2. Digite: "Python: Select Interpreter"
3. Escolha o Python instalado no seu sistema

---

## 🎯 Executando Flask no VS Code

### Método 1: Terminal Integrado (Mais Simples)
1. Abra o terminal integrado: **Ctrl+`** (ou View → Terminal)
2. Execute:
   ```powershell
   python flask_app.py
   ```
3. Acesse: `http://127.0.0.1:5000`
4. Para parar: **Ctrl+C** no terminal

### Método 2: Botão "Run" (Debug)
1. Abra o arquivo `flask_app.py`
2. Pressione **F5** ou clique em "Run" → "Start Debugging"
3. Escolha "Python File" quando perguntado
4. O servidor iniciará automaticamente

### Método 3: Run Python File
1. Abra `flask_app.py`
2. Clique no ícone ▶️ (Run Python File) no canto superior direito
3. Servidor iniciará no terminal integrado

---

## 🎯 Executando FastAPI no VS Code

### Via Terminal Integrado (Recomendado)
1. Abra o terminal integrado: **Ctrl+`**
2. Execute:
   ```powershell
   uvicorn fastapi_app:app --reload --host 0.0.0.0 --port 8000
   ```
3. Acesse: 
   - API: `http://127.0.0.1:8000`
   - Docs: `http://127.0.0.1:8000/docs`
4. Para parar: **Ctrl+C** no terminal

---

## 📋 Passo a Passo Completo no VS Code

### 1️⃣ Instalar Dependências
```powershell
# Terminal integrado (Ctrl+`)
pip install -r requirements.txt
```

Ou instale individualmente:
```powershell
pip install Flask fastapi uvicorn[standard]
```

### 2️⃣ Testar Flask
```powershell
# No terminal do VS Code
python flask_app.py
```

**Teste no navegador**: `http://127.0.0.1:5000/`

### 3️⃣ Testar FastAPI
```powershell
# No terminal do VS Code
uvicorn fastapi_app:app --reload --port 8000
```

**Teste no navegador**: 
- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/docs` (Documentação interativa!)

### 4️⃣ Testar no Postman
1. Importe o arquivo `Postman_Collection.json`
2. Execute os testes seguindo o `POSTMAN_TESTING_GUIDE.md`

---

## 💡 Dicas Úteis do VS Code

### Atalhos Importantes:
- **Ctrl+`**: Abrir/fechar terminal
- **F5**: Iniciar debug
- **Ctrl+C**: Parar servidor (no terminal)
- **Ctrl+Shift+P**: Command Palette
- **Ctrl+Shift+`**: Criar novo terminal

### Ver Múltiplos Terminais:
Você pode ter Flask e FastAPI rodando simultaneamente:
1. Terminal 1: `python flask_app.py` (porta 5000)
2. Terminal 2 (novo): Clique no + no terminal
3. Terminal 2: `uvicorn fastapi_app:app --reload --port 8000`

### Extensões Recomendadas:
- ✅ **Python** (Microsoft) - Essencial
- ✅ **Pylance** (Microsoft) - IntelliSense melhorado
- ✅ **REST Client** - Testar APIs direto no VS Code (alternativa ao Postman)
- ✅ **Thunder Client** - Cliente REST integrado no VS Code

---

## 🔧 Configuração de Debug (Opcional)

Crie um arquivo `.vscode/launch.json` para facilitar o debug:

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Flask",
            "type": "python",
            "request": "launch",
            "program": "${workspaceFolder}/flask_app.py",
            "console": "integratedTerminal"
        },
        {
            "name": "FastAPI",
            "type": "python",
            "request": "launch",
            "module": "uvicorn",
            "args": [
                "fastapi_app:app",
                "--reload",
                "--port",
                "8000"
            ],
            "console": "integratedTerminal"
        }
    ]
}
```

Depois disso, você pode:
1. Ir em "Run and Debug" (Ctrl+Shift+D)
2. Escolher "Flask" ou "FastAPI" no dropdown
3. Clicar no botão verde ▶️

---

## 🆚 VS Code vs PyCharm para esta Atividade

| Recurso | VS Code | PyCharm |
|---------|---------|---------|
| **Executar Flask** | ✅ Perfeitamente | ✅ Perfeitamente |
| **Executar FastAPI** | ✅ Perfeitamente | ✅ Perfeitamente |
| **Terminal Integrado** | ✅ Excelente | ✅ Excelente |
| **Debug Python** | ✅ Completo | ✅ Completo |
| **Gratuito** | ✅ Sim | ⚠️ Community Edition |
| **Leve/Rápido** | ✅ Muito | ⚠️ Mais pesado |
| **Extensões** | ✅ Muitas | ✅ Muitas |
| **Curva de Aprendizado** | ✅ Mais simples | ⚠️ Mais complexa |

**Conclusão**: Para esta atividade, **VS Code é perfeitamente adequado e até mais simples!**

---

## 🎓 Resumo para a Atividade

### ✅ O que dizer no relatório:

**Original** (requer PyCharm):
> "Utilizando o PyCharm, implementei e executei a aplicação Flask..."

**Adaptado** (usando VS Code):
> "Utilizando o VS Code, implementei e executei a aplicação Flask através do terminal integrado e do comando `python flask_app.py`..."

ou

> "Utilizando o PyCharm/VS Code, implementei e executei a aplicação Flask..."

### ✅ É válido para a atividade?

**SIM!** A atividade pede:
1. ✅ Implementar Flask → OK (código é o mesmo)
2. ✅ Servir a API → OK (VS Code faz isso perfeitamente)
3. ✅ Implementar FastAPI → OK (código é o mesmo)
4. ✅ Servir com Uvicorn → OK (comando é o mesmo)
5. ✅ Testar no Postman → OK (independente da IDE)

**A IDE é apenas a ferramenta, o importante é o código e os testes!** 🎯

---

## 🚨 Problemas Comuns no VS Code

### "Python não encontrado"
**Solução**:
1. Instale Python: https://www.python.org/downloads/
2. Reinicie o VS Code
3. Selecione o interpretador: Ctrl+Shift+P → "Python: Select Interpreter"

### "'pip' não é reconhecido"
**Solução**:
```powershell
python -m pip install -r requirements.txt
```

### "uvicorn: command not found"
**Solução**:
```powershell
python -m pip install uvicorn[standard]
# Depois:
python -m uvicorn fastapi_app:app --reload --port 8000
```

### Porta já em uso
**Solução**:
- Flask: Use porta 5001 → Edite `port=5001` em `flask_app.py`
- FastAPI: Use porta 8001 → `uvicorn fastapi_app:app --reload --port 8001`

---

## ✅ Checklist VS Code

- [ ] Python instalado
- [ ] Extensão Python do VS Code instalada
- [ ] Dependências instaladas: `pip install -r requirements.txt`
- [ ] Flask executa: `python flask_app.py`
- [ ] FastAPI executa: `uvicorn fastapi_app:app --reload --port 8000`
- [ ] Postman instalado para testes
- [ ] Collection importada no Postman

---

**Você está 100% pronto para fazer a atividade no VS Code! 🎉**

Qualquer dúvida, consulte este guia ou os outros arquivos de documentação.
