"""
Router de Compras - Operações de débito.

Permite realizar compras que debitam saldo dos usuários.
Demonstra validação de regras de negócio (verificação de saldo).
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import schemas, crud
from app.database import get_db
from typing import List, Optional

router = APIRouter(prefix="/compras", tags=["Compras"])


@router.post("/", response_model=schemas.CompraResponse, status_code=status.HTTP_201_CREATED)
def criar_compra(compra: schemas.CompraCreate, db: Session = Depends(get_db)):
    """
    Cria uma nova compra e debita saldo do usuário.
    
    Esta operação:
    1. Verifica se o usuário existe
    2. Valida se há saldo suficiente
    3. Cria um registro na tabela 'compras'
    4. Decrementa o saldo do usuário na tabela 'usuarios'
    5. Tudo dentro de uma transação (commit único)
    
    Args:
        compra: Dados da compra (usuario_id, descricao, valor)
        
    Returns:
        Compra criada com data/hora
        
    Raises:
        HTTPException 404: Se usuário não encontrado
        HTTPException 400: Se saldo insuficiente
    """
    db_compra, erro = crud.criar_compra(db, compra)
    
    if erro:
        # Verificar tipo de erro
        if "não encontrado" in erro:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=erro
            )
        else:
            # Saldo insuficiente ou outro erro de validação
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=erro
            )
    
    return db_compra


@router.get("/", response_model=List[schemas.CompraResponse])
def listar_compras(
    usuario_id: Optional[int] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Lista compras do sistema.
    
    Pode filtrar por usuário ou listar todas.
    Resultados ordenados por data (mais recentes primeiro).
    
    Parâmetros de query:
    - usuario_id: filtrar compras de um usuário específico (opcional)
    - skip: quantidade de registros para pular (padrão: 0)
    - limit: quantidade máxima de registros (padrão: 100)
    
    Returns:
        Lista de compras
    """
    compras = crud.listar_compras(db, usuario_id=usuario_id, skip=skip, limit=limit)
    return compras


@router.get("/usuario/{usuario_id}", response_model=List[schemas.CompraResponse])
def listar_compras_usuario(usuario_id: int, db: Session = Depends(get_db)):
    """
    Lista todas as compras de um usuário específico.
    
    Atalho para GET /compras/?usuario_id={id}
    
    Args:
        usuario_id: ID do usuário
        
    Returns:
        Lista de compras do usuário (ordenadas por data decrescente)
    """
    # Verificar se usuário existe
    db_usuario = crud.buscar_usuario_por_id(db, usuario_id)
    if not db_usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Usuário com ID {usuario_id} não encontrado"
        )
    
    compras = crud.listar_compras(db, usuario_id=usuario_id)
    return compras

