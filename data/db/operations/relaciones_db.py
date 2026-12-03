from collections import defaultdict

from sqlmodel import Session, select

from data.db.db_connection import engine
from models.artista import ArtistaID
from models.cancion import CancionID
from models.playlist import PlaylistID, PlaylistCancion
from models.usuario import UsuarioID


def _datos_base(s):
    canciones = list(s.exec(select(CancionID)).all())
    artistas = list(s.exec(select(ArtistaID)).all())
    playlists = list(s.exec(select(PlaylistID)).all())
    relaciones = list(s.exec(select(PlaylistCancion)).all())
    artista_por_id = {a.id: a for a in artistas}
    canciones_por_id = {c.id: c for c in canciones}
    playlists_por_id = {p.id: p for p in playlists}
    playlists_de_cancion = defaultdict(list)
    canciones_de_playlist = defaultdict(list)
    for relacion in relaciones:
        cancion = canciones_por_id.get(relacion.cancion_id)
        playlist = playlists_por_id.get(relacion.playlist_id)
        if cancion is not None and playlist is not None and cancion.id is not None and playlist.id is not None:
            playlists_de_cancion[cancion.id].append(playlist)
            canciones_de_playlist[playlist.id].append(cancion)
    return {
        "canciones": canciones, "artistas": artistas, "playlists": playlists,
        "artista_por_id": artista_por_id,
        "playlists_de_cancion": dict(playlists_de_cancion),
        "canciones_de_playlist": dict(canciones_de_playlist),
    }


def datos_canciones_db():
    with Session(engine) as s:
        return _datos_base(s)


def datos_artistas_db():
    with Session(engine) as s:
        datos = _datos_base(s)
        canciones_de_artista = defaultdict(list)
        for cancion in datos["canciones"]:
            canciones_de_artista[cancion.artista_id].append(cancion)
        datos["canciones_de_artista"] = dict(canciones_de_artista)
        return datos


def datos_playlists_db():
    return datos_canciones_db()


def artista_detalle_db(identificador):
    with Session(engine) as s:
        datos = _datos_base(s)
        artista = datos["artista_por_id"].get(identificador)
        if not artista:
            return None
        canciones = [c for c in datos["canciones"] if c.artista_id == identificador]
        playlists = []
        vistos = set()
        for cancion in canciones:
            for playlist in datos["playlists_de_cancion"].get(cancion.id, []):
                if playlist.id not in vistos:
                    vistos.add(playlist.id)
                    playlists.append(playlist)
        return {"artista": artista, "canciones": canciones, "playlists": playlists,
                "playlists_de_cancion": datos["playlists_de_cancion"]}


def playlist_detalle_db(identificador):
    with Session(engine) as s:
        datos = _datos_base(s)
        playlist = next((p for p in datos["playlists"] if p.id == identificador), None)
        if not playlist:
            return None
        canciones = datos["canciones_de_playlist"].get(identificador, [])
        incluidas = {c.id for c in canciones}
        return {"playlist": playlist, "canciones": canciones,
                "disponibles": [c for c in datos["canciones"] if c.id not in incluidas],
                "artista_por_id": datos["artista_por_id"],
                "duracion_total": sum(c.duracion for c in canciones)}


def estadisticas_db():
    with Session(engine) as s:
        datos = _datos_base(s)
        usuarios = list(s.exec(select(UsuarioID)).all())
        por_genero = defaultdict(int)
        for cancion in datos["canciones"]:
            genero = getattr(cancion.genero, "value", cancion.genero)
            por_genero[str(genero)] += 1
        cuenta_artistas = defaultdict(int)
        for cancion in datos["canciones"]:
            cuenta_artistas[cancion.artista_id] += 1
        top_artistas = sorted(
            ({"artista": a, "total": cuenta_artistas[a.id]} for a in datos["artistas"]),
            key=lambda x: x["total"], reverse=True)[:5]
        top_playlists = sorted(
            ({"id": p.id, "nombre": p.nombre,
              "total": len(datos["canciones_de_playlist"].get(p.id, []))}
             for p in datos["playlists"]), key=lambda x: x["total"], reverse=True)[:5]
        return {"canciones": len(datos["canciones"]), "artistas": len(datos["artistas"]),
                "playlists": len(datos["playlists"]),
                "usuarios": sum(u.estado == "activo" for u in usuarios),
                "minutos_totales": sum(c.duracion for c in datos["canciones"]) // 60,
                "por_genero": dict(por_genero), "top_artistas": top_artistas,
                "top_playlists": top_playlists}


def buscar_db(texto):
    termino = texto.strip().casefold()
    with Session(engine) as s:
        datos = _datos_base(s)
        artistas = [a for a in datos["artistas"] if termino in a.nombre.casefold()]
        artistas_ids = {a.id for a in artistas}
        canciones = [c for c in datos["canciones"]
                     if termino in c.titulo.casefold()
                     or termino in str(getattr(c.genero, "value", c.genero)).casefold()
                     or c.artista_id in artistas_ids]
        playlists = [p for p in datos["playlists"] if termino in p.nombre.casefold()]
        return {"canciones": canciones, "artistas": artistas,
                "playlists": playlists, "artista_por_id": datos["artista_por_id"]}
