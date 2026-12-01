
from fastapi import APIRouter, status, HTTPException, UploadFile, File, Form

from models.cancion import (
    CancionBase,
    CancionID,
    CancionActualizar
)

from data.db.image_storage import subir_imagen

from data.db.operations.cancion_operations_db import (
    crear_cancion_db,
    mostrar_canciones_db,
    mostrar_cancion_db,
    actualizar_cancion_db,
    eliminar_cancion_db
)

from data.db.operations.artista_operations_db import (
    mostrar_artistas_db
)


router = APIRouter()


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=CancionID
)
def crear_cancion(
    titulo: str = Form(...),
    duracion: int = Form(...),
    artista_id: int = Form(...),
    genero: str = Form(...),
    portada_url: str = Form(None),
    archivo: UploadFile = File(None)
):

    artistas = mostrar_artistas_db()

    artista = next(
        (a for a in artistas if a.id == artista_id),
        None
    )

    if not artista:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Artista no encontrado"
        )

    if archivo and portada_url:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Debes enviar una portada por archivo o por URL, no ambas"
        )

    if archivo:
        portada_url = subir_imagen(archivo, "canciones")

    nueva_cancion = CancionBase(
        titulo=titulo,
        duracion=duracion,
        artista_id=artista_id,
        genero=genero,
        portada_url=portada_url
    )

    return crear_cancion_db(nueva_cancion)


@router.get("/", response_model=list[CancionID])
def mostrar_canciones():
    return mostrar_canciones_db()


@router.get("/buscar/{titulo}")
def buscar_cancion_por_titulo(titulo: str):

    canciones = mostrar_canciones_db()

    resultados = [
        cancion for cancion in canciones
        if titulo.lower() in cancion.titulo.lower()
    ]

    if not resultados:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No se encontraron canciones con ese título"
        )

    return resultados


@router.get("/{titulo}", response_model=CancionID)
def mostrar_cancion(titulo: str):

    cancion = mostrar_cancion_db(titulo)

    if not cancion:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Canción no encontrada"
        )

    return cancion


@router.patch("/{titulo}", response_model=CancionID)
def actualizar_cancion(titulo: str, datos: CancionActualizar):

    cancion_existente = mostrar_cancion_db(titulo)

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

        artistas = mostrar_artistas_db()

        artista = next(
            (a for a in artistas if a.id == cambios["artista_id"]),
            None
        )

        if not artista:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Artista no encontrado"
            )

    return actualizar_cancion_db(titulo, cambios)


@router.delete("/{titulo}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_cancion(titulo: str):

    eliminado = eliminar_cancion_db(titulo)

    if not eliminado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Canción no encontrada"
        )

    return None
