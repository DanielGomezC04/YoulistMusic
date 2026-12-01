from fastapi import APIRouter, status, HTTPException
from data.repositories import canciones_csv, artistas_csv
from models.cancion import (
    CancionBase,
    CancionID,
    CancionActualizar
)

router = APIRouter()


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=CancionID
)
def crear_cancion(nueva_cancion: CancionBase):

    artista = artistas_csv.obtener_por_id(nueva_cancion.artista_id)

    if not artista:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Artista no encontrado"
        )

    datos = nueva_cancion.model_dump(mode="json")
    datos["duracion"] = str(datos["duracion"])
    datos["artista_id"] = str(datos["artista_id"])

    cancion = canciones_csv.crear(datos)

    return cancion


@router.get("/", response_model=list[CancionID])
def mostrar_canciones():
    return canciones_csv.obtener_todos()


@router.get("/{id}", response_model=CancionID)
def mostrar_cancion(id: int):

    cancion = canciones_csv.obtener_por_id(id)

    if not cancion:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Canción no encontrada"
        )

    return cancion


@router.patch("/{id}", response_model=CancionID)
def actualizar_cancion(id: int, datos: CancionActualizar):

    cancion_existente = canciones_csv.obtener_por_id(id)

    if not cancion_existente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Canción no encontrada"
        )

    cambios = datos.model_dump(
        mode="json",
        exclude_unset=True,
        exclude_none=True
    )

    if "artista_id" in cambios:

        artista = artistas_csv.obtener_por_id(cambios["artista_id"])

        if not artista:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Artista no encontrado"
            )

        cambios["artista_id"] = str(cambios["artista_id"])

    if "duracion" in cambios:
        cambios["duracion"] = str(cambios["duracion"])

    cancion = canciones_csv.actualizar(id, cambios)

    return cancion


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_cancion(id: int):

    eliminado = canciones_csv.eliminar(id)

    if not eliminado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Canción no encontrada"
        )

    return None