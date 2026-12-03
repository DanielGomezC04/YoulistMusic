from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from data.db.db_connection import create_db_tables
from data.db.operations.relaciones_db import (
    artista_detalle_db, buscar_db, datos_artistas_db, datos_canciones_db,
    datos_playlists_db, estadisticas_db, playlist_detalle_db,
)
from data.db.operations.usuario_operations_db import mostrar_usuarios_db
from enums.GeneroMusical import GeneroMusical
from routers import artista, cancion, playlist, usuario

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.on_event("startup")
def iniciar_aplicacion():
    create_db_tables()


@app.get("/")
def inicio(request: Request):
    return templates.TemplateResponse(request=request, name="index.html",
                                      context={"stats": estadisticas_db()})


@app.get("/biblioteca/canciones")
def pagina_canciones(request: Request):
    contexto = datos_canciones_db()
    contexto["generos"] = list(GeneroMusical)
    return templates.TemplateResponse(request=request, name="canciones.html", context=contexto)


@app.get("/biblioteca/artistas")
def pagina_artistas(request: Request):
    return templates.TemplateResponse(request=request, name="artistas.html", context=datos_artistas_db())


@app.get("/biblioteca/artistas/{artista_id}")
def pagina_artista_detalle(request: Request, artista_id: int):
    detalle = artista_detalle_db(artista_id)
    if not detalle:
        raise HTTPException(status_code=404, detail="Artista no encontrado")
    return templates.TemplateResponse(request=request, name="artista_detalle.html", context=detalle)


@app.get("/biblioteca/playlists")
def pagina_playlists(request: Request):
    return templates.TemplateResponse(request=request, name="playlists.html", context=datos_playlists_db())


@app.get("/biblioteca/playlists/{playlist_id}")
def pagina_playlist_detalle(request: Request, playlist_id: int):
    detalle = playlist_detalle_db(playlist_id)
    if not detalle:
        raise HTTPException(status_code=404, detail="Playlist no encontrada")
    return templates.TemplateResponse(request=request, name="playlist_detalle.html", context=detalle)


@app.get("/biblioteca/usuarios")
def pagina_usuarios(request: Request):
    usuarios = mostrar_usuarios_db()
    return templates.TemplateResponse(request=request, name="usuarios.html", context={"usuarios": usuarios})


@app.get("/buscar")
def buscar(request: Request, q: str = ""):
    if len(q.strip()) < 2:
        return RedirectResponse("/", status_code=303)
    return templates.TemplateResponse(request=request, name="buscar.html",
                                      context={"q": q, "resultados": buscar_db(q)})


app.include_router(usuario.router, prefix="/usuarios", tags=["Usuarios"])
app.include_router(artista.router, prefix="/artistas", tags=["Artistas"])
app.include_router(cancion.router, prefix="/canciones", tags=["Canciones"])
app.include_router(playlist.router, prefix="/playlists", tags=["Playlists"])
