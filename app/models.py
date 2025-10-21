"""
Modelos SQLAlchemy para as tabelas do banco de dados.

Define a estrutura das tabelas:
- usuarios: armazena dados dos usuários e saldo
- recargas: registra operações de crédito
- compras: registra operações de débito
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Usuario(Base):
    """
    Tabela de usuários do sistema.
    
    Armazena informações básicas dos usuários e seu saldo atual.
    """
    __tablename__ = "usuarios"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    senha = Column(String, nullable=False)  # Em produção, usar hash!
    saldo = Column(Float, default=0.0, nullable=False)
    criado_em = Column(DateTime, default=datetime.now, nullable=False)
    
    # Relacionamentos (facilita consultas)
    recargas = relationship("Recarga", back_populates="usuario", cascade="all, delete-orphan")
    compras = relationship("Compra", back_populates="usuario", cascade="all, delete-orphan")


class Recarga(Base):
    """
    Tabela de recargas (créditos) no saldo do usuário.
    
    Cada recarga aumenta o saldo do usuário.
    """
    __tablename__ = "recargas"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    valor = Column(Float, nullable=False)
    data = Column(DateTime, default=datetime.now, nullable=False)
    
    # Relacionamento com Usuario
    usuario = relationship("Usuario", back_populates="recargas")


class Compra(Base):
    """
    Tabela de compras (débitos) do saldo do usuário.
    
    Cada compra reduz o saldo do usuário.
    """
    __tablename__ = "compras"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    descricao = Column(String, nullable=False)
    valor = Column(Float, nullable=False)
    data = Column(DateTime, default=datetime.now, nullable=False)
    
    # Relacionamento com Usuario
    usuario = relationship("Usuario", back_populates="compras")

