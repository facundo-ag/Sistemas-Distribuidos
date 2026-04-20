from pydantic import BaseModel, Field
from typing import Optional


class ClienteBase(BaseModel):
    nombre: str = Field(..., example="Juan Perez", min_length=2)
    email: str = Field(..., pattern=r"^\w+[\w.-]*@\w+[\w.-]*\.\w+$", example="juan@example.com")
    telefono: Optional[str] = Field(None, example="+5491112345678")
    descuento_vip: float = Field(default=0.0, ge=0.0, le=100.0, example=10.0)
    activo: bool = True


class ClienteCreate(ClienteBase):
    pass


class ClienteUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=2)
    email: Optional[str] = Field(None, pattern=r"^\w+[\w.-]*@\w+[\w.-]*\.\w+$")
    telefono: Optional[str] = None
    descuento_vip: Optional[float] = Field(None, ge=0.0, le=100.0)
    activo: Optional[bool] = None


class ClienteRead(ClienteBase):
    id: int


class DescuentoResponse(BaseModel):
    cliente_id: int
    descuento_aplicable: float
    activo: bool
