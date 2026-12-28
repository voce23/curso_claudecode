# Videos por grabar (fase «solo la app», desde el 28-dic-2026)

El creador aprobó construir la app completa (etapas 34 a 58) y grabar los videos después, desde las etiquetas `video-NN` del LMS. Cada etapa deja aquí una nota: qué se hizo, lo real que salió y lo que hay que mostrar. Al grabar: leer los libros y la documentación oficial, hacer la práctica en un clon limpio de la etiqueta anterior y entregar las cinco partes (video, guía PDF/EPUB, TXT, código ya hecho, servidor).

## 34 · Descargas protegidas de PDF y EPUB — código hecho el 28-dic-2026 (etiqueta `video-34`)
- **Qué hay:** `descargar_guia` en `cursos/views.py`, dos direcciones por lección (`.../guia/pdf/` y `.../guia/epub/`), botones en `leccion.html`, estilos `.guias`, `tests/test_descargas.py` (17 pruebas), fixtures `alumno` y `alumno_en_sesion` en `conftest.py`. 209 pruebas en total.
- **Libro:** L6 cap. 8 («Serving files that require authentication»: `FileResponse` + `is_anonymous`; el libro lanza `PermissionDenied`, aquí se usa `login_required` para llevar a entrar y volver) y cap. 13 (`Content-Disposition: attachment`). `FileResponse(m.file_field.open())` es lo que recomienda el libro.
- **Decisión:** hoy baja la guía cualquiera con sesión; se endurece en las etapas 39–40 (inscrito / pago aprobado).
- **Mutaciones (todas detectadas):** sin `login_required`; sin comprobar que la lección sea del curso; sin ocultar borradores; sin capturar el archivo faltante; sin `as_attachment`; sin validar el formato; enlace visible para anónimos.
- **Real en Chrome (base temporal, guía 31 real):** anónimo ve «Para descargar la guía, inicia sesión» y 0 enlaces de descarga; pedir `/guia/pdf/` sin sesión termina en `/entrar/?next=/cursos/curso-de-prueba/leccion/1/guia/pdf/`; entrar desde el enlace vuelve a la lección; el PDF (1.353.809 B) y el EPUB bajan con nombre `guia-bienvenida.pdf/.epub` e idénticos (`cmp`) al original; `docx`, otra lección y `/media/…` dan 404.
- **No probado:** una descarga real en el servidor (no hay una guía subida allí); archivos grandes por nginx; Windows/Mac. Ojo: Django no borra el archivo viejo al cambiar la guía.
