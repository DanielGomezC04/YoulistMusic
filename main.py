from data.db.operations.cancion_operations_db import mostrar_canciones_db
from data.db.operations.artista_operations_db import mostrar_artistas_db

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from routers import artista, cancion, usuario, playlist

from models.artista import ArtistaID
from models.cancion import CancionID
from models.usuario import UsuarioID
from models.playlist import PlaylistID, PlaylistCancion

from data.db.db_connection import create_db_tables


app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.on_event("startup")
def iniciar_aplicacion():
    create_db_tables()

@app.get("/biblioteca/canciones")
def pagina_canciones(request: Request):

    canciones = mostrar_canciones_db()
    artistas = mostrar_artistas_db()

    return templates.TemplateResponse(
        request=request,
        name="canciones.html",
        context={
            "canciones": canciones,
            "artistas": artistas
        }
    )
@app.get("/")
def inicio(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )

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
