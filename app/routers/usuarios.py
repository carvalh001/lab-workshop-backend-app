"""
Router de Usuários - CRUD completo.

Demonstra operações básicas: Create, Read, Update, Delete.
Ideal para praticar manipulação de dados via API REST.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import schemas, crud
from app.database import get_db
from typing import List

router = APIRouter(prefix="/usuarios", tags=["Usuários"])


@router.get("/", response_model=List[schemas.UsuarioResponse])
def listar_todos_usuarios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Lista todos os usuários cadastrados (com paginação).
    
    Parâmetros de query:
    - skip: quantidade de registros para pular (padrão: 0)
    - limit: quantidade máxima de registros (padrão: 100)
    
    Retorna:
        Lista de usuários sem expor as senhas
    """
    usuarios = crud.listar_usuarios(db, skip=skip, limit=limit)
    return usuarios


@router.get("/{usuario_id}", response_model=schemas.UsuarioResponse)
def buscar_usuario(usuario_id: int, db: Session = Depends(get_db)):
    """
    Busca um usuário específico pelo ID.
    
    Args:
        usuario_id: ID do usuário
        
    Returns:
        Dados completos do usuário (sem senha)
        
    Raises:
        HTTPException 404: Se usuário não encontrado
    """
    db_usuario = crud.buscar_usuario_por_id(db, usuario_id)
    
    if not db_usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Usuário com ID {usuario_id} não encontrado"
        )
    
    return db_usuario


@router.put("/{usuario_id}", response_model=schemas.UsuarioResponse)
def atualizar_usuario(usuario_id: int, usuario_update: schemas.UsuarioUpdate, db: Session = Depends(get_db)):
    """
    Atualiza dados de um usuário existente.
    
    Permite atualizar nome, e-mail e/ou senha.
    Apenas os campos fornecidos serão atualizados.
    
    Args:
        usuario_id: ID do usuário
        usuario_update: Dados para atualizar (campos opcionais)
        
    Returns:
        Usuário atualizado
        
    Raises:
        HTTPException 404: Se usuário não encontrado
        HTTPException 400: Se e-mail já está em uso por outro usuário
    """
    # Verificar se e-mail já está em uso (se fornecido)
    if usuario_update.email:
        usuario_existente = crud.buscar_usuario_por_email(db, usuario_update.email)
        if usuario_existente and usuario_existente.id != usuario_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="E-mail já está em uso por outro usuário"
            )
    
    # Atualizar usuário
    db_usuario = crud.atualizar_usuario(db, usuario_id, usuario_update)
    
    if not db_usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Usuário com ID {usuario_id} não encontrado"
        )
    
    return db_usuario


@router.delete("/{usuario_id}", response_model=schemas.MensagemResponse)
def deletar_usuario(usuario_id: int, db: Session = Depends(get_db)):
    """
    Deleta um usuário do sistema.
    
    ATENÇÃO: Esta operação é irreversível!
    Todas as recargas e compras associadas também serão deletadas (cascade).
    
    Args:
        usuario_id: ID do usuário
        
    Returns:
        Mensagem de sucesso
        
    Raises:
        HTTPException 404: Se usuário não encontrado
    """
    sucesso = crud.deletar_usuario(db, usuario_id)
    
    if not sucesso:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Usuário com ID {usuario_id} não encontrado"
        )
    
    return {
        "mensagem": f"Usuário {usuario_id} deletado com sucesso",
        "detalhes": {"usuario_id": usuario_id}
    }

