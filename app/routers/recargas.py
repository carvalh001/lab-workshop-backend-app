"""
Router de Recargas - Operações de crédito.

Permite adicionar saldo às contas dos usuários.
Demonstra transações que modificam múltiplas tabelas (recargas + saldo do usuário).
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import schemas, crud
from app.database import get_db
from typing import List, Optional

router = APIRouter(prefix="/recargas", tags=["Recargas"])


@router.post("/", response_model=schemas.RecargaResponse, status_code=status.HTTP_201_CREATED)
def criar_recarga(recarga: schemas.RecargaCreate, db: Session = Depends(get_db)):
    """
    Cria uma nova recarga e adiciona saldo ao usuário.
    
    Esta operação:
    1. Cria um registro na tabela 'recargas'
    2. Incrementa o saldo do usuário na tabela 'usuarios'
    3. Tudo dentro de uma transação (commit único)
    
    Args:
        recarga: Dados da recarga (usuario_id e valor)
        
    Returns:
        Recarga criada com data/hora
        
    Raises:
        HTTPException 404: Se usuário não encontrado
    """
    db_recarga = crud.criar_recarga(db, recarga)
    
    if not db_recarga:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Usuário com ID {recarga.usuario_id} não encontrado"
        )
    
    return db_recarga


@router.get("/", response_model=List[schemas.RecargaResponse])
def listar_recargas(
    usuario_id: Optional[int] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Lista recargas do sistema.
    
    Pode filtrar por usuário ou listar todas.
    Resultados ordenados por data (mais recentes primeiro).
    
    Parâmetros de query:
    - usuario_id: filtrar recargas de um usuário específico (opcional)
    - skip: quantidade de registros para pular (padrão: 0)
    - limit: quantidade máxima de registros (padrão: 100)
    
    Returns:
        Lista de recargas
    """
    recargas = crud.listar_recargas(db, usuario_id=usuario_id, skip=skip, limit=limit)
    return recargas


@router.get("/usuario/{usuario_id}", response_model=List[schemas.RecargaResponse])
def listar_recargas_usuario(usuario_id: int, db: Session = Depends(get_db)):
    """
    Lista todas as recargas de um usuário específico.
    
    Atalho para GET /recargas/?usuario_id={id}
    
    Args:
        usuario_id: ID do usuário
        
    Returns:
        Lista de recargas do usuário (ordenadas por data decrescente)
    """
    # Verificar se usuário existe
    db_usuario = crud.buscar_usuario_por_id(db, usuario_id)
    if not db_usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Usuário com ID {usuario_id} não encontrado"
        )
    
    recargas = crud.listar_recargas(db, usuario_id=usuario_id)
    return recargas

