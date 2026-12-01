
from fastapi import FastAPI

from routers import artista, cancion, usuario, playlist

from models.artista import ArtistaID
from models.cancion import CancionID
from models.usuario import UsuarioID
from models.playlist import PlaylistID, PlaylistCancion

from data.db.db_connection import create_db_tables


app = FastAPI()


@app.on_event("startup")
def iniciar_aplicacion():
    create_db_tables()


@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a YoulistMusic"}


app.include_router(
    usuario.router,
    prefix="/usuarios",
    tags=["Usuarios"]
)

app.include_router(
    artista.router,
    prefix="/artistas",
    tags=["Artistas"]
)

app.include_router(
    cancion.router,
    prefix="/canciones",
    tags=["Canciones"]
)

app.include_router(
    playlist.router,
    prefix="/playlists",
    tags=["Playlists"]
)
