
from fastapi import APIRouter, status, HTTPException, Form

from models.playlist import (
    PlaylistBase,
    PlaylistID,
    PlaylistActualizar
)

from data.db.operations.playlist_operations_db import (
    crear_playlist_db,
    mostrar_playlists_db,
    mostrar_playlist_db,
    actualizar_playlist_db,
    eliminar_playlist_db,
    agregar_cancion_playlist_db,
    quitar_cancion_playlist_db,
    mostrar_canciones_playlist_db
)


router = APIRouter()


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=PlaylistID
)
def crear_playlist(
    nombre: str = Form(...),
    descripcion: str = Form(None)
):
    nueva_playlist = PlaylistBase(
        nombre=nombre,
        descripcion=descripcion
    )

    return crear_playlist_db(nueva_playlist)


@router.get("/", response_model=list[PlaylistID])
def mostrar_playlists():
    return mostrar_playlists_db()


@router.get("/buscar/{nombre}")
def buscar_playlist_por_nombre(nombre: str):

    playlists = mostrar_playlists_db()

    resultados = [
        playlist for playlist in playlists
        if nombre.lower() in playlist.nombre.lower()
    ]

    if not resultados:
        raise HTTPException(
            status_code=404,
            detail="No se encontraron playlists con ese nombre"
        )

    return resultados


@router.get("/{nombre}", response_model=PlaylistID)
def mostrar_playlist(nombre: str):

    playlist = mostrar_playlist_db(nombre)

    if not playlist:
        raise HTTPException(
            status_code=404,
            detail="Playlist no encontrada"
        )

    return playlist


@router.patch("/{nombre}", response_model=PlaylistID)
def actualizar_playlist(nombre: str, datos: PlaylistActualizar):

    playlist_existente = mostrar_playlist_db(nombre)

    if not playlist_existente:
        raise HTTPException(
            status_code=404,
            detail="Playlist no encontrada"
        )

    cambios = datos.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    return actualizar_playlist_db(nombre, cambios)


@router.delete("/{nombre}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_playlist(nombre: str):

    eliminado = eliminar_playlist_db(nombre)

    if not eliminado:
        raise HTTPException(
            status_code=404,
            detail="Playlist no encontrada"
        )

    return None


@router.post("/{nombre_playlist}/canciones/{titulo_cancion}")
def agregar_cancion(
    nombre_playlist: str,
    titulo_cancion: str
):

    resultado = agregar_cancion_playlist_db(
        nombre_playlist,
        titulo_cancion
    )

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Playlist o canción no encontrada, o la canción ya está agregada"
        )

    return {
        "mensaje": "Canción agregada a la playlist correctamente"
    }


@router.delete("/{nombre_playlist}/canciones/{titulo_cancion}")
def quitar_cancion(
    nombre_playlist: str,
    titulo_cancion: str
):

    resultado = quitar_cancion_playlist_db(
        nombre_playlist,
        titulo_cancion
    )

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Playlist o canción no encontrada, o la canción no está en la playlist"
        )

    return {
        "mensaje": "Canción quitada de la playlist correctamente"
    }


@router.get("/{nombre}/canciones")
def mostrar_canciones_playlist(nombre: str):

    playlist = mostrar_playlist_db(nombre)

    if not playlist:
        raise HTTPException(
            status_code=404,
            detail="Playlist no encontrada"
        )

    return mostrar_canciones_playlist_db(nombre)
