
from typing import Optional
from sqlmodel import Field, SQLModel


class CancionBase(SQLModel):
    titulo: str
    duracion: int = Field(gt=0, description="Duración en segundos")
    artista_id: int = Field(gt=0, foreign_key="artistaid.id")
    portada_url: Optional[str] = None


class CancionID(CancionBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


class CancionActualizar(SQLModel):
    titulo: Optional[str] = None
    duracion: Optional[int] = Field(default=None, gt=0)
    artista_id: Optional[int] = Field(default=None, gt=0)
    portada_url: Optional[str] = None
