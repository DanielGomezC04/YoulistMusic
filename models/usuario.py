
from typing import Optional
from sqlmodel import Field, SQLModel
from pydantic import EmailStr


class UsuarioBase(SQLModel):
    nombre: str
    correo: EmailStr
    estado: str = Field(
        default="activo",
        pattern="^(activo|inactivo)$"
    )


class UsuarioID(UsuarioBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


class UsuarioActualizar(SQLModel):
    nombre: Optional[str] = None
    correo: Optional[EmailStr] = None
    estado: Optional[str] = Field(
        default=None,
        pattern="^(activo|inactivo)$"
    )
