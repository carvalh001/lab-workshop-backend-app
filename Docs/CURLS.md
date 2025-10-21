# 🚀 Exemplos de cURL - API Financeira

Este documento contém exemplos práticos de **cURL** para testar todos os endpoints da API.  
Perfeito para importar no **Postman** ou executar diretamente no terminal.

---

## 📋 Informações Importantes

- **Base URL**: `http://localhost:8000`
- **Formato**: JSON
- **Headers padrão**: `Content-Type: application/json`

---

## 🔐 1. Autenticação

### 1.1 Registrar Novo Usuário

```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Teste Usuario",
    "email": "teste@exemplo.com",
    "senha": "senha123"
  }'
```

**Resposta esperada (201 Created):**
```json
{
  "token": "dGVzdGVAZXhlbXBsby5jb20=",
  "tipo": "Bearer",
  "usuario": {
    "nome": "Teste Usuario",
    "email": "teste@exemplo.com",
    "id": 6,
    "saldo": 0.0,
    "criado_em": "2024-01-15T10:30:00"
  }
}
```

---

### 1.2 Fazer Login

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "joao.silva@exemplo.com",
    "senha": "senha123"
  }'
```

**Resposta esperada (200 OK):**
```json
{
  "token": "am9hby5zaWx2YUBleGVtcGxvLmNvbQ==",
  "tipo": "Bearer",
  "usuario": {
    "nome": "João Silva",
    "email": "joao.silva@exemplo.com",
    "id": 1,
    "saldo": 100.0,
    "criado_em": "2024-01-01T08:00:00"
  }
}
```

---

### 1.3 Verificar Token

```bash
curl -X GET "http://localhost:8000/auth/verificar-token?token=am9hby5zaWx2YUBleGVtcGxvLmNvbQ==" \
  -H "accept: application/json"
```

**Resposta esperada (200 OK):**
```json
{
  "mensagem": "Token válido",
  "email": "joao.silva@exemplo.com"
}
```

---

## 👥 2. Usuários (CRUD)

### 2.1 Listar Todos os Usuários

```bash
curl -X GET "http://localhost:8000/usuarios/" \
  -H "accept: application/json"
```

**Com paginação:**
```bash
curl -X GET "http://localhost:8000/usuarios/?skip=0&limit=10" \
  -H "accept: application/json"
```

---

### 2.2 Buscar Usuário por ID

```bash
curl -X GET "http://localhost:8000/usuarios/1" \
  -H "accept: application/json"
```

**Resposta esperada (200 OK):**
```json
{
  "nome": "João Silva",
  "email": "joao.silva@exemplo.com",
  "id": 1,
  "saldo": 100.0,
  "criado_em": "2024-01-01T08:00:00"
}
```

---

### 2.3 Atualizar Usuário

**Atualizar apenas o nome:**
```bash
curl -X PUT "http://localhost:8000/usuarios/1" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "João da Silva Atualizado"
  }'
```

**Atualizar nome e email:**
```bash
curl -X PUT "http://localhost:8000/usuarios/1" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "João da Silva",
    "email": "joao.silva.novo@exemplo.com"
  }'
```

**Atualizar senha:**
```bash
curl -X PUT "http://localhost:8000/usuarios/1" \
  -H "Content-Type: application/json" \
  -d '{
    "senha": "novasenha456"
  }'
```

---

### 2.4 Deletar Usuário

```bash
curl -X DELETE "http://localhost:8000/usuarios/6" \
  -H "accept: application/json"
```

**Resposta esperada (200 OK):**
```json
{
  "mensagem": "Usuário 6 deletado com sucesso",
  "detalhes": {
    "usuario_id": 6
  }
}
```

---

## 💰 3. Recargas

### 3.1 Criar Recarga

```bash
curl -X POST "http://localhost:8000/recargas/" \
  -H "Content-Type: application/json" \
  -d '{
    "usuario_id": 1,
    "valor": 150.00
  }'
```

**Resposta esperada (201 Created):**
```json
{
  "valor": 150.0,
  "id": 6,
  "usuario_id": 1,
  "data": "2024-01-15T14:30:00"
}
```

---

### 3.2 Listar Todas as Recargas

```bash
curl -X GET "http://localhost:8000/recargas/" \
  -H "accept: application/json"
```

**Com paginação:**
```bash
curl -X GET "http://localhost:8000/recargas/?skip=0&limit=10" \
  -H "accept: application/json"
```

---

### 3.3 Listar Recargas por Usuário (Query Param)

```bash
curl -X GET "http://localhost:8000/recargas/?usuario_id=1" \
  -H "accept: application/json"
```

---

### 3.4 Listar Recargas por Usuário (Path Param)

```bash
curl -X GET "http://localhost:8000/recargas/usuario/1" \
  -H "accept: application/json"
