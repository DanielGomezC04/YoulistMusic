
from typing import Optional
from sqlmodel import Field, SQLModel


class ArtistaBase(SQLModel):
    nombre: str
    biografia: Optional[str] = None
    imagen_url: Optional[str] = None


class ArtistaID(ArtistaBase, table=True):
    id: Optional[int] = Field(
        default=None,
        primary_key=True
    )


class ArtistaActualizar(SQLModel):
    nombre: Optional[str] = None
    biografia: Optional[str] = None
    imagen_url: Optional[str] = None
