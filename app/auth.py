"""
Módulo de autenticação fake para fins didáticos.

ATENÇÃO: Esta é uma autenticação SIMULADA apenas para demonstração!
Em produção, usar bibliotecas como python-jose, passlib, OAuth2, etc.
"""

import base64
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import schemas, crud
from app.database import get_db

router = APIRouter(prefix="/auth", tags=["Autenticação"])


def criar_token_fake(email: str) -> str:
    """
    Cria um token fake (apenas base64 do email).
    
    ATENÇÃO: Isso NÃO é seguro! Apenas para demonstração.
    
    Args:
        email: E-mail do usuário
        
    Returns:
        Token fake em base64
    """
    return base64.b64encode(email.encode()).decode()


def decodificar_token_fake(token: str) -> str:
    """
    Decodifica o token fake para obter o email.
    
    Args:
        token: Token fake em base64
        
    Returns:
        E-mail decodificado
        
    Raises:
        ValueError: Se token inválido
    """
    try:
        return base64.b64decode(token.encode()).decode()
    except Exception:
        raise ValueError("Token inválido")


@router.post("/register", response_model=schemas.TokenResponse, status_code=status.HTTP_201_CREATED)
def registrar_usuario(usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    """
    Registra um novo usuário no sistema.
    
    Verifica se o e-mail já existe antes de criar.
    Retorna o usuário criado e um token de autenticação fake.
    
    Args:
        usuario: Dados do novo usuário
        db: Sessão do banco de dados
        
    Returns:
        Token fake e dados do usuário criado
        
    Raises:
        HTTPException 400: Se e-mail já existe
    """
    # Verificar se e-mail já existe
    usuario_existente = crud.buscar_usuario_por_email(db, usuario.email)
    if usuario_existente:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="E-mail já cadastrado no sistema"
        )
    
    # Criar usuário
    db_usuario = crud.criar_usuario(db, usuario)
    
    # Gerar token fake
    token = criar_token_fake(db_usuario.email)
    
    return {
        "token": token,
        "tipo": "Bearer",
        "usuario": db_usuario
    }


@router.post("/login", response_model=schemas.TokenResponse)
def fazer_login(credenciais: schemas.UsuarioLogin, db: Session = Depends(get_db)):
    """
    Autentica um usuário e retorna token fake.
    
    Verifica se e-mail existe e se a senha está correta.
    
    ATENÇÃO: Em produção, a senha deveria ser comparada com hash!
    
    Args:
        credenciais: E-mail e senha do usuário
        db: Sessão do banco de dados
        
    Returns:
        Token fake e dados do usuário
        
    Raises:
        HTTPException 401: Se credenciais inválidas
    """
    # Buscar usuário por e-mail
    db_usuario = crud.buscar_usuario_por_email(db, credenciais.email)
    
    # Verificar se usuário existe
    if not db_usuario:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-mail ou senha incorretos"
        )
    
    # Verificar senha (em produção, comparar hash!)
    if db_usuario.senha != credenciais.senha:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-mail ou senha incorretos"
        )
    
    # Gerar token fake
    token = criar_token_fake(db_usuario.email)
    
    return {
        "token": token,
        "tipo": "Bearer",
        "usuario": db_usuario
    }


@router.get("/verificar-token")
def verificar_token(token: str):
    """
    Endpoint para verificar se um token é válido (fins didáticos).
    
    Args:
        token: Token a ser verificado
        
    Returns:
        E-mail decodificado do token
        
    Raises:
        HTTPException 401: Se token inválido
    """
    try:
        email = decodificar_token_fake(token)
        return {"mensagem": "Token válido", "email": email}
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido"
        )

