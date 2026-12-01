
from fastapi import APIRouter, status, HTTPException

from models.artista import ArtistaBase, ArtistaID
from data.db.operations.artista_operations_db import (
    crear_artista_db,
    mostrar_artistas_db,
    mostrar_artista_db,
    actualizar_artista_db,
    eliminar_artista_db
)


router = APIRouter()


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=ArtistaID
)
def crear_artista(nuevo_artista: ArtistaBase):
    return crear_artista_db(nuevo_artista)


@router.get(
    "/",
    status_code=status.HTTP_200_OK,
    response_model=list[ArtistaID]
)
def mostrar_artistas():
    return mostrar_artistas_db()


@router.get("/buscar/{nombre}")
def buscar_artista_por_nombre(nombre: str):
    artistas = mostrar_artistas_db()

    resultados = [
        artista for artista in artistas
        if nombre.lower() in artista.nombre.lower()
    ]

    if not resultados:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No se encontraron artistas con ese nombre"
        )

    return resultados


@router.patch(
    "/{id}",
    status_code=status.HTTP_200_OK,
    response_model=ArtistaID
)
def actualizar_artista(id: int, datos: dict):
    artista = actualizar_artista_db(id, datos)

    if not artista:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Artista no encontrado"
        )

    return artista


@router.delete(
    "/{id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def eliminar_artista(id: int):
    eliminado = eliminar_artista_db(id)

    if not eliminado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Artista no encontrado"
        )

    return None
