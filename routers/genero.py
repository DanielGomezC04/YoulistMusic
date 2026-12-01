
from fastapi import APIRouter, status, HTTPException

from models.genero import (
    GeneroBase,
    GeneroID,
    GeneroActualizar
)

from data.db.operations.genero_operations_db import (
    crear_genero_db,
    mostrar_generos_db,
    mostrar_genero_db,
    actualizar_genero_db,
    eliminar_genero_db
)


router = APIRouter()


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=GeneroID
)
def crear_genero(nuevo_genero: GeneroBase):
    return crear_genero_db(nuevo_genero)


@router.get("/", response_model=list[GeneroID])
def mostrar_generos():
    return mostrar_generos_db()


@router.get("/{id}", response_model=GeneroID)
def mostrar_genero(id: int):

    genero = mostrar_genero_db(id)

    if not genero:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Género no encontrado"
        )

    return genero


@router.patch("/{id}", response_model=GeneroID)
def actualizar_genero(id: int, datos: GeneroActualizar):

    cambios = datos.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    genero = actualizar_genero_db(id, cambios)

    if not genero:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Género no encontrado"
        )

    return genero


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_genero(id: int):

    eliminado = eliminar_genero_db(id)

    if not eliminado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Género no encontrado"
        )

    return None
