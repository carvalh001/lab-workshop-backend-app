"""
Script de Exemplo - Testes Automatizados da API

Este script demonstra como fazer testes automatizados da API
usando a biblioteca requests do Python.

Para executar:
1. Certifique-se de que a API está rodando (uvicorn app.main:app --reload)
2. Instale requests: pip install requests
3. Execute: python exemplo_teste.py
"""

import requests
import json
from datetime import datetime

# Configuração
BASE_URL = "http://localhost:8000"
HEADERS = {"Content-Type": "application/json"}


def print_section(title):
    """Imprime um separador visual."""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)


def print_response(response):
    """Imprime resposta formatada."""
    print(f"Status: {response.status_code}")
    try:
        print(f"Resposta: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except:
        print(f"Resposta: {response.text}")


# =============================================================================
# TESTE 1: HEALTH CHECK
# =============================================================================
print_section("TESTE 1: Health Check")
response = requests.get(f"{BASE_URL}/health")
print_response(response)
assert response.status_code == 200, "Health check falhou!"
print("✅ Health check OK!")


# =============================================================================
# TESTE 2: REGISTRAR NOVO USUÁRIO
# =============================================================================
print_section("TESTE 2: Registrar Novo Usuário")

timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
novo_usuario = {
    "nome": "Teste Automatizado",
    "email": f"teste.{timestamp}@exemplo.com",
    "senha": "senha123"
}

response = requests.post(
    f"{BASE_URL}/auth/register",
    headers=HEADERS,
    json=novo_usuario
)
print_response(response)

if response.status_code == 201:
    print("✅ Usuário registrado com sucesso!")
    user_data = response.json()
    user_id = user_data["usuario"]["id"]
    token = user_data["token"]
    print(f"ID do usuário: {user_id}")
    print(f"Token: {token}")
else:
    print("❌ Falha ao registrar usuário!")
    exit(1)


# =============================================================================
# TESTE 3: LOGIN
# =============================================================================
print_section("TESTE 3: Fazer Login")

login_data = {
    "email": novo_usuario["email"],
    "senha": novo_usuario["senha"]
}

response = requests.post(
    f"{BASE_URL}/auth/login",
    headers=HEADERS,
    json=login_data
)
print_response(response)
assert response.status_code == 200, "Login falhou!"
print("✅ Login bem-sucedido!")


# =============================================================================
# TESTE 4: BUSCAR USUÁRIO
# =============================================================================
print_section("TESTE 4: Buscar Usuário por ID")

response = requests.get(f"{BASE_URL}/usuarios/{user_id}")
print_response(response)
assert response.status_code == 200, "Busca de usuário falhou!"

usuario = response.json()
assert usuario["nome"] == novo_usuario["nome"], "Nome não corresponde!"
assert usuario["email"] == novo_usuario["email"], "Email não corresponde!"
assert usuario["saldo"] == 0.0, "Saldo inicial deveria ser 0!"
print("✅ Usuário encontrado corretamente!")


# =============================================================================
# TESTE 5: CRIAR RECARGA
# =============================================================================
print_section("TESTE 5: Criar Recarga")

recarga_data = {
    "usuario_id": user_id,
    "valor": 500.00
}

response = requests.post(
    f"{BASE_URL}/recargas/",
    headers=HEADERS,
    json=recarga_data
)
print_response(response)
assert response.status_code == 201, "Criação de recarga falhou!"

recarga = response.json()
assert recarga["valor"] == 500.00, "Valor da recarga não corresponde!"
print("✅ Recarga criada com sucesso!")


# =============================================================================
# TESTE 6: VERIFICAR SALDO ATUALIZADO
# =============================================================================
print_section("TESTE 6: Verificar Saldo Após Recarga")

response = requests.get(f"{BASE_URL}/usuarios/{user_id}")
usuario = response.json()
print(f"Saldo atual: R$ {usuario['saldo']:.2f}")
assert usuario["saldo"] == 500.00, "Saldo não foi atualizado corretamente!"
print("✅ Saldo atualizado corretamente!")


# =============================================================================
# TESTE 7: CRIAR COMPRA
# =============================================================================
print_section("TESTE 7: Criar Compra")

compra_data = {
    "usuario_id": user_id,
    "descricao": "Produto de teste automatizado",
    "valor": 150.00
}

response = requests.post(
    f"{BASE_URL}/compras/",
    headers=HEADERS,
    json=compra_data
)
print_response(response)
assert response.status_code == 201, "Criação de compra falhou!"

compra = response.json()
assert compra["valor"] == 150.00, "Valor da compra não corresponde!"
print("✅ Compra criada com sucesso!")


# =============================================================================
# TESTE 8: VERIFICAR SALDO APÓS COMPRA
# =============================================================================
print_section("TESTE 8: Verificar Saldo Após Compra")

response = requests.get(f"{BASE_URL}/usuarios/{user_id}")
usuario = response.json()
saldo_esperado = 500.00 - 150.00  # recarga - compra
print(f"Saldo atual: R$ {usuario['saldo']:.2f}")
print(f"Saldo esperado: R$ {saldo_esperado:.2f}")
assert usuario["saldo"] == saldo_esperado, "Saldo não foi debitado corretamente!"
print("✅ Saldo debitado corretamente!")


# =============================================================================
# TESTE 9: TENTAR COMPRA SEM SALDO
# =============================================================================
print_section("TESTE 9: Tentar Compra Sem Saldo Suficiente")

compra_invalida = {
    "usuario_id": user_id,
    "descricao": "Compra que deve falhar",
    "valor": 1000.00  # Mais do que o saldo disponível
}

response = requests.post(
    f"{BASE_URL}/compras/",
    headers=HEADERS,
    json=compra_invalida
)
print_response(response)
assert response.status_code == 400, "Deveria retornar erro 400!"
assert "Saldo insuficiente" in response.json()["detail"], "Mensagem de erro incorreta!"
print("✅ Validação de saldo funcionando corretamente!")


# =============================================================================
# TESTE 10: CONSULTAR EXTRATO
# =============================================================================
print_section("TESTE 10: Consultar Extrato")

response = requests.get(f"{BASE_URL}/extrato/{user_id}")
print_response(response)
assert response.status_code == 200, "Consulta de extrato falhou!"

extrato = response.json()
assert extrato["usuario_id"] == user_id, "ID do usuário não corresponde!"
assert extrato["total_recargas"] == 500.00, "Total de recargas incorreto!"
assert extrato["total_compras"] == 150.00, "Total de compras incorreto!"
assert extrato["saldo_atual"] == 350.00, "Saldo atual incorreto!"
assert len(extrato["historico"]) == 2, "Histórico deveria ter 2 transações!"

print("✅ Extrato consultado com sucesso!")


# =============================================================================
# TESTE 11: LISTAR RECARGAS DO USUÁRIO
# =============================================================================
print_section("TESTE 11: Listar Recargas do Usuário")

response = requests.get(f"{BASE_URL}/recargas/usuario/{user_id}")
print_response(response)
assert response.status_code == 200, "Listagem de recargas falhou!"

recargas = response.json()
assert len(recargas) == 1, "Deveria ter 1 recarga!"
assert recargas[0]["valor"] == 500.00, "Valor da recarga incorreto!"
print("✅ Recargas listadas corretamente!")


# =============================================================================
# TESTE 12: LISTAR COMPRAS DO USUÁRIO
# =============================================================================
print_section("TESTE 12: Listar Compras do Usuário")

response = requests.get(f"{BASE_URL}/compras/usuario/{user_id}")
print_response(response)
assert response.status_code == 200, "Listagem de compras falhou!"

compras = response.json()
assert len(compras) == 1, "Deveria ter 1 compra!"
assert compras[0]["valor"] == 150.00, "Valor da compra incorreto!"
print("✅ Compras listadas corretamente!")


# =============================================================================
# TESTE 13: ATUALIZAR USUÁRIO
# =============================================================================
print_section("TESTE 13: Atualizar Dados do Usuário")

update_data = {
    "nome": "Teste Automatizado - Atualizado"
}

response = requests.put(
    f"{BASE_URL}/usuarios/{user_id}",
    headers=HEADERS,
    json=update_data
)
print_response(response)
assert response.status_code == 200, "Atualização de usuário falhou!"

usuario = response.json()
assert usuario["nome"] == "Teste Automatizado - Atualizado", "Nome não foi atualizado!"
print("✅ Usuário atualizado com sucesso!")


# =============================================================================
# TESTE 14: LISTAR TODOS OS USUÁRIOS
# =============================================================================
print_section("TESTE 14: Listar Todos os Usuários")

response = requests.get(f"{BASE_URL}/usuarios/")
print_response(response)
assert response.status_code == 200, "Listagem de usuários falhou!"

usuarios = response.json()
assert len(usuarios) > 0, "Deveria ter pelo menos 1 usuário!"
print(f"✅ Total de usuários: {len(usuarios)}")


# =============================================================================
# TESTE 15: DELETAR USUÁRIO
# =============================================================================
print_section("TESTE 15: Deletar Usuário")

response = requests.delete(f"{BASE_URL}/usuarios/{user_id}")
print_response(response)
assert response.status_code == 200, "Deleção de usuário falhou!"
print("✅ Usuário deletado com sucesso!")


# =============================================================================
# TESTE 16: VERIFICAR SE USUÁRIO FOI DELETADO
# =============================================================================
print_section("TESTE 16: Verificar que Usuário Não Existe Mais")

response = requests.get(f"{BASE_URL}/usuarios/{user_id}")
print_response(response)
assert response.status_code == 404, "Deveria retornar erro 404!"
print("✅ Usuário realmente foi deletado!")


# =============================================================================
# RESUMO FINAL
# =============================================================================
print_section("RESUMO DOS TESTES")
print("""
✅ Todos os 16 testes passaram com sucesso!

Testes executados:
1.  Health Check
2.  Registrar Novo Usuário
3.  Fazer Login
4.  Buscar Usuário por ID
5.  Criar Recarga
6.  Verificar Saldo Após Recarga
7.  Criar Compra
8.  Verificar Saldo Após Compra
9.  Tentar Compra Sem Saldo (validação)
10. Consultar Extrato
11. Listar Recargas do Usuário
12. Listar Compras do Usuário
13. Atualizar Dados do Usuário
14. Listar Todos os Usuários
15. Deletar Usuário
16. Verificar que Usuário Não Existe Mais

🎉 A API está funcionando perfeitamente!
""")
print("=" * 60)

