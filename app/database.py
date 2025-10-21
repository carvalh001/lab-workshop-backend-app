"""
Configuração do banco de dados SQLite com SQLAlchemy.

Este módulo configura a conexão com o banco de dados SQLite local
e fornece a sessão do banco para ser usada nas operações CRUD.
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# URL de conexão do SQLite - cria o arquivo financeiro.db na raiz do projeto
SQLALCHEMY_DATABASE_URL = "sqlite:///./financeiro.db"

# Criar engine do SQLAlchemy
# check_same_thread=False é necessário para SQLite funcionar com FastAPI
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    connect_args={"check_same_thread": False}
)

# Criar SessionLocal para gerenciar sessões do banco
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para os modelos herdarem
Base = declarative_base()


def get_db():
    """
    Dependency que fornece uma sessão do banco de dados.
    
    Yields:
        Session: Sessão do banco de dados SQLAlchemy
        
    Exemplo de uso em routers:
        @app.get("/exemplo")
        def exemplo(db: Session = Depends(get_db)):
            # usar db aqui
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

