# Acuerdos con el creador (curso «Proyectos con Claude Code»)

Resumen de todo lo acordado, al 26-dic-2026. Los detalles viven en `ESTADO.md`, `METODO-PRINCIPIANTE.md`, `datos/lista-de-videos.md` y el README del proyecto de la plataforma. **Aquí no hay contraseñas ni claves.**

## El curso
- Tres partes: **Parte 1** Primeros pasos (módulo 0, videos 1-8, hecho) · **Parte 2** «Creando una plataforma de cursos online con Django 6» (módulos 1-6, videos 9-64) · **Parte 3** Claude Code a fondo (módulos 7-11, videos 65-92). Los módulos se numeran seguidos (0 a 11) y los videos por orden de publicación.
- Formato de cada video: el del **video 3** (principiante absoluto, analogías, «qué debes ver», «si algo sale mal», práctica y siguiente video); 8 minutos o más (si la voz queda corta, pantalla final de 12 s); **el guion lo aprueba el creador antes de la voz**.
- **Regla de oro:** consultar todos los libros (L1 a L6) y la documentación oficial antes de cada guion; `idea.md` con su tabla de fuentes; comandos probados de verdad; creación propia.
- **Todas las reglas de oro reunidas: `REGLAS-DE-ORO.md`** (libros y documentación, entrega verificada, prohibido mentir, seguridad, golpes, formato viral, graphify, imágenes y miniaturas).
- Cada video lleva su `comandos/NN.txt`, su guía `guias/NN.md` (PDF y EPUB), miniaturas y textos para YouTube y Facebook.

## La plataforma (Parte 2)
- **Local primero, remoto al final:** se construye y prueba en la computadora del creador (módulos 1-4) y se publica en remoto en el módulo 5, con **un instalador** (script que prepara el servidor y publica/actualiza con un comando).
- **Proyecto independiente:** `~/Documentos/PROYECTOS/plataforma-cursos-django/lms/` (repositorio de Git privado, entorno virtual, base de datos, pruebas y `.env` propios; los videos solo lo leen).
- Dominio local: **cursosia.test**. Hosting remoto: **BanaHosting** (confirmar VPS con Debian y acceso root). Cobro: **QR y transferencia** por ahora. Videos de las lecciones: **YouTube público (gratis) y no listado (pago)**.
- Seis videos «puente» de Claude Code dentro del proyecto (sesión, CLAUDE.md, modo Plan, verificar, deshacer con Git, cuando Claude se equivoca).

## Tres entregables por video (Parte 2)
1. **El código del LMS** de ese paso (commit y etiqueta `video-NN`). 2. **La prueba ejecutada de verdad antes de entregar** (`check`, migraciones, `pytest`, uso real; `pruebas.md`). 3. **El video**, hecho sobre ese código ya probado.
- **Las prácticas las ejecuta Claude** (carpeta, entorno y base limpios) hasta que funcionen; el creador solo revisa. Solo se le pide lo que solo él puede dar: contraseña de `sudo`, un permiso, o una acción en su cuenta (GitHub, servidor, dominio, cobros).

## Cierre de cada video terminado (siempre)
1. **GitHub:** commit y push de (a) el proyecto del video en CODE ART, (b) el material del curso (`curso-claude-code-web`: lista, guías, guion, ESTADO), y (c) **el código del LMS con su etiqueta `video-NN`** en el repositorio privado de la plataforma.
2. **Graphify:** `graphify update .` y `save-result` con lo aprendido, en CODE ART; y, para el LMS, su propio grafo dentro de `lms/` (independiente).
3. **Memoria de Claude:** actualizar lo hecho, lo pendiente y lo que el creador acordó.
4. Avisar al creador: el video, el enlace a la etiqueta del código con cómo ejecutarlo, y el informe de pruebas.

## Contraseñas y claves
- Las contraseñas que el creador da en el chat (por ejemplo, la de `sudo` o la propuesta para la base de datos local) **no se guardan en archivos, Git ni memoria**; se usan solo en el momento. La de la base de datos local va únicamente en el `.env` del LMS (que no se sube). Se le recomienda cambiarlas después.
- Nunca se publica ni se envía nada en nombre del creador sin su permiso.

