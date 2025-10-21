"""
Router de Extrato - Consultas com JOIN.

Demonstra consultas SQL avançadas combinando múltiplas tabelas.
Retorna visão consolidada das movimentações financeiras do usuário.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import schemas, crud
from app.database import get_db

router = APIRouter(prefix="/extrato", tags=["Extrato"])


@router.get("/{usuario_id}", response_model=schemas.ExtratoResponse)
def buscar_extrato_usuario(usuario_id: int, db: Session = Depends(get_db)):
    """
    Busca o extrato completo de um usuário.
    
    Esta consulta utiliza JOIN para combinar dados de 3 tabelas:
    - usuarios (dados pessoais e saldo atual)
    - recargas (histórico de créditos)
    - compras (histórico de débitos)
    
    Retorna:
    - Informações do usuário
    - Saldo atual
    - Total de recargas
    - Total de compras
    - Histórico completo unificado e ordenado por data
    
    Args:
        usuario_id: ID do usuário
        
    Returns:
        Extrato completo do usuário
        
    Raises:
        HTTPException 404: Se usuário não encontrado
    """
    extrato = crud.buscar_extrato(db, usuario_id)
    
    if not extrato:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Usuário com ID {usuario_id} não encontrado"
        )
    
    return extrato

