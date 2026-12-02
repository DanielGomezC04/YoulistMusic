
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from routers import artista, cancion, usuario, playlist

from models.artista import ArtistaID
from models.cancion import CancionID
from models.usuario import UsuarioID
from models.playlist import PlaylistID, PlaylistCancion

from data.db.db_connection import create_db_tables

from data.db.operations.cancion_operations_db import mostrar_canciones_db
from data.db.operations.artista_operations_db import mostrar_artistas_db
from data.db.operations.playlist_operations_db import mostrar_playlists_db
from data.db.operations.usuario_operations_db import mostrar_usuarios_db


app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.on_event("startup")
def iniciar_aplicacion():
    create_db_tables()


# PAGINA PRINCIPAL
@app.get("/")
def inicio(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


# PAGINA DE CANCIONES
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


# PAGINA DE ARTISTAS
@app.get("/biblioteca/artistas")
def pagina_artistas(request: Request):
    artistas = mostrar_artistas_db()

    return templates.TemplateResponse(
        request=request,
        name="artistas.html",
        context={
            "artistas": artistas
        }
    )


# PAGINA DE PLAYLISTS
@app.get("/biblioteca/playlists")
def pagina_playlists(request: Request):
    playlists = mostrar_playlists_db()

    return templates.TemplateResponse(
        request=request,
        name="playlists.html",
        context={
            "playlists": playlists
        }
    )


# PAGINA DE USUARIOS
@app.get("/biblioteca/usuarios")
def pagina_usuarios(request: Request):
    usuarios = [
        usuario
        for usuario in mostrar_usuarios_db()
        if usuario.estado == "activo"
    ]

    return templates.TemplateResponse(
        request=request,
        name="usuarios.html",
        context={
            "usuarios": usuarios
        }
    )


# RUTAS DE LA API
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