```

---

## 🛒 4. Compras

### 4.1 Criar Compra

```bash
curl -X POST "http://localhost:8000/compras/" \
  -H "Content-Type: application/json" \
  -d '{
    "usuario_id": 1,
    "descricao": "Livro de Python",
    "valor": 45.90
  }'
```

**Resposta esperada (201 Created):**
```json
{
  "descricao": "Livro de Python",
  "valor": 45.9,
  "id": 3,
  "usuario_id": 1,
  "data": "2024-01-15T15:00:00"
}
```

---

### 4.2 Criar Compra (Erro - Saldo Insuficiente)

```bash
curl -X POST "http://localhost:8000/compras/" \
  -H "Content-Type: application/json" \
  -d '{
    "usuario_id": 4,
    "descricao": "Produto caro",
    "valor": 1000.00
  }'
```

**Resposta esperada (400 Bad Request):**
```json
{
  "detail": "Saldo insuficiente. Saldo atual: R$ 0.00"
}
```

---

### 4.3 Listar Todas as Compras

```bash
curl -X GET "http://localhost:8000/compras/" \
  -H "accept: application/json"
```

**Com paginação:**
```bash
curl -X GET "http://localhost:8000/compras/?skip=0&limit=10" \
  -H "accept: application/json"
```

---

### 4.4 Listar Compras por Usuário (Query Param)

```bash
curl -X GET "http://localhost:8000/compras/?usuario_id=2" \
  -H "accept: application/json"
```

---

### 4.5 Listar Compras por Usuário (Path Param)

```bash
curl -X GET "http://localhost:8000/compras/usuario/2" \
  -H "accept: application/json"
```

---

## 📊 5. Extrato

### 5.1 Buscar Extrato Completo de Usuário

```bash
curl -X GET "http://localhost:8000/extrato/1" \
  -H "accept: application/json"
```

**Resposta esperada (200 OK):**
```json
{
  "usuario_id": 1,
  "nome": "João Silva",
  "email": "joao.silva@exemplo.com",
  "saldo_atual": 204.10,
  "total_recargas": 250.00,
  "total_compras": 45.90,
  "historico": [
    {
      "tipo": "compra",
      "descricao": "Livro de Python",
      "valor": 45.90,
      "data": "2024-01-15T15:00:00"
    },
    {
      "tipo": "recarga",
      "descricao": "Recarga de saldo",
      "valor": 150.00,
      "data": "2024-01-15T14:30:00"
    },
    {
      "tipo": "recarga",
      "descricao": "Recarga de saldo",
      "valor": 100.00,
      "data": "2024-01-01T08:00:00"
    }
  ]
}
```

---

### 5.2 Buscar Extrato (Erro - Usuário Não Encontrado)

```bash
curl -X GET "http://localhost:8000/extrato/999" \
  -H "accept: application/json"
```

**Resposta esperada (404 Not Found):**
```json
{
  "detail": "Usuário com ID 999 não encontrado"
}
```

---

## 🏠 6. Endpoints Informativos

### 6.1 Root (Informações da API)

```bash
curl -X GET "http://localhost:8000/" \
  -H "accept: application/json"
```

---

### 6.2 Health Check

```bash
curl -X GET "http://localhost:8000/health" \
  -H "accept: application/json"
```

**Resposta esperada (200 OK):**
```json
{
  "status": "ok",
  "mensagem": "API está funcionando!"
}
```

---

## 🔄 7. Fluxo Completo de Teste

### Script Completo (Copie e Execute)

```bash
#!/bin/bash

BASE_URL="http://localhost:8000"

echo "=== 1. Registrando novo usuário ==="
REGISTER_RESPONSE=$(curl -s -X POST "$BASE_URL/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Fluxo Teste",
    "email": "fluxo.teste@exemplo.com",
    "senha": "senha123"
  }')
echo $REGISTER_RESPONSE | jq '.'

# Extrair ID do usuário (requer jq instalado)
USER_ID=$(echo $REGISTER_RESPONSE | jq -r '.usuario.id')
echo "ID do usuário criado: $USER_ID"

echo -e "\n=== 2. Fazendo login ==="
curl -s -X POST "$BASE_URL/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "fluxo.teste@exemplo.com",
    "senha": "senha123"
  }' | jq '.'

echo -e "\n=== 3. Criando recarga de R$ 200 ==="
curl -s -X POST "$BASE_URL/recargas/" \
  -H "Content-Type: application/json" \
  -d "{
    \"usuario_id\": $USER_ID,
    \"valor\": 200.00
  }" | jq '.'

echo -e "\n=== 4. Fazendo compra de R$ 75 ==="
curl -s -X POST "$BASE_URL/compras/" \
  -H "Content-Type: application/json" \
  -d "{
    \"usuario_id\": $USER_ID,
    \"descricao\": \"Produto de teste\",
    \"valor\": 75.00
  }" | jq '.'

echo -e "\n=== 5. Consultando extrato ==="
curl -s -X GET "$BASE_URL/extrato/$USER_ID" \
  -H "accept: application/json" | jq '.'

