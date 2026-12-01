
import uuid
import os
from data.db.supabase_connection import supabase

BUCKET = os.getenv("SUPABASE_BUCKET")


def subir_imagen(archivo, carpeta: str):
    extension = archivo.filename.split(".")[-1]
    nombre_archivo = f"{uuid.uuid4()}.{extension}"
    ruta = f"{carpeta}/{nombre_archivo}"

    contenido = archivo.file.read()

    supabase.storage.from_(BUCKET).upload(
        path=ruta,
        file=contenido,
        file_options={"content-type": archivo.content_type}
    )

    url = supabase.storage.from_(BUCKET).get_public_url(ruta)

    return url
