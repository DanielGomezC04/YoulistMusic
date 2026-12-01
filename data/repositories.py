from data.storage import CSVStorage

artistas_csv = CSVStorage(
    "artistas.csv",
    ["nombre", "biografia", "imagen_url"]
)

canciones_csv = CSVStorage(
    "canciones.csv",
    ["titulo", "duracion", "artista_id", "portada_url"]
)
)

generos_csv = CSVStorage(
    "generos.csv",
    ["nombre", "descripcion"]
)

usuarios_csv = CSVStorage(
    "usuarios.csv",
    ["nombre", "correo", "estado"]
)

playlists_csv = CSVStorage(
    "playlists.csv",
    ["nombre", "descripcion", "usuario_id"]
)