echo -e "\n=== 6. Verificando dados do usuário ==="
curl -s -X GET "$BASE_URL/usuarios/$USER_ID" \
  -H "accept: application/json" | jq '.'

echo -e "\n✅ Fluxo completo executado!"
```

**Para executar:**
```bash
chmod +x fluxo_teste.sh
./fluxo_teste.sh
```

---

## 📦 8. Collection Postman

### Importar no Postman

1. Abra o Postman
2. Click em "Import"
3. Cole os cURLs acima ou use o formato JSON abaixo

### Exemplo de Collection JSON (criar arquivo `postman_collection.json`)

```json
{
  "info": {
    "name": "API Financeira Didática",
    "description": "Collection completa da API",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "Autenticação",
      "item": [
        {
          "name": "Registrar",
          "request": {
            "method": "POST",
            "header": [{"key": "Content-Type", "value": "application/json"}],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"nome\": \"Teste Usuario\",\n  \"email\": \"teste@exemplo.com\",\n  \"senha\": \"senha123\"\n}"
            },
            "url": {
              "raw": "http://localhost:8000/auth/register",
              "host": ["localhost"],
              "port": "8000",
              "path": ["auth", "register"]
            }
          }
        },
        {
          "name": "Login",
          "request": {
            "method": "POST",
            "header": [{"key": "Content-Type", "value": "application/json"}],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"email\": \"joao.silva@exemplo.com\",\n  \"senha\": \"senha123\"\n}"
            },
            "url": {
              "raw": "http://localhost:8000/auth/login",
              "host": ["localhost"],
              "port": "8000",
              "path": ["auth", "login"]
            }
          }
        }
      ]
    }
  ]
}
```

---

## 🧪 9. Casos de Teste Importantes

### 9.1 Validações de Entrada

**Email inválido:**
```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Teste",
    "email": "email-invalido",
    "senha": "senha123"
  }'
```

**Valor negativo (deve falhar):**
```bash
curl -X POST "http://localhost:8000/recargas/" \
  -H "Content-Type: application/json" \
  -d '{
    "usuario_id": 1,
    "valor": -50.00
  }'
```

---

### 9.2 Email Duplicado

```bash
# Primeiro registro (sucesso)
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Usuario 1",
    "email": "duplicado@exemplo.com",
    "senha": "senha123"
  }'

# Segundo registro (deve falhar - 400)
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Usuario 2",
    "email": "duplicado@exemplo.com",
    "senha": "outrasenha"
  }'
```

---

### 9.3 Credenciais Inválidas

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "joao.silva@exemplo.com",
    "senha": "senhaerrada"
  }'
```

**Resposta esperada (401 Unauthorized):**
```json
{
  "detail": "E-mail ou senha incorretos"
}
```

---

## 💡 10. Dicas para Postman

### Variáveis de Ambiente

Crie um environment no Postman com:

```json
{
  "base_url": "http://localhost:8000",
  "user_id": "",
  "token": ""
}
```

Use nos requests: `{{base_url}}/usuarios/{{user_id}}`

---

### Scripts de Teste (Tests Tab)

**Após login, salvar token:**
```javascript
var jsonData = pm.response.json();
pm.environment.set("token", jsonData.token);
pm.environment.set("user_id", jsonData.usuario.id);
```

**Verificar status code:**
```javascript
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});
```

**Verificar schema:**
```javascript
pm.test("Response has correct structure", function () {
    var jsonData = pm.response.json();
    pm.expect(jsonData).to.have.property('nome');
    pm.expect(jsonData).to.have.property('email');
    pm.expect(jsonData).to.have.property('saldo');
});
```

---

## 📱 11. Testando via PowerShell (Windows)

```powershell
# Registrar usuário
Invoke-RestMethod -Uri "http://localhost:8000/auth/register" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"nome":"Teste","email":"teste@exemplo.com","senha":"senha123"}'

# Login
$response = Invoke-RestMethod -Uri "http://localhost:8000/auth/login" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"email":"joao.silva@exemplo.com","senha":"senha123"}'

$userId = $response.usuario.id
Write-Host "User ID: $userId"

# Buscar usuário
Invoke-RestMethod -Uri "http://localhost:8000/usuarios/$userId" -Method Get
```

---

## 🎯 12. Checklist de Testes

- [ ] Registrar novo usuário
- [ ] Login com credenciais válidas
- [ ] Login com credenciais inválidas (deve falhar)
- [ ] Listar todos os usuários
- [ ] Buscar usuário por ID
- [ ] Atualizar dados do usuário
- [ ] Criar recarga
- [ ] Criar compra com saldo suficiente
- [ ] Criar compra sem saldo (deve falhar)
- [ ] Consultar extrato
- [ ] Deletar usuário
- [ ] Tentar acessar usuário deletado (deve falhar)

---

**✨ Dica Final:** Use o Swagger UI em `http://localhost:8000/docs` para testar interativamente antes de criar scripts!

