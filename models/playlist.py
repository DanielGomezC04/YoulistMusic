
from typing import Optional
from sqlmodel import Field, SQLModel


class PlaylistBase(SQLModel):
    nombre: str
    descripcion: Optional[str] = None


class PlaylistID(PlaylistBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


class PlaylistActualizar(SQLModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None


class PlaylistCancion(SQLModel, table=True):
    playlist_id: int = Field(
        foreign_key="playlistid.id",
        primary_key=True
    )
    cancion_id: int = Field(
        foreign_key="cancionid.id",
        primary_key=True
    )
