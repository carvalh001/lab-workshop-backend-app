# 🔍 Queries SQL Úteis - API Financeira

Este documento contém queries SQL que podem ser executadas diretamente no banco de dados SQLite (`financeiro.db`) para análises, relatórios e aprendizado.

---

## 📌 Como Executar as Queries

### Opção 1: SQLite CLI
```bash
sqlite3 financeiro.db
```

### Opção 2: DB Browser for SQLite
Baixe em: https://sqlitebrowser.org/

### Opção 3: Python
```python
import sqlite3
conn = sqlite3.connect('financeiro.db')
cursor = conn.cursor()
cursor.execute("SELECT * FROM usuarios")
print(cursor.fetchall())
```

---

## 1️⃣ Consultas Básicas

### 1.1 Listar todos os usuários
```sql
SELECT * FROM usuarios;
```

### 1.2 Listar usuários ordenados por saldo (maior para menor)
```sql
SELECT 
    id,
    nome,
    email,
    saldo,
    criado_em
FROM usuarios
ORDER BY saldo DESC;
```

### 1.3 Buscar usuários com saldo acima de R$ 100
```sql
SELECT 
    nome,
    email,
    saldo
FROM usuarios
WHERE saldo > 100.00
ORDER BY saldo DESC;
```

### 1.4 Buscar usuários criados nos últimos 7 dias
```sql
SELECT 
    nome,
    email,
    criado_em
FROM usuarios
WHERE criado_em >= datetime('now', '-7 days')
ORDER BY criado_em DESC;
```

### 1.5 Contar total de usuários cadastrados
```sql
SELECT COUNT(*) AS total_usuarios FROM usuarios;
```

---

## 2️⃣ Consultas de Recargas

### 2.1 Listar todas as recargas
```sql
SELECT * FROM recargas ORDER BY data DESC;
```

### 2.2 Listar recargas com dados do usuário (INNER JOIN)
```sql
SELECT 
    r.id AS recarga_id,
    r.valor,
    r.data,
    u.nome AS usuario_nome,
    u.email AS usuario_email
FROM recargas r
INNER JOIN usuarios u ON r.usuario_id = u.id
ORDER BY r.data DESC;
```

### 2.3 Total de recargas por usuário
```sql
SELECT 
    u.nome,
    u.email,
    COUNT(r.id) AS quantidade_recargas,
    SUM(r.valor) AS total_recarregado
FROM usuarios u
LEFT JOIN recargas r ON u.id = r.usuario_id
GROUP BY u.id, u.nome, u.email
ORDER BY total_recarregado DESC;
```

### 2.4 Maior recarga registrada
```sql
SELECT 
    r.valor,
    r.data,
    u.nome AS usuario
FROM recargas r
INNER JOIN usuarios u ON r.usuario_id = u.id
ORDER BY r.valor DESC
LIMIT 1;
```

### 2.5 Média de valor das recargas
```sql
SELECT 
    AVG(valor) AS media_recargas,
    MIN(valor) AS menor_recarga,
    MAX(valor) AS maior_recarga,
    SUM(valor) AS total_recargas
FROM recargas;
```

---

## 3️⃣ Consultas de Compras

### 3.1 Listar todas as compras
```sql
SELECT * FROM compras ORDER BY data DESC;
```

### 3.2 Listar compras com dados do usuário (INNER JOIN)
```sql
SELECT 
    c.id AS compra_id,
    c.descricao,
    c.valor,
    c.data,
    u.nome AS usuario_nome,
    u.email AS usuario_email
FROM compras c
INNER JOIN usuarios u ON c.usuario_id = u.id
ORDER BY c.data DESC;
```

### 3.3 Total de compras por usuário
```sql
SELECT 
    u.nome,
    u.email,
    COUNT(c.id) AS quantidade_compras,
    SUM(c.valor) AS total_gasto
FROM usuarios u
LEFT JOIN compras c ON u.id = c.usuario_id
GROUP BY u.id, u.nome, u.email
ORDER BY total_gasto DESC;
```

### 3.4 Compras acima de R$ 100
```sql
SELECT 
    c.descricao,
    c.valor,
    c.data,
    u.nome AS usuario
FROM compras c
INNER JOIN usuarios u ON c.usuario_id = u.id
WHERE c.valor > 100.00
ORDER BY c.valor DESC;
```

### 3.5 Compras do último mês
```sql
SELECT 
    c.descricao,
    c.valor,
    c.data,
    u.nome AS usuario
FROM compras c
INNER JOIN usuarios u ON c.usuario_id = u.id
WHERE c.data >= datetime('now', '-30 days')
ORDER BY c.data DESC;
```

---

## 4️⃣ Consultas Combinadas (Recargas + Compras)

