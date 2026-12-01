
from sqlmodel import Session, select

from data.db.db_connection import engine
from models.genero import GeneroBase, GeneroID


def crear_genero_db(nuevo_genero: GeneroBase):
    session = Session(engine)

    genero = GeneroID.model_validate(nuevo_genero)

    session.add(genero)
    session.commit()
    session.refresh(genero)
    session.close()

    return genero


def mostrar_generos_db():
    session = Session(engine)

    generos = session.exec(select(GeneroID)).all()

    session.close()

    return generos


def mostrar_genero_db(genero_id: int):
    session = Session(engine)

    genero = session.get(GeneroID, genero_id)

    session.close()

    return genero


def actualizar_genero_db(genero_id: int, cambios: dict):
    session = Session(engine)

    genero = session.get(GeneroID, genero_id)

    if genero:
        for campo, valor in cambios.items():
            setattr(genero, campo, valor)

        session.add(genero)
        session.commit()
        session.refresh(genero)

    session.close()

    return genero


def eliminar_genero_db(genero_id: int):
    session = Session(engine)

    genero = session.get(GeneroID, genero_id)

    if genero:
        session.delete(genero)
        session.commit()

    session.close()

    return genero
