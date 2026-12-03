
from sqlmodel import Session, select

from data.db.db_connection import engine
from models.cancion import CancionBase, CancionID
from models.playlist import PlaylistCancion


def crear_cancion_db(nueva_cancion: CancionBase):
    session = Session(engine)

    cancion = CancionID.model_validate(nueva_cancion)

    session.add(cancion)
    session.commit()
    session.refresh(cancion)
    session.close()

    return cancion


def mostrar_canciones_db():
    session = Session(engine)

    canciones = session.exec(select(CancionID)).all()

    session.close()

    return canciones


def mostrar_cancion_db(titulo: str):
    session = Session(engine)

    cancion = session.exec(
        select(CancionID).where(CancionID.titulo == titulo)
    ).first()

    session.close()

    return cancion


def actualizar_cancion_db(titulo: str, cambios: dict):
    session = Session(engine)

    cancion = session.exec(
        select(CancionID).where(CancionID.titulo == titulo)
    ).first()

    if cancion:
        for campo, valor in cambios.items():
            setattr(cancion, campo, valor)

        session.add(cancion)
        session.commit()
        session.refresh(cancion)

    session.close()

    return cancion


def eliminar_cancion_db(titulo: str):
    session = Session(engine)

    cancion = session.exec(
        select(CancionID).where(CancionID.titulo == titulo)
    ).first()

    if cancion:
        relaciones = session.exec(
            select(PlaylistCancion).where(PlaylistCancion.cancion_id == cancion.id)
        ).all()
        for relacion in relaciones:
            session.delete(relacion)
        session.delete(cancion)
        session.commit()

    session.close()

    return cancion
