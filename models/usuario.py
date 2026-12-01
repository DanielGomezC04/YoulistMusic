
from typing import Optional
from sqlmodel import Field, SQLModel
from pydantic import EmailStr, field_validator


class UsuarioBase(SQLModel):
    nombre: str
    correo: EmailStr
    estado: str = "activo"

    @field_validator("estado")
    @classmethod
    def validar_estado(cls, valor):
        if valor not in ["activo", "inactivo"]:
            raise ValueError("El estado debe ser activo o inactivo")
        return valor


class UsuarioID(UsuarioBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


class UsuarioActualizar(SQLModel):
    nombre: Optional[str] = None
    correo: Optional[EmailStr] = None
    estado: Optional[str] = None

    @field_validator("estado")
    @classmethod
    def validar_estado(cls, valor):
        if valor is not None and valor not in ["activo", "inactivo"]:
            raise ValueError("El estado debe ser activo o inactivo")
        return valor
