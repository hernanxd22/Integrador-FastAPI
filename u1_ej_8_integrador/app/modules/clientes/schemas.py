from pydantic import BaseModel, Field, EmailStr
from typing import Optional


class ClienteBase(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100, example="Juan Pérez")
    email: EmailStr = Field(..., example="juan@email.com")
    telefono: str = Field(..., pattern=r"^\+?\d{7,15}$", example="+5491123456789")
    limite_credito: float = Field(..., gt=0, example=10000.0)
    activo: bool = True


class ClienteCreate(ClienteBase):
    pass


class ClienteUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=2, max_length=100)
    email: Optional[EmailStr] = None
    telefono: Optional[str] = Field(None, pattern=r"^\+?\d{7,15}$")
    limite_credito: Optional[float] = Field(None, gt=0)
    activo: Optional[bool] = None


class ClienteRead(ClienteBase):
    id: int


class ClienteCreditoResponse(BaseModel):
    id: int
    nombre: str
    limite_credito: float
    credito_disponible: float
    tiene_credito_suficiente: bool