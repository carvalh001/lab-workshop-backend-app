# 🎓 API Financeira Didática - FastAPI

Aplicação educacional completa desenvolvida com **FastAPI** e **SQLite** para demonstrar conceitos fundamentais de APIs REST, CRUD, autenticação e consultas SQL com JOIN.

Ideal para **workshops**, **treinamentos** e aprendizado de **automação de testes** com analistas júnior.

---

## 📋 Características

✅ **CRUD Completo** - Create, Read, Update, Delete de usuários  
✅ **Autenticação Fake** - Sistema didático de login/registro com tokens  
✅ **Transações Financeiras** - Recargas (crédito) e Compras (débito)  
✅ **Consultas JOIN** - Extrato consolidado de múltiplas tabelas  
✅ **Validação Pydantic** - Validação automática de dados  
✅ **SQLite Local** - Banco de dados sem configuração  
✅ **Documentação Automática** - Swagger UI e ReDoc  
✅ **Código Didático** - Comentários e docstrings em português  

---

## 🗂️ Estrutura do Projeto

```
├── app/
│   ├── __init__.py
│   ├── main.py              # Ponto de entrada da aplicação
│   ├── database.py          # Configuração SQLite + SQLAlchemy
│   ├── models.py            # Modelos das tabelas
│   ├── schemas.py           # Schemas Pydantic para validação
│   ├── crud.py              # Funções CRUD reutilizáveis
│   ├── auth.py              # Autenticação fake (didática)
│   └── routers/
│       ├── __init__.py
│       ├── usuarios.py      # CRUD de usuários
│       ├── recargas.py      # Operações de recarga
│       ├── compras.py       # Operações de compra
│       └── extrato.py       # Consultas com JOIN
├── requirements.txt         # Dependências do projeto
├── README.md                # Este arquivo
├── QUERIES.md               # Queries SQL úteis
└── CURLS.md                 # Exemplos de cURL para testes
```

---

## 🚀 Como Executar

### 1. Pré-requisitos

- Python 3.12 ou superior
- pip (gerenciador de pacotes Python)

### 2. Instalação

#### Passo 1: Navegue até a pasta do projeto
```bash
cd c:\Repos\AssertConsulting\Auditeste\Treinamentos\Ailos
```

#### Passo 2: Crie o ambiente virtual
```bash
python -m venv venv
```

Este comando cria uma pasta `venv/` com um ambiente Python isolado.

#### Passo 3: Ative o ambiente virtual

**Windows (PowerShell):**
```powershell
venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

💡 **Dica:** Após ativar, você verá `(venv)` no início da linha do terminal.

#### Passo 4: Instale as dependências
```bash
pip install -r requirements.txt
```

#### ⚠️ Problemas com PowerShell?

Se receber erro ao ativar o venv no PowerShell:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
Depois tente ativar novamente.

#### 💡 Por que usar ambiente virtual?

- ✅ Isola dependências do projeto
- ✅ Evita conflitos com outros projetos Python
- ✅ Facilita reprodução do ambiente
- ✅ Não "polui" Python global do sistema

#### 🔄 Como desativar o venv

Quando terminar de trabalhar:
```bash
deactivate
```

### 3. Executar a aplicação

```bash
uvicorn app.main:app --reload
```

A API estará disponível em: **http://localhost:8000**

### 4. Acessar documentação interativa

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 📊 Banco de Dados

### Tabelas

#### `usuarios`
| Campo | Tipo | Descrição |
|-------|------|-----------|
| id | INTEGER | Identificador único (PK) |
| nome | TEXT | Nome completo |
| email | TEXT | E-mail único |
| senha | TEXT | Senha (texto simples - apenas didático!) |
| saldo | REAL | Saldo atual |
| criado_em | DATETIME | Data de criação |

#### `recargas`
| Campo | Tipo | Descrição |
|-------|------|-----------|
| id | INTEGER | Identificador único (PK) |
| usuario_id | INTEGER | FK → usuarios.id |
| valor | REAL | Valor creditado |
| data | DATETIME | Data da operação |

#### `compras`
| Campo | Tipo | Descrição |
|-------|------|-----------|
| id | INTEGER | Identificador único (PK) |
| usuario_id | INTEGER | FK → usuarios.id |
| descricao | TEXT | Descrição da compra |
| valor | REAL | Valor debitado |
| data | DATETIME | Data da operação |

#### `transacoes_view` (VIEW)
View SQL que combina dados de usuários, recargas e compras para análises.

---

## 🔑 Endpoints Principais

### Autenticação
- `POST /auth/register` - Registrar novo usuário
- `POST /auth/login` - Fazer login
- `GET /auth/verificar-token` - Validar token

### Usuários (CRUD)
- `GET /usuarios/` - Listar usuários
- `GET /usuarios/{id}` - Buscar por ID
- `PUT /usuarios/{id}` - Atualizar usuário
- `DELETE /usuarios/{id}` - Deletar usuário

### Recargas
- `POST /recargas/` - Criar recarga
- `GET /recargas/` - Listar todas
- `GET /recargas/usuario/{id}` - Listar por usuário

### Compras
- `POST /compras/` - Criar compra
- `GET /compras/` - Listar todas
- `GET /compras/usuario/{id}` - Listar por usuário

### Extrato
- `GET /extrato/{usuario_id}` - Extrato completo com JOIN

---

## 🧪 Testando a API

### Opção 1: Swagger UI (Recomendado para iniciantes)
1. Acesse http://localhost:8000/docs
2. Explore os endpoints interativamente
3. Execute testes diretamente no navegador

### Opção 2: Postman
Importe os exemplos do arquivo `CURLS.md` ou use as collections.

### Opção 3: cURL
Veja exemplos completos no arquivo `CURLS.md`.

---

## 📚 Fluxo de Uso Típico

```bash
# 1. Registrar um novo usuário
POST /auth/register
{
  "nome": "Teste Usuario",
  "email": "teste@exemplo.com",
  "senha": "senha123"
}

