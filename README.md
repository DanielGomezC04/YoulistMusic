# YoulistMusic

Aplicación FastAPI para organizar una biblioteca musical. La interfaz usa Jinja2 y Bulma; los datos viven en PostgreSQL (Neon), las imágenes se guardan en Supabase Storage y la aplicación se despliega en Render.

## Esquema actual

```mermaid
erDiagram
    Artista ||--o{ Cancion : interpreta
    Cancion }o--o{ Playlist : contiene
    Usuario {
        int id PK
        string nombre
        string correo
        string estado "activo o inactivo; borrado lógico"
    }
    Artista {
        int id PK
        string nombre
        string biografia
        string imagen_url
    }
    Cancion {
        int id PK
        string titulo
        int duracion
        string genero "enum GeneroMusical"
        int artista_id FK
        string portada_url
    }
    Playlist {
        int id PK
        string nombre
        string descripcion
    }
    PlaylistCancion {
        int playlist_id PK, FK
        int cancion_id PK, FK
    }
```

Cada canción pertenece a un artista y puede estar en varias playlists. El género usa `GeneroMusical`. Desactivar un usuario cambia su estado a `inactivo` sin borrar el registro. La interfaz presenta esas relaciones en ambas fichas y en los listados.

## Rutas web

| Método | Ruta | Vista |
|---|---|---|
| GET | `/` | Dashboard con totales y gráficas |
| GET | `/biblioteca/canciones` | Canciones, artista y playlists asociadas |
| GET | `/biblioteca/artistas` | Artistas y canciones |
| GET | `/biblioteca/artistas/{artista_id}` | Ficha, canciones y playlists del artista |
| GET | `/biblioteca/playlists` | Playlists y canciones |
| GET | `/biblioteca/playlists/{playlist_id}` | Ficha, duración y edición de canciones |
| GET | `/biblioteca/usuarios` | Usuarios activos |
| GET | `/buscar?q=` | Búsqueda global |

La API mantiene sus routers `/canciones`, `/artistas`, `/playlists` y `/usuarios`.

## Variables de entorno

| Variable | Uso |
|---|---|
| `DATABASE_URL` | Conexión de PostgreSQL en Neon |
| `SUPABASE_URL` | URL del proyecto Supabase |
| `SUPABASE_KEY` | Clave del servicio de almacenamiento |
| `SUPABASE_BUCKET` | Bucket de imágenes |

Configúralas en el entorno local o en la configuración del servicio de Render. No subas secretos al repositorio.

## Desarrollo local

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload
```

Abre `http://127.0.0.1:8000`; la documentación interactiva de la API está en `/docs`.
