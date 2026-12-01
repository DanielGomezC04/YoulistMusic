
from fastapi import APIRouter, status, HTTPException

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


@router.post("/", status_code=status.HTTP_201_CREATED,
             response_model=PlaylistID)
def crear_playlist(nueva_playlist: PlaylistBase):
    return crear_playlist_db(nueva_playlist)


@router.get("/", response_model=list[PlaylistID])
def mostrar_playlists():
    return mostrar_playlists_db()


@router.get("/{id}", response_model=PlaylistID)
def mostrar_playlist(id: int):
    playlist = mostrar_playlist_db(id)

    if not playlist:
        raise HTTPException(
            status_code=404,
            detail="Playlist no encontrada"
        )

    return playlist


@router.patch("/{id}", response_model=PlaylistID)
def actualizar_playlist(id: int, datos: PlaylistActualizar):

    playlist_existente = mostrar_playlist_db(id)

    if not playlist_existente:
        raise HTTPException(
            status_code=404,
            detail="Playlist no encontrada"
        )

    cambios = datos.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    return actualizar_playlist_db(id, cambios)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_playlist(id: int):

    eliminado = eliminar_playlist_db(id)

    if not eliminado:
        raise HTTPException(
            status_code=404,
            detail="Playlist no encontrada"
        )

    return None


@router.post("/{playlist_id}/canciones/{cancion_id}",
             status_code=status.HTTP_201_CREATED)
def agregar_cancion(playlist_id: int, cancion_id: int):

    resultado = agregar_cancion_playlist_db(
        playlist_id,
        cancion_id
    )

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Playlist o canción no encontrada, o la canción ya está agregada"
        )

    return {"mensaje": "Canción agregada a la playlist correctamente"}


@router.delete("/{playlist_id}/canciones/{cancion_id}")
def quitar_cancion(playlist_id: int, cancion_id: int):

    resultado = quitar_cancion_playlist_db(
        playlist_id,
        cancion_id
    )

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="La canción no está en la playlist"
        )

    return {"mensaje": "Canción quitada de la playlist correctamente"}


@router.get("/{id}/canciones")
def mostrar_canciones_playlist(id: int):

    playlist = mostrar_playlist_db(id)

    if not playlist:
        raise HTTPException(
            status_code=404,
            detail="Playlist no encontrada"
        )

    return mostrar_canciones_playlist_db(id)