### 4.1 Extrato completo de um usuário (UNION)
```sql
-- Histórico unificado de recargas e compras
SELECT 
    'RECARGA' AS tipo,
    'Recarga de saldo' AS descricao,
    valor,
    data
FROM recargas
WHERE usuario_id = 1

UNION ALL

SELECT 
    'COMPRA' AS tipo,
    descricao,
    valor,
    data
FROM compras
WHERE usuario_id = 1

ORDER BY data DESC;
```

### 4.2 Balanço completo por usuário
```sql
SELECT 
    u.id,
    u.nome,
    u.email,
    u.saldo AS saldo_atual,
    COALESCE(SUM(r.valor), 0) AS total_recargas,
    COALESCE(SUM(c.valor), 0) AS total_compras,
    COALESCE(SUM(r.valor), 0) - COALESCE(SUM(c.valor), 0) AS saldo_calculado
FROM usuarios u
LEFT JOIN recargas r ON u.id = r.usuario_id
LEFT JOIN compras c ON u.id = c.usuario_id
GROUP BY u.id, u.nome, u.email, u.saldo
ORDER BY u.nome;
```

### 4.3 Usuários com mais transações (recargas + compras)
```sql
SELECT 
    u.nome,
    u.email,
    (SELECT COUNT(*) FROM recargas WHERE usuario_id = u.id) +
    (SELECT COUNT(*) FROM compras WHERE usuario_id = u.id) AS total_transacoes
FROM usuarios u
ORDER BY total_transacoes DESC;
```

---

## 5️⃣ Análises e Rankings

### 5.1 Top 5 usuários com maior saldo
```sql
SELECT 
    nome,
    email,
    saldo
FROM usuarios
ORDER BY saldo DESC
LIMIT 5;
```

### 5.2 Top 5 usuários que mais gastaram
```sql
SELECT 
    u.nome,
    u.email,
    SUM(c.valor) AS total_gasto
FROM usuarios u
INNER JOIN compras c ON u.id = c.usuario_id
GROUP BY u.id, u.nome, u.email
ORDER BY total_gasto DESC
LIMIT 5;
```

### 5.3 Top 5 usuários que mais recarregaram
```sql
SELECT 
    u.nome,
    u.email,
    SUM(r.valor) AS total_recarregado
FROM usuarios u
INNER JOIN recargas r ON u.id = r.usuario_id
GROUP BY u.id, u.nome, u.email
ORDER BY total_recarregado DESC
LIMIT 5;
```

### 5.4 Usuários sem nenhuma transação
```sql
SELECT 
    u.nome,
    u.email,
    u.saldo
FROM usuarios u
LEFT JOIN recargas r ON u.id = r.usuario_id
LEFT JOIN compras c ON u.id = c.usuario_id
WHERE r.id IS NULL AND c.id IS NULL;
```

### 5.5 Usuários com saldo negativo (não deveria acontecer!)
```sql
SELECT 
    nome,
    email,
    saldo
FROM usuarios
WHERE saldo < 0;
```

---

## 6️⃣ Consultas na VIEW `transacoes_view`

### 6.1 Visualizar a VIEW completa
```sql
SELECT * FROM transacoes_view;
```

### 6.2 Transações de um usuário específico
```sql
SELECT 
    usuario_nome,
    recarga_valor,
    compra_descricao,
    compra_valor,
    recarga_data,
    compra_data
FROM transacoes_view
WHERE usuario_id = 1;
```

### 6.3 Todas as recargas via VIEW
```sql
SELECT 
    usuario_nome,
    recarga_valor,
    recarga_data
FROM transacoes_view
WHERE recarga_id IS NOT NULL
ORDER BY recarga_data DESC;
```

### 6.4 Todas as compras via VIEW
```sql
SELECT 
    usuario_nome,
    compra_descricao,
    compra_valor,
    compra_data
FROM transacoes_view
WHERE compra_id IS NOT NULL
ORDER BY compra_data DESC;
```

---

## 7️⃣ Relatórios Gerenciais

### 7.1 Resumo geral do sistema
```sql
SELECT 
    (SELECT COUNT(*) FROM usuarios) AS total_usuarios,
    (SELECT COUNT(*) FROM recargas) AS total_recargas,
    (SELECT COUNT(*) FROM compras) AS total_compras,
    (SELECT SUM(saldo) FROM usuarios) AS saldo_total_sistema,
    (SELECT SUM(valor) FROM recargas) AS volume_recargas,
    (SELECT SUM(valor) FROM compras) AS volume_compras;
```

