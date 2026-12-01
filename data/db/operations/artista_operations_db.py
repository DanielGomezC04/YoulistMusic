
from sqlmodel import Session, select

from data.db.db_connection import engine
from models.artista import ArtistaBase, ArtistaID


def crear_artista_db(nuevo_artista: ArtistaBase):
    session = Session(engine)

    artista = ArtistaID.model_validate(nuevo_artista)

    session.add(artista)
    session.commit()
    session.refresh(artista)
    session.close()

    return artista


def mostrar_artistas_db():
    session = Session(engine)

    artistas = session.exec(select(ArtistaID)).all()

    session.close()

    return artistas


def mostrar_artista_db(nombre: str):
    session = Session(engine)

    artista = session.exec(
        select(ArtistaID).where(ArtistaID.nombre == nombre)
    ).first()

    session.close()

    return artista


def actualizar_artista_db(nombre: str, cambios: dict):
    session = Session(engine)

    artista = session.exec(
        select(ArtistaID).where(ArtistaID.nombre == nombre)
    ).first()

    if artista:
        for campo, valor in cambios.items():
            setattr(artista, campo, valor)

        session.add(artista)
        session.commit()
        session.refresh(artista)

    session.close()

    return artista


def eliminar_artista_db(nombre: str):
    session = Session(engine)

    artista = session.exec(
        select(ArtistaID).where(ArtistaID.nombre == nombre)
    ).first()

    if artista:
        session.delete(artista)
        session.commit()

    session.close()

    return artista
