
from fastapi import APIRouter, status, HTTPException, UploadFile, File, Form

from models.artista import ArtistaBase, ArtistaID, ArtistaActualizar
from data.db.image_storage import subir_imagen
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
def crear_artista(
    nombre: str = Form(...),
    biografia: str = Form(None),
    imagen_url: str = Form(None),
    archivo: UploadFile = File(None)
):
    if archivo and imagen_url:
        raise HTTPException(
            status_code=400,
            detail="Debes enviar una imagen por archivo o por URL, no ambas"
        )

    if archivo:
        imagen_url = subir_imagen(archivo, "artistas")

    nuevo_artista = ArtistaBase(
        nombre=nombre,
        biografia=biografia,
        imagen_url=imagen_url
    )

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


@router.get("/{nombre}", response_model=ArtistaID)
def mostrar_artista(nombre: str):
    artista = mostrar_artista_db(nombre)

    if not artista:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Artista no encontrado"
        )

    return artista


@router.patch(
    "/{nombre}",
    status_code=status.HTTP_200_OK,
    response_model=ArtistaID
)
def actualizar_artista(nombre: str, datos: ArtistaActualizar):
    cambios = datos.model_dump(exclude_unset=True)

    artista = actualizar_artista_db(nombre, cambios)

    if not artista:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Artista no encontrado"
        )

    return artista


@router.delete(
    "/{nombre}",
    status_code=status.HTTP_204_NO_CONTENT
)
def eliminar_artista(nombre: str):
    eliminado = eliminar_artista_db(nombre)

    if not eliminado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Artista no encontrado"
        )

    return None
