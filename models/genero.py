
from typing import Optional
from sqlmodel import Field, SQLModel


class GeneroBase(SQLModel):
    nombre: str
    descripcion: Optional[str] = None


class GeneroID(GeneroBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


class GeneroActualizar(SQLModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
