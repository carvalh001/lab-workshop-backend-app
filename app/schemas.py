"""
Schemas Pydantic para validação de dados da API.

Define os schemas de entrada e saída para cada entidade,
garantindo validação automática dos dados recebidos e enviados.
"""

from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


# ==================== SCHEMAS DE USUÁRIO ====================

class UsuarioBase(BaseModel):
    """Schema base com campos comuns de usuário."""
    nome: str = Field(..., min_length=3, max_length=100, description="Nome completo do usuário")
    email: EmailStr = Field(..., description="E-mail único do usuário")


class UsuarioCreate(UsuarioBase):
    """Schema para criação de novo usuário."""
    senha: str = Field(..., min_length=4, max_length=50, description="Senha do usuário")


class UsuarioUpdate(BaseModel):
    """Schema para atualização de usuário (todos os campos opcionais)."""
    nome: Optional[str] = Field(None, min_length=3, max_length=100)
    email: Optional[EmailStr] = None
    senha: Optional[str] = Field(None, min_length=4, max_length=50)


class UsuarioResponse(UsuarioBase):
    """Schema de resposta com dados completos do usuário (sem senha)."""
    id: int
    saldo: float
    criado_em: datetime
    
    class Config:
        from_attributes = True  # Permite criar do ORM model


class UsuarioLogin(BaseModel):
    """Schema para login do usuário."""
    email: EmailStr
    senha: str


# ==================== SCHEMAS DE RECARGA ====================

class RecargaBase(BaseModel):
    """Schema base de recarga."""
    valor: float = Field(..., gt=0, description="Valor da recarga (deve ser positivo)")


class RecargaCreate(RecargaBase):
    """Schema para criar uma recarga."""
    usuario_id: int = Field(..., gt=0, description="ID do usuário que receberá a recarga")


class RecargaResponse(RecargaBase):
    """Schema de resposta de recarga."""
    id: int
    usuario_id: int
    data: datetime
    
    class Config:
        from_attributes = True


# ==================== SCHEMAS DE COMPRA ====================

class CompraBase(BaseModel):
    """Schema base de compra."""
    descricao: str = Field(..., min_length=3, max_length=200, description="Descrição da compra")
    valor: float = Field(..., gt=0, description="Valor da compra (deve ser positivo)")


class CompraCreate(CompraBase):
    """Schema para criar uma compra."""
    usuario_id: int = Field(..., gt=0, description="ID do usuário que fará a compra")


class CompraResponse(CompraBase):
    """Schema de resposta de compra."""
    id: int
    usuario_id: int
    data: datetime
    
    class Config:
        from_attributes = True


# ==================== SCHEMAS DE AUTENTICAÇÃO ====================

class TokenResponse(BaseModel):
    """Schema de resposta após login bem-sucedido."""
    token: str = Field(..., description="Token de autenticação (fake - base64 do email)")
    tipo: str = Field(default="Bearer", description="Tipo do token")
    usuario: UsuarioResponse


class MensagemResponse(BaseModel):
    """Schema genérico para mensagens de sucesso/erro."""
    mensagem: str
    detalhes: Optional[dict] = None


# ==================== SCHEMAS DE EXTRATO ====================

class ItemExtrato(BaseModel):
    """Item individual do extrato (recarga ou compra)."""
    tipo: str = Field(..., description="'recarga' ou 'compra'")
    descricao: str
    valor: float
    data: datetime


class ExtratoResponse(BaseModel):
    """Schema de resposta do extrato completo do usuário."""
    usuario_id: int
    nome: str
    email: str
    saldo_atual: float
    total_recargas: float
    total_compras: float
    historico: list[ItemExtrato]
    
    class Config:
        from_attributes = True