# 2. Fazer login
POST /auth/login
{
  "email": "teste@exemplo.com",
  "senha": "senha123"
}

# 3. Fazer uma recarga
POST /recargas/
{
  "usuario_id": 1,
  "valor": 100.00
}

# 4. Fazer uma compra
POST /compras/
{
  "usuario_id": 1,
  "descricao": "Livro de Python",
  "valor": 45.90
}

# 5. Consultar extrato
GET /extrato/1
```

---

## 🗃️ Dados de Exemplo

A aplicação cria **automaticamente 5 usuários de exemplo** na primeira execução:

| ID | Nome | E-mail | Senha | Saldo Inicial |
|----|------|--------|-------|---------------|
| 1 | João Silva | joao.silva@exemplo.com | senha123 | R$ 100,00 |
| 2 | Maria Santos | maria.santos@exemplo.com | senha123 | R$ 250,50 |
| 3 | Pedro Oliveira | pedro.oliveira@exemplo.com | senha123 | R$ 50,00 |
| 4 | Ana Costa | ana.costa@exemplo.com | senha123 | R$ 0,00 |
| 5 | Carlos Pereira | carlos.pereira@exemplo.com | senha123 | R$ 500,00 |

---

## 🔍 Consultas SQL Avançadas

Veja o arquivo **`QUERIES.md`** para exemplos de queries SQL úteis:
- Consultas básicas com WHERE e ORDER BY
- JOINs entre múltiplas tabelas
- Agregações (SUM, AVG, COUNT)
- Rankings e análises
- Uso da VIEW criada

---

## ⚠️ Avisos Importantes

### 🔐 Segurança (Apenas Didático!)

Esta aplicação foi projetada para **fins educacionais**. NÃO use em produção sem:

- ✋ **Hash de senhas** (usar bcrypt, passlib)
- ✋ **Autenticação real** (OAuth2, JWT tokens reais)
- ✋ **Validação de entrada** robusta
- ✋ **Proteção contra SQL Injection** (SQLAlchemy já protege)
- ✋ **HTTPS** em produção
- ✋ **Variáveis de ambiente** para configurações sensíveis

---

## 📖 Objetivos Didáticos

Os analistas aprenderão a:

1. ✅ **Testar APIs REST** com diferentes métodos HTTP
2. ✅ **Validar respostas** JSON e códigos de status
3. ✅ **Manipular dados** via endpoints CRUD
4. ✅ **Entender transações** financeiras
5. ✅ **Explorar relações** entre tabelas (JOIN)
6. ✅ **Trabalhar com Postman** e ferramentas de teste
7. ✅ **Analisar logs** e debugging

---

## 🛠️ Tecnologias Utilizadas

- **[FastAPI](https://fastapi.tiangolo.com/)** - Framework web moderno e rápido
- **[SQLAlchemy](https://www.sqlalchemy.org/)** - ORM para Python
- **[Pydantic](https://pydantic-docs.helpmanual.io/)** - Validação de dados
- **[Uvicorn](https://www.uvicorn.org/)** - Servidor ASGI
- **SQLite** - Banco de dados embutido

---

## 📝 Licença

Este projeto é de uso educacional livre.

---

## 👨‍💻 Autor

**Treinamento Ailos**  
Desenvolvido para workshops de QA, integração e automação de testes.

---

## 🤝 Contribuições

Sugestões e melhorias são bem-vindas! Este é um projeto didático em constante evolução.

---

## 📞 Suporte

Para dúvidas sobre a aplicação:
1. Consulte a documentação automática em `/docs`
2. Veja os exemplos em `CURLS.md` e `QUERIES.md`
3. Explore o código-fonte comentado

---

**Bom aprendizado! 🚀**

