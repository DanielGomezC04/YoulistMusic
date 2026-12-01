
from sqlmodel import Session, select

from data.db.db_connection import engine
from models.playlist import PlaylistBase, PlaylistID, PlaylistCancion
from models.cancion import CancionID


def crear_playlist_db(nueva_playlist: PlaylistBase):
    session = Session(engine)

    playlist = PlaylistID.model_validate(nueva_playlist)

    session.add(playlist)
    session.commit()
    session.refresh(playlist)
    session.close()

    return playlist


def mostrar_playlists_db():
    session = Session(engine)

    playlists = session.exec(select(PlaylistID)).all()

    session.close()

    return playlists


def mostrar_playlist_db(playlist_id: int):
    session = Session(engine)

    playlist = session.get(PlaylistID, playlist_id)

    session.close()

    return playlist


def actualizar_playlist_db(playlist_id: int, cambios: dict):
    session = Session(engine)

    playlist = session.get(PlaylistID, playlist_id)

    if playlist:
        for campo, valor in cambios.items():
            setattr(playlist, campo, valor)

        session.add(playlist)
        session.commit()
        session.refresh(playlist)

    session.close()

    return playlist


def eliminar_playlist_db(playlist_id: int):
    session = Session(engine)

    playlist = session.get(PlaylistID, playlist_id)

    if playlist:
        canciones = session.exec(
            select(PlaylistCancion).where(
                PlaylistCancion.playlist_id == playlist_id
            )
        ).all()

        for relacion in canciones:
            session.delete(relacion)

        session.delete(playlist)
        session.commit()

    session.close()

    return playlist


def agregar_cancion_playlist_db(playlist_id: int, cancion_id: int):
    session = Session(engine)

    playlist = session.get(PlaylistID, playlist_id)
    cancion = session.get(CancionID, cancion_id)

    if not playlist or not cancion:
        session.close()
        return None

    relacion_existente = session.get(
        PlaylistCancion,
        (playlist_id, cancion_id)
    )

    if relacion_existente:
        session.close()
        return None

    relacion = PlaylistCancion(
        playlist_id=playlist_id,
        cancion_id=cancion_id
    )

    session.add(relacion)
    session.commit()
    session.close()

    return relacion


def quitar_cancion_playlist_db(playlist_id: int, cancion_id: int):
    session = Session(engine)

    relacion = session.get(
        PlaylistCancion,
        (playlist_id, cancion_id)
    )

    if relacion:
        session.delete(relacion)
        session.commit()

    session.close()

    return relacion


def mostrar_canciones_playlist_db(playlist_id: int):
    session = Session(engine)

    canciones = session.exec(
        select(CancionID)
        .join(
            PlaylistCancion,
            CancionID.id == PlaylistCancion.cancion_id
        )
        .where(PlaylistCancion.playlist_id == playlist_id)
    ).all()

    session.close()

    return canciones