## Panel del dueño (26-dic-2026)
- Todo el LMS debe poder administrarse desde un **panel de administración por el dueño** (cursos, módulos, lecciones, archivos, usuarios y roles, pedidos y pagos, inscripciones, correos, textos legales, ajustes del sitio, copias). Es requisito de cada video de la Parte 2: lo que se construye se registra también en el panel.
- Prototipo visual aprobado como boceto: https://claude.ai/artifact/1SBW4aaStRZSC2nKtKehXx (mapa, tablas, 6 pantallas y el panel del dueño).
- **Panel completo (26-dic-2026, «eso tiene que ser completo, editable toda la web desde ese panel»):** el panel del dueño edita TODA la web, no solo los cursos: página de inicio (portada, secciones ordenables), páginas (Nosotros, Contacto…), menús, pie de página, banners y avisos, preguntas frecuentes, testimonios, apariencia (logo, colores), SEO y redes, imágenes, correos, textos legales y ajustes. Nada de la web queda fijo en el código. **Aprobado por el creador (26-dic, «sí hazlo»): 3 videos nuevos en el módulo 3: 36 «El panel del dueño», 37 «Editar la web desde el panel: inicio, páginas y menús», 38 «Apariencia y ajustes desde el panel» (logo, colores, pie, avisos, FAQ, testimonios, SEO). La lista pasa a 92 clases (los videos desde el 36 antiguo suben 3 números).**

## La guía (PDF y EPUB) es un tutorial para principiantes absolutos (27-dic-2026)
Palabras del creador: «el pdf y epub está muy bien pero sería bueno mejorar: como esto va a ser usado por personas que son principiantes absolutos en Claude y Django, sería bueno hacer como un tutorial, aumentando más explicación sencilla o los conceptos de cada cosa que se describe; eso serviría al visitante para que lo entienda mucho más sin hacer esfuerzo».
- **Desde el video 20, cada guía `guias/NN.md` se escribe como tutorial** (modelo: `guias/20.md`, 17 páginas en PDF): (1) «Antes de empezar: las ideas en palabras sencillas» con analogías y tablas; (2) un mapa de qué cambia (antes/después y árbol de carpetas); (3) cada paso con el mismo orden: **qué vamos a hacer y por qué → cómo se hace → qué significa cada parte (línea por línea, con tablas) → qué debes ver**; (4) cajas «Idea clave»; (5) «Cómo funciona por dentro» (el recorrido completo, paso a paso); (6) errores con **qué ves, por qué pasa y cómo se arregla**; (7) glosario ampliado; (8) práctica y repaso con respuestas; (9) fuentes.
- Cada palabra técnica se explica donde aparece (qué es, para qué sirve, una analogía) y los bloques de código llevan debajo su explicación.
- `construir.mjs` ya entiende bloques de código (```), código en línea (`así`), `###`, tablas y listas; las guías 1 a 19 también salen mejor formateadas por eso.
- **HECHO el 27-dic-2026:** el creador aprobó el formato («excelente, me gusta lo que explica en el tutorial, actualiza los otros») y se reescribieron **las guías 1 a 19** con él (de ~1.300 a ~2.000-3.000 palabras cada una; PDF de 6 a 12 páginas). No se cambió ningún video ni dato: se conservaron los comandos, versiones y resultados probados, y se agregaron las explicaciones. Cada guía nueva desde el video 21 se escribe así desde el principio.

## El repositorio del LMS lleva el material de cada video (27-dic-2026)
Pedido del creador: «sube todo el proyecto desde el video 1». Se agregó `lms/curso/` (guías, comandos y prácticas de los videos 1 a 20, con un índice) en https://github.com/voce23/cursosia-test (commit `c06746e`). **En cada video nuevo:** copiar `guias/NN.md` y `comandos/NN.txt` a `lms/curso/`, sus archivos de práctica a `curso/practicas/` si los hay, agregar la fila al índice de `curso/README.md`, y hacer `git push origin main --tags`. No son rutas ni código hacia otros proyectos: el LMS sigue siendo independiente.
