"""
Funções CRUD (Create, Read, Update, Delete) reutilizáveis.

Contém toda a lógica de acesso ao banco de dados,
separando a lógica de negócio dos endpoints da API.
"""

from sqlalchemy.orm import Session
from sqlalchemy import and_
from app import models, schemas
from typing import Optional
from datetime import datetime


# ==================== CRUD DE USUÁRIOS ====================

def criar_usuario(db: Session, usuario: schemas.UsuarioCreate) -> models.Usuario:
    """
    Cria um novo usuário no banco de dados.
    
    Args:
        db: Sessão do banco de dados
        usuario: Dados do usuário a ser criado
        
    Returns:
        Usuario criado com ID gerado
    """
    db_usuario = models.Usuario(
        nome=usuario.nome,
        email=usuario.email,
        senha=usuario.senha,  # Em produção, fazer hash da senha!
        saldo=0.0
    )
    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario


def buscar_usuario_por_id(db: Session, usuario_id: int) -> Optional[models.Usuario]:
    """
    Busca um usuário pelo ID.
    
    Args:
        db: Sessão do banco de dados
        usuario_id: ID do usuário
        
    Returns:
        Usuario encontrado ou None
    """
    return db.query(models.Usuario).filter(models.Usuario.id == usuario_id).first()


def buscar_usuario_por_email(db: Session, email: str) -> Optional[models.Usuario]:
    """
    Busca um usuário pelo e-mail.
    
    Args:
        db: Sessão do banco de dados
        email: E-mail do usuário
        
    Returns:
        Usuario encontrado ou None
    """
    return db.query(models.Usuario).filter(models.Usuario.email == email).first()


def listar_usuarios(db: Session, skip: int = 0, limit: int = 100) -> list[models.Usuario]:
    """
    Lista todos os usuários com paginação.
    
    Args:
        db: Sessão do banco de dados
        skip: Quantidade de registros para pular
        limit: Quantidade máxima de registros
        
    Returns:
        Lista de usuários
    """
    return db.query(models.Usuario).offset(skip).limit(limit).all()


def atualizar_usuario(db: Session, usuario_id: int, usuario_update: schemas.UsuarioUpdate) -> Optional[models.Usuario]:
    """
    Atualiza dados de um usuário existente.
    
    Args:
        db: Sessão do banco de dados
        usuario_id: ID do usuário
        usuario_update: Dados para atualizar (apenas campos fornecidos)
        
    Returns:
        Usuario atualizado ou None se não encontrado
    """
    db_usuario = buscar_usuario_por_id(db, usuario_id)
    if not db_usuario:
        return None
    
    # Atualizar apenas campos fornecidos
    update_data = usuario_update.model_dump(exclude_unset=True)
    for campo, valor in update_data.items():
        setattr(db_usuario, campo, valor)
    
    db.commit()
    db.refresh(db_usuario)
    return db_usuario


def deletar_usuario(db: Session, usuario_id: int) -> bool:
    """
    Deleta um usuário do banco de dados.
    
    Args:
        db: Sessão do banco de dados
        usuario_id: ID do usuário
        
    Returns:
        True se deletado, False se não encontrado
    """
    db_usuario = buscar_usuario_por_id(db, usuario_id)
    if not db_usuario:
        return False
    
    db.delete(db_usuario)
    db.commit()
    return True


# ==================== CRUD DE RECARGAS ====================

def criar_recarga(db: Session, recarga: schemas.RecargaCreate) -> Optional[models.Recarga]:
    """
    Cria uma recarga e atualiza o saldo do usuário.
    
    Args:
        db: Sessão do banco de dados
        recarga: Dados da recarga
        
    Returns:
        Recarga criada ou None se usuário não existe
    """
    # Verificar se usuário existe
    db_usuario = buscar_usuario_por_id(db, recarga.usuario_id)
    if not db_usuario:
        return None
    
    # Criar registro de recarga
    db_recarga = models.Recarga(
        usuario_id=recarga.usuario_id,
        valor=recarga.valor,
        data=datetime.now()
    )
    db.add(db_recarga)
    
    # Atualizar saldo do usuário
    db_usuario.saldo += recarga.valor
    
    db.commit()
    db.refresh(db_recarga)
    return db_recarga


