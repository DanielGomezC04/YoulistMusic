
from sqlmodel import Session, select

from data.db.db_connection import engine
from models.usuario import UsuarioBase, UsuarioID


def crear_usuario_db(nuevo_usuario: UsuarioBase):
    session = Session(engine)

    usuario = UsuarioID.model_validate(nuevo_usuario)

    session.add(usuario)
    session.commit()
    session.refresh(usuario)
    session.close()

    return usuario


def mostrar_usuarios_db():
    session = Session(engine)

    usuarios = session.exec(select(UsuarioID)).all()

    session.close()

    return usuarios


def mostrar_usuario_db(usuario_id: int):
    session = Session(engine)

    usuario = session.get(UsuarioID, usuario_id)

    session.close()

    return usuario


def actualizar_usuario_db(usuario_id: int, cambios: dict):
    session = Session(engine)

    usuario = session.get(UsuarioID, usuario_id)

    if usuario:
        for campo, valor in cambios.items():
            setattr(usuario, campo, valor)

        session.add(usuario)
        session.commit()
        session.refresh(usuario)

    session.close()

    return usuario


def eliminar_usuario_db(usuario_id: int):
    session = Session(engine)

    usuario = session.get(UsuarioID, usuario_id)

    if usuario:
        usuario.estado = "inactivo"
        session.add(usuario)
        session.commit()
        session.refresh(usuario)

    session.close()

    return usuario
