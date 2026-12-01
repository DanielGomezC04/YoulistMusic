
from fastapi import APIRouter, status, HTTPException

from models.cancion import (
    CancionBase,
    CancionID,
    CancionActualizar
)

from data.db.operations.cancion_operations_db import (
    crear_cancion_db,
    mostrar_canciones_db,
    mostrar_cancion_db,
    actualizar_cancion_db,
    eliminar_cancion_db
)

from data.db.operations.artista_operations_db import (
    mostrar_artista_db
)


router = APIRouter()


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=CancionID
)
def crear_cancion(nueva_cancion: CancionBase):

    artista = mostrar_artista_db(nueva_cancion.artista_id)

    if not artista:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Artista no encontrado"
        )

    return crear_cancion_db(nueva_cancion)


@router.get("/", response_model=list[CancionID])
def mostrar_canciones():
    return mostrar_canciones_db()


@router.get("/{id}", response_model=CancionID)
def mostrar_cancion(id: int):

    cancion = mostrar_cancion_db(id)

    if not cancion:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Canción no encontrada"
        )

    return cancion


@router.patch("/{id}", response_model=CancionID)
def actualizar_cancion(id: int, datos: CancionActualizar):

    cancion_existente = mostrar_cancion_db(id)

    if not cancion_existente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Canción no encontrada"
        )

    cambios = datos.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    if "artista_id" in cambios:

        artista = mostrar_artista_db(cambios["artista_id"])

        if not artista:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Artista no encontrado"
            )

    return actualizar_cancion_db(id, cambios)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_cancion(id: int):

    eliminado = eliminar_cancion_db(id)

    if not eliminado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Canción no encontrada"
        )

    return None
