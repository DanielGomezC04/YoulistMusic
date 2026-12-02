
from fastapi import APIRouter, status, HTTPException, Form

from models.usuario import (
    UsuarioBase,
    UsuarioID,
    UsuarioActualizar
)

from data.db.operations.usuario_operations_db import (
    crear_usuario_db,
    mostrar_usuarios_db,
    mostrar_usuario_db,
    actualizar_usuario_db,
    eliminar_usuario_db
)


router = APIRouter()


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=UsuarioID
)
def crear_usuario(
    nombre: str = Form(...),
    correo: str = Form(...)
):
    nuevo_usuario = UsuarioBase(
        nombre=nombre,
        correo=correo
    )

    return crear_usuario_db(nuevo_usuario)


@router.get("/", response_model=list[UsuarioID])
def mostrar_usuarios():
    usuarios = mostrar_usuarios_db()

    return [
        usuario for usuario in usuarios
        if usuario.estado == "activo"
    ]


@router.get("/{id}", response_model=UsuarioID)
def mostrar_usuario(id: int):

    usuario = mostrar_usuario_db(id)

    if not usuario or usuario.estado == "inactivo":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )

    return usuario


@router.patch("/{id}", response_model=UsuarioID)
def actualizar_usuario(id: int, datos: UsuarioActualizar):

    usuario_existente = mostrar_usuario_db(id)

    if not usuario_existente or usuario_existente.estado == "inactivo":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )

    cambios = datos.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    usuario = actualizar_usuario_db(id, cambios)

    return usuario


@router.delete("/{id}", status_code=status.HTTP_200_OK)
def eliminar_usuario(id: int):

    usuario = mostrar_usuario_db(id)

    if not usuario or usuario.estado == "inactivo":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )

    eliminar_usuario_db(id)

    return {
        "mensaje": "Usuario desactivado correctamente",
        "id": id,
        "estado": "inactivo"
    }
