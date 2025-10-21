"""
Aplicação FastAPI Didática - Sistema de Gestão Financeira

Aplicação completa para demonstrar:
- CRUD com SQLAlchemy
- Autenticação fake (didática)
- Transações financeiras (recargas e compras)
- Consultas com JOIN
- Boas práticas de estruturação de projeto

Ideal para workshops e treinamentos de analistas júnior.
"""

from fastapi import FastAPI
from sqlalchemy import text
from app.database import engine, Base, SessionLocal
from app import models, schemas
from app.auth import router as auth_router
from app.routers import usuarios, recargas, compras, extrato

# Criar todas as tabelas
Base.metadata.create_all(bind=engine)

# Inicializar aplicação FastAPI
app = FastAPI(
    title="API Financeira Didática",
    description="""
    ## 🎓 API para Workshop de Testes e Automação
    
    Esta API demonstra operações CRUD completas, autenticação simples e transações financeiras.
    
    ### Funcionalidades:
    * **Autenticação**: Login e registro com tokens fake (didático)
    * **Usuários**: CRUD completo de usuários
    * **Recargas**: Adicionar saldo às contas
    * **Compras**: Realizar compras debitando saldo
    * **Extrato**: Consultar histórico com JOIN de múltiplas tabelas
    
    ### Fluxo de Teste Sugerido:
    1. Registrar usuário (`POST /auth/register`)
    2. Fazer login (`POST /auth/login`)
    3. Criar recarga (`POST /recargas/`)
    4. Fazer compra (`POST /compras/`)
    5. Consultar extrato (`GET /extrato/{usuario_id}`)
    
    ### 💡 Dica:
    Use o Swagger UI interativo abaixo para testar todos os endpoints!
    """,
    version="1.0.0",
    contact={
        "name": "Treinamento Ailos",
        "email": "treinamento@exemplo.com"
    }
)

# Incluir routers
app.include_router(auth_router)
app.include_router(usuarios.router)
app.include_router(recargas.router)
app.include_router(compras.router)
app.include_router(extrato.router)


@app.on_event("startup")
def startup_event():
    """
    Evento executado ao iniciar a aplicação.
    
    Realiza:
    1. Criação da VIEW SQL para consultas avançadas
    2. Inserção de dados de exemplo (se banco vazio)
    """
    db = SessionLocal()
    
    try:
        # Criar VIEW SQL para transações (demonstração de SQL avançado)
        create_view_sql = text("""
        CREATE VIEW IF NOT EXISTS transacoes_view AS
        SELECT 
            u.id AS usuario_id,
            u.nome AS usuario_nome,
            u.email AS usuario_email,
            r.id AS recarga_id,
            r.valor AS recarga_valor,
            r.data AS recarga_data,
            c.id AS compra_id,
            c.descricao AS compra_descricao,
            c.valor AS compra_valor,
            c.data AS compra_data
        FROM usuarios u
        LEFT JOIN recargas r ON u.id = r.usuario_id
        LEFT JOIN compras c ON u.id = c.usuario_id
        ORDER BY u.id, r.data DESC, c.data DESC;
        """)
        
        db.execute(create_view_sql)
        db.commit()
        
        # Verificar se já existem usuários
        count = db.query(models.Usuario).count()
        
        if count == 0:
            print("🔧 Criando usuários de exemplo...")
            
            # Criar 5 usuários de exemplo
            usuarios_exemplo = [
                {
                    "nome": "João Silva",
                    "email": "joao.silva@exemplo.com",
                    "senha": "senha123",
                    "saldo": 100.00
                },
                {
                    "nome": "Maria Santos",
                    "email": "maria.santos@exemplo.com",
                    "senha": "senha123",
                    "saldo": 250.50
                },
                {
                    "nome": "Pedro Oliveira",
                    "email": "pedro.oliveira@exemplo.com",
                    "senha": "senha123",
                    "saldo": 50.00
                },
                {
                    "nome": "Ana Costa",
                    "email": "ana.costa@exemplo.com",
                    "senha": "senha123",
                    "saldo": 0.00
                },
                {
                    "nome": "Carlos Pereira",
                    "email": "carlos.pereira@exemplo.com",
                    "senha": "senha123",
                    "saldo": 500.00
                }
            ]
            
            for usuario_data in usuarios_exemplo:
                usuario = models.Usuario(**usuario_data)
                db.add(usuario)
            
            db.commit()
            print("✅ Usuários de exemplo criados com sucesso!")
            
            # Criar algumas recargas de exemplo
            print("🔧 Criando recargas de exemplo...")
            recargas_exemplo = [
                {"usuario_id": 1, "valor": 100.00},
                {"usuario_id": 2, "valor": 200.00},
                {"usuario_id": 2, "valor": 50.50},
                {"usuario_id": 3, "valor": 50.00},
                {"usuario_id": 5, "valor": 500.00}
            ]
            
            for recarga_data in recargas_exemplo:
                recarga = models.Recarga(**recarga_data)
                db.add(recarga)
            
            db.commit()
            print("✅ Recargas de exemplo criadas!")
            
            # Criar algumas compras de exemplo
            print("🔧 Criando compras de exemplo...")
            compras_exemplo = [
                {"usuario_id": 2, "descricao": "Compra de material de escritório", "valor": 45.00},
                {"usuario_id": 5, "descricao": "Curso online", "valor": 150.00}
            ]
            
            # Atualizar saldos baseado nas compras
            for compra_data in compras_exemplo:
                compra = models.Compra(**compra_data)
                db.add(compra)
            
            db.commit()
            print("✅ Compras de exemplo criadas!")
            
        else:
            print(f"ℹ️  Banco já contém {count} usuários.")
    
    except Exception as e:
        print(f"⚠️  Erro no startup: {e}")
        db.rollback()
    
    finally:
        db.close()


@app.get("/", tags=["Root"])
def root():
    """
    Endpoint raiz da API.
    
    Retorna informações básicas e links úteis.
    """
    return {
        "mensagem": "🎓 API Financeira Didática - Bem-vindo!",
        "versao": "1.0.0",
        "documentacao": "/docs",
        "redoc": "/redoc",
        "endpoints_principais": {
            "autenticacao": "/auth",
            "usuarios": "/usuarios",
            "recargas": "/recargas",
            "compras": "/compras",
            "extrato": "/extrato"
        },
        "dica": "Acesse /docs para documentação interativa Swagger UI"
    }


@app.get("/health", tags=["Health"])
def health_check():
    """
    Endpoint de health check.
    
    Verifica se a API está funcionando.
    """
    return {"status": "ok", "mensagem": "API está funcionando!"}

