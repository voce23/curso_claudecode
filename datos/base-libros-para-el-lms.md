# Qué libros y qué código sirven para construir el LMS con Django 6 (revisado el 26-dic-2026)

Fuente: `~/Vídeos/VIRAL-1-CLIC/CODE ART/LIBROS-CLAUDE/` (los libros en EPUB y su código en zip: **L5** `django6/Django-6-By-Example-main.zip` y **L6** `DJANGO6-OTRO/Web-Development-with-Django-Third-Edition-main.zip`). Regla: de ahí salen ideas y estructura; el LMS y los videos son creación propia (libros de Packt, uso personal; no copiar ni subir).

## L5 «Django 6 By Example»: el proyecto `educa` (cap. 12 a 19) es el mapa
| Cap. | Qué construye | Para el LMS (Cursosia) |
|---|---|---|
| 12 | App `courses`: **Subject → Course → Module → Content** (texto, archivo, imagen, video con `GenericForeignKey`), `OrderField` para ordenar, login | Base de los modelos: cursos → módulos → lecciones. Nuestras lecciones llevan video (YouTube público o no listado), guía en PDF/EPUB y texto: más simple que `GenericForeignKey` (campos directos en la lección). |
| 13 | CMS del instructor: vistas con *mixins*, formularios y *formsets*, ordenar módulos y contenidos | Área del instructor y panel del dueño (videos 30 en adelante). |
| 13–15 | App `students`: registro, **matrícula** (enroll) en cursos, ver contenido del módulo | Inscripción y progreso. |
| 14 | Renderizado y **caché** | Rendimiento (opcional). |
| 15 | **API REST** con Django REST Framework | Video opcional de API. |
| 16 | **Pruebas con pytest-django** | Las pruebas de cada video (`pytest` en verde antes de entregar). |
| 17–18 | Agente de IA y chat con Channels | Extras opcionales. |
| 19 | **Puesta en línea**: `settings/base.py`, `local.py`, `prod.py`, uWSGI/nginx, Docker, `python-decouple`, PostgreSQL con `psycopg` | Módulo 5 (instalador, ajustes por entorno). |
Versiones del código del libro: `Django~=6.0.9`, `psycopg==3.3.6`, `python-decouple==3.8`, `pytest~=9.1.1`, `pytest-django~=4.14.0`, `Pillow~=12.3.0`. Nuestro LMS ya fija `Django==6.0.11` y `psycopg==3.3.11`.
Ajustes del libro (`INSTALLED_APPS`): `courses`, `students`, más `embed_video`, `rest_framework`, `chat`. Para el LMS: `courses`, `students` (o `inscripciones`), `pagos`, `contenido` (páginas, menús, ajustes del sitio) y `panel`.

## L6 «Web Development with Django» (Bookr): guía por temas
Cap. 1 proyecto y MVT · 2 modelos y migraciones · 3 vistas, URLs y plantillas · 4 y 10 el administrador (clave para el **panel del dueño**) · 5 archivos estáticos · 6–7 formularios y validación · 8 medios y subida de archivos (videos, PDF) · 9 sesiones y autenticación · 11 plantillas avanzadas y vistas basadas en clases · 12 API REST · 13 **generar CSV, PDF y otros archivos** (guías PDF/EPUB descargables) · 14 pruebas · 15 **despliegue** (`SECRET_KEY` fuera del código, `DEBUG`, `ALLOWED_HOSTS`, registros).

## Lo que el LMS necesita y los libros NO traen (hay que diseñarlo)
- **Panel del dueño que edite toda la web** (inicio, páginas, menús, apariencia, FAQ, testimonios, SEO): modelos propios de contenido + admin personalizado (L6 caps. 4 y 10 dan la técnica).
- **Cursos gratis y de pago** con **pago manual por QR/transferencia y comprobante** (en L5 los pagos son con Stripe, que no sirve en Bolivia): modelo `Pedido` con comprobante y aprobación del dueño.
- **Videos de pago no listados** (enlace protegido) y **guía PDF/EPUB por lección**.
- Tareas en segundo plano de Django 6 (sin Celery) para correos y archivos.

## Cómo usarlo en cada video
Antes del `idea.md` de cada video de Django: `grep` del tema en **L5 y L6** (texto en `herramientas/libros-texto/`) **y** mirar el capítulo correspondiente del código en los zip (listar con `unzip -l`, leer con `unzip -p`, sin extraer al proyecto). Anotar en «Fuentes» qué se tomó como idea de cada libro.