### 7.2 Atividade por dia (últimos 7 dias)
```sql
SELECT 
    DATE(data) AS dia,
    COUNT(*) AS quantidade,
    SUM(valor) AS total
FROM recargas
WHERE data >= datetime('now', '-7 days')
GROUP BY DATE(data)
ORDER BY dia DESC;
```

### 7.3 Ticket médio de compras por usuário
```sql
SELECT 
    u.nome,
    COUNT(c.id) AS numero_compras,
    AVG(c.valor) AS ticket_medio,
    MIN(c.valor) AS compra_minima,
    MAX(c.valor) AS compra_maxima
FROM usuarios u
INNER JOIN compras c ON u.id = c.usuario_id
GROUP BY u.id, u.nome
HAVING COUNT(c.id) > 0
ORDER BY ticket_medio DESC;
```

### 7.4 Taxa de conversão (usuários que fizeram compras vs total)
```sql
SELECT 
    (SELECT COUNT(DISTINCT usuario_id) FROM compras) * 100.0 / 
    (SELECT COUNT(*) FROM usuarios) AS taxa_conversao_percentual;
```

---

## 8️⃣ Queries de Manutenção

### 8.1 Verificar integridade referencial
```sql
-- Recargas sem usuário (não deveria retornar nada)
SELECT * FROM recargas WHERE usuario_id NOT IN (SELECT id FROM usuarios);

-- Compras sem usuário (não deveria retornar nada)
SELECT * FROM compras WHERE usuario_id NOT IN (SELECT id FROM usuarios);
```

### 8.2 Listar estrutura das tabelas
```sql
-- Estrutura da tabela usuarios
PRAGMA table_info(usuarios);

-- Estrutura da tabela recargas
PRAGMA table_info(recargas);

-- Estrutura da tabela compras
PRAGMA table_info(compras);
```

### 8.3 Ver todas as tabelas do banco
```sql
SELECT name FROM sqlite_master WHERE type='table';
```

### 8.4 Ver todas as views do banco
```sql
SELECT name FROM sqlite_master WHERE type='view';
```

---

## 9️⃣ Queries Avançadas

### 9.1 Usuários com comportamento atípico (gastaram mais do que recarregaram)
```sql
SELECT 
    u.nome,
    COALESCE(SUM(r.valor), 0) AS total_recargas,
    COALESCE(SUM(c.valor), 0) AS total_compras,
    u.saldo
FROM usuarios u
LEFT JOIN recargas r ON u.id = r.usuario_id
LEFT JOIN compras c ON u.id = c.usuario_id
GROUP BY u.id, u.nome, u.saldo
HAVING COALESCE(SUM(c.valor), 0) > COALESCE(SUM(r.valor), 0);
```

### 9.2 Evolução do saldo ao longo do tempo (para um usuário)
```sql
WITH transacoes AS (
    SELECT 
        usuario_id,
        data,
        valor AS movimentacao,
        'RECARGA' AS tipo
    FROM recargas
    WHERE usuario_id = 1
    
    UNION ALL
    
    SELECT 
        usuario_id,
        data,
        -valor AS movimentacao,
        'COMPRA' AS tipo
    FROM compras
    WHERE usuario_id = 1
)
SELECT 
    tipo,
    data,
    movimentacao,
    SUM(movimentacao) OVER (ORDER BY data) AS saldo_acumulado
FROM transacoes
ORDER BY data;
```

### 9.3 Análise de padrão de gastos (compras por categoria fictícia)
```sql
SELECT 
    CASE 
        WHEN valor < 50 THEN 'Pequeno (< R$50)'
        WHEN valor BETWEEN 50 AND 100 THEN 'Médio (R$50-100)'
        ELSE 'Grande (> R$100)'
    END AS categoria_compra,
    COUNT(*) AS quantidade,
    SUM(valor) AS total_gasto
FROM compras
GROUP BY categoria_compra
ORDER BY total_gasto DESC;
```

---

## 📊 Dicas de Uso

1. **Copie e cole** as queries no seu cliente SQLite favorito
2. **Modifique** os valores (IDs, datas, limites) conforme necessário
3. **Combine** diferentes queries para análises mais complexas
4. **Use EXPLAIN** antes de queries complexas: `EXPLAIN QUERY PLAN SELECT ...`
5. **Crie índices** para otimização: `CREATE INDEX idx_usuario_id ON recargas(usuario_id);`

---

## 🎯 Exercícios Práticos

Tente criar queries para:
- [ ] Listar usuários que nunca fizeram compras
- [ ] Calcular o valor médio de recarga por dia da semana
- [ ] Encontrar o usuário com maior frequência de transações
- [ ] Criar um relatório de saldo com previsão (se mantiver padrão de gastos)
- [ ] Identificar horários de pico de transações

---

**💡 Dica:** Use essas queries para validar dados durante testes automatizados!