def listar_recargas(db: Session, usuario_id: Optional[int] = None, skip: int = 0, limit: int = 100) -> list[models.Recarga]:
    """
    Lista recargas, opcionalmente filtrando por usuário.
    
    Args:
        db: Sessão do banco de dados
        usuario_id: ID do usuário (opcional)
        skip: Quantidade de registros para pular
        limit: Quantidade máxima de registros
        
    Returns:
        Lista de recargas
    """
    query = db.query(models.Recarga)
    
    if usuario_id:
        query = query.filter(models.Recarga.usuario_id == usuario_id)
    
    return query.order_by(models.Recarga.data.desc()).offset(skip).limit(limit).all()


# ==================== CRUD DE COMPRAS ====================

def criar_compra(db: Session, compra: schemas.CompraCreate) -> tuple[Optional[models.Compra], Optional[str]]:
    """
    Cria uma compra e debita o saldo do usuário.
    
    Args:
        db: Sessão do banco de dados
        compra: Dados da compra
        
    Returns:
        Tupla (Compra criada ou None, mensagem de erro ou None)
    """
    # Verificar se usuário existe
    db_usuario = buscar_usuario_por_id(db, compra.usuario_id)
    if not db_usuario:
        return None, "Usuário não encontrado"
    
    # Verificar se tem saldo suficiente
    if db_usuario.saldo < compra.valor:
        return None, f"Saldo insuficiente. Saldo atual: R$ {db_usuario.saldo:.2f}"
    
    # Criar registro de compra
    db_compra = models.Compra(
        usuario_id=compra.usuario_id,
        descricao=compra.descricao,
        valor=compra.valor,
        data=datetime.now()
    )
    db.add(db_compra)
    
    # Debitar saldo do usuário
    db_usuario.saldo -= compra.valor
    
    db.commit()
    db.refresh(db_compra)
    return db_compra, None


def listar_compras(db: Session, usuario_id: Optional[int] = None, skip: int = 0, limit: int = 100) -> list[models.Compra]:
    """
    Lista compras, opcionalmente filtrando por usuário.
    
    Args:
        db: Sessão do banco de dados
        usuario_id: ID do usuário (opcional)
        skip: Quantidade de registros para pular
        limit: Quantidade máxima de registros
        
    Returns:
        Lista de compras
    """
    query = db.query(models.Compra)
    
    if usuario_id:
        query = query.filter(models.Compra.usuario_id == usuario_id)
    
    return query.order_by(models.Compra.data.desc()).offset(skip).limit(limit).all()


# ==================== EXTRATO COM JOIN ====================

def buscar_extrato(db: Session, usuario_id: int) -> Optional[dict]:
    """
    Busca o extrato completo do usuário com histórico de recargas e compras.
    
    Usa JOIN para combinar dados de múltiplas tabelas.
    
    Args:
        db: Sessão do banco de dados
        usuario_id: ID do usuário
        
    Returns:
        Dicionário com extrato completo ou None se usuário não existe
    """
    # Buscar usuário
    db_usuario = buscar_usuario_por_id(db, usuario_id)
    if not db_usuario:
        return None
    
    # Buscar todas as recargas do usuário usando JOIN
    # (aqui poderia usar db_usuario.recargas devido ao relationship, mas vamos usar JOIN explícito para fins didáticos)
    recargas = db.query(models.Recarga).join(
        models.Usuario, 
        models.Recarga.usuario_id == models.Usuario.id
    ).filter(models.Usuario.id == usuario_id).order_by(models.Recarga.data.desc()).all()
    
    # Buscar todas as compras do usuário usando JOIN
    compras = db.query(models.Compra).join(
        models.Usuario,
        models.Compra.usuario_id == models.Usuario.id
    ).filter(models.Usuario.id == usuario_id).order_by(models.Compra.data.desc()).all()
    
    # Calcular totais
    total_recargas = sum(r.valor for r in recargas)
    total_compras = sum(c.valor for c in compras)
    
    # Montar histórico unificado
    historico = []
    
    for recarga in recargas:
        historico.append({
            "tipo": "recarga",
            "descricao": f"Recarga de saldo",
            "valor": recarga.valor,
            "data": recarga.data
        })
    
    for compra in compras:
        historico.append({
            "tipo": "compra",
            "descricao": compra.descricao,
            "valor": compra.valor,
            "data": compra.data
        })
    
    # Ordenar histórico por data (mais recentes primeiro)
    historico.sort(key=lambda x: x["data"], reverse=True)
    
    return {
        "usuario_id": db_usuario.id,
        "nome": db_usuario.nome,
        "email": db_usuario.email,
        "saldo_atual": db_usuario.saldo,
        "total_recargas": total_recargas,
        "total_compras": total_compras,
        "historico": historico
    }

