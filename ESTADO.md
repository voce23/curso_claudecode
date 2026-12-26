# ESTADO del curso «Claude Code de cero a profesional» (léelo primero al volver)

Curso **aparte** del de «Claude de cero a profesional» (`~/Documentos/PROYECTOS/curso-claude-web/`, pausado tras el video 7). No se mezclan carpetas, listas, sitios ni memoria. Sitio local: http://curso-claude-code.test/ (Valet; `valet link curso-claude-code` desde `sitio/`; icono `~/Escritorio/Claude-Code-curso.desktop`). Ver `LEEME.md`.

## Estructura en dos partes (26-dic-2026, «cada cosa en su lugar»)
- **Parte 1: Aprender Claude Code** (módulos 0 a 5, videos 1 a 42): solo Claude Code, de cero a profesional, con ejercicios pequeños. M0 antes de empezar (1-8) · M1 control y seguridad (9-16) · M2 memoria y reglas, incluye graphify (17-22) · M3 flujo profesional (23-30) · M4 ampliar Claude Code (31-39) · M5 Claude Code a nivel profesional: paralelo, Agent SDK y hábitos (40-42).
- **Parte 2: El proyecto con Django 6** (módulos 6 a 11, videos 43 a 76): **después** de aprender Claude Code. M6 Python y la web mínimos (43-47) · M7 proyecto 1, la base (48-54) · M8 proyecto 2, la plataforma (55-62) · M9 pagos y negocio (63-65) · M10 calidad y publicación en línea (66-73) · M11 cierre profesional: Claude Code en el CI, API REST opcional y qué sigue (74-76).
- Criterio: lo de Python/web/Django va solo en la Parte 2; lo de Claude Code (incluido «Leer código que no escribiste», worktrees y Agent SDK) va solo en la Parte 1. El sitio local las muestra con su encabezado (`## Parte N: título|nota` en `datos/lista-de-videos.md`).

## Decisiones del creador (25-dic-2026)
- **Para YouTube y Facebook** (público; no es solo familia). Por eso: todo verificado, ejemplos propios, «no es material oficial de Anthropic», voz de IA avisada, música libre con crédito, sin copiar los libros (los de Packt son de uso personal: de ellos salen ideas, no texto).
- **Meta:** aprender Claude Code de cero a profesional (el creador usa Claude Code en VS Code y su terminal, Debian 13).
- **Stack: DJANGO 6 + PostgreSQL (cambio del 26-dic-2026; antes se había elegido Next.js).** Motivos: el panel de administración, las cuentas, los formularios, la subida de archivos y la seguridad básica ya vienen incluidos; una sola aplicación y un solo lenguaje (Python); se parece a Laravel (que el creador conoce); se publica fácil en Debian con gunicorn + nginx; y encontró el libro principal del proyecto (L5). Plantillas de Django + Tailwind; API REST con Django REST Framework como video opcional (75). Next.js queda descartado (podría volver como frontend aparte, solo opcional). Videos de cursos de pago: archivos privados con enlaces firmados; los gratis pueden ir en YouTube.
- **Proyecto final (un solo hilo en todo el curso):** plataforma de cursos en línea con cursos **gratis y de pago**; cada lección con **su video, su contenido escrito, y PDF y EPUB descargables**. Se trabaja en local (con Valet como proxy) y al final se publica en remoto (servidor y dominio: se decide en el módulo 9; es un gasto suyo). Su sitio local de cursos (este) es el prototipo.
- **Cada video:** consultar los **3 libros + la documentación oficial de Claude Code** (code.claude.com) y crear contenido propio; si el creador encuentra otro libro, lo suma a la biblioteca de consulta. Verificar siempre lo oficial antes de nombrar una función o un botón (Claude Code cambia rápido).
- **Imagen de los videos:** el mismo estilo CODE ART 2D, pero con **terminal y código reales**: se ejecutan los comandos de verdad en un proyecto de demostración, se copia lo que sale y se dibuja (nada inventado; se avisa si se resume).
- **Pipeline:** igual que el otro curso: libros + docs → `idea.md` → guion (golpes, pasada del espectador aburrido) → **el creador aprueba** → voz una sola vez → escenas → sonido → render 60 fps → `media/NN.mp4` + `guias/NN.md` → `node construir.mjs` → avisarle para revisar → graphify → memoria. Los videos viven en CODE ART `proyectos/` con nombre `…-code-NN-…`.
- **Términos técnicos:** se nombran tal cual y se explican en palabras simples (aquí hay muchos: prompt, CLAUDE.md, plan mode, hook…); van en «Palabras nuevas» de la guía.
- **Herramientas del entorno (25-dic):** Node 24, git, psql 17 (cliente; servicio PostgreSQL no activo), Valet; **no hay Docker** (se instala en el módulo 9 o antes si hace falta).

## Herramienta de trabajo del curso
- **VS Code con su terminal integrada** (más Claude Code en la terminal y con su extensión) es el entorno de todo el curso (el creador usa Claude Code en VS Code y su terminal, Debian 13). Videos 3 (instalar), 4 (VS Code y su terminal sin miedo) y 6 (Claude Code dentro de VS Code); todas las demos usan esa terminal.

## Biblioteca de consulta (los libros del curso)
- **L1** Claude Code for Non-Programmers (Vikas Sah) · **L2** Build with Claude Code (Taeho Jo y Aemal Sayer) · **L3** Learn Claude AI by Building 9 Projects (Bogdan Vaida; sobre todo privacidad y cumplimiento) · **L4** *Learn React with TypeScript, 3.ª ed.* (Carl Rippon, Packt; agregado el 26-dic): EPUB y código en `CODE ART/LIBROS-CLAUDE/libro.typescript/`. Capítulos: 1 React, 2 TypeScript, 3 Hooks, 4 Estilos, 5 Componentes de servidor y de cliente, **6 App de varias páginas con Next.js**, **7 Datos en el servidor y funciones de servidor (mutaciones)**, 8 Datos en el cliente con TanStack Query, 9 Formularios, 10 Estado, 11 Componentes reutilizables, 12 Pruebas con Vitest. Úsalo en los módulos 3, 6 y 7 (Next.js, TypeScript, formularios, pruebas).
- **L5** *Django 6 By Example, 6.ª ed.* (Antonio Melé, Sarah Abderemane y Juliana Nicacio; Packt, nov-2026; 782 páginas): **libro principal del proyecto**. EPUB y código en `CODE ART/LIBROS-CLAUDE/django6/`. Capítulos: 1-3 blog, 4-7 sitio social y cuentas, 8-10 tienda con pagos y pedidos, 11 internacionalización, **12 plataforma de e-learning**, **13 sistema de gestión de contenidos**, 14 renderizado y caché, **15 API (DRF)**, **16 pruebas con pytest**, 17 agente de IA, 18 chat, **19 puesta en línea**. Úsalo en los módulos 3, 6, 7, 8 y 9. L4 (React con TypeScript) queda de apoyo opcional.
- Candidatos aún sin bajar: *Web Development with Django 6, 3.ª ed.* (referencia por temas: formularios, archivos, administración, despliegue), *Django 5 By Example* (el creador ya tiene la v5; para el curso se usa la 6). *Full-Stack React, TypeScript, and Node* está en pre-venta (esperar).
- Texto extraído para consultar (NO se sube a GitHub): `herramientas/libros-texto/` (L1–L5). Los libros son de Packt, uso personal.

## Reglas de guardado (25-dic-2026, «es importante»)
- **GitHub:** todo lo del curso se guarda en repositorios de GitHub (privados mientras se hace): (a) el material del curso (`curso-claude-code-web`: lista, guías, guiones, herramientas; NUNCA `media/*.mp4`, `sitio/` ni `libros-texto/`, que son de Packt), (b) el proyecto del curso (la plataforma), con un commit al final de cada video y una etiqueta (tag) al final de cada módulo, y (c) CODE ART (copia de seguridad; cuidado con las claves). Se enseña en el video 8 («Guardar tu trabajo en GitHub»).
- **Graphify:** (regla de oro del creador) al empezar cada video, `graphify query`; al entregarlo, `graphify update .` y `graphify save-result` (en CODE ART y en la carpeta del proyecto de la plataforma una vez exista). Se enseña en el video 22.
- **Antes de empujar nada a GitHub:** el creador confirma cuenta, repos privados y su nombre/correo para los commits; nunca claves, `.env`, PEGA-AQUI-* ni libros en un repo.

## GitHub (26-dic-2026): configurado y subido
- Cuenta `voce23`. Llave SSH propia: `~/.ssh/id_ed25519_voce23` con alias `github-voce23` en `~/.ssh/config` (la llave vieja `id_ed25519_github` es solo del repo aulacursos-codigo). Remotos: `git@github-voce23:voce23/curso_claudecode.git` (material del curso; **aparece público**: el creador decide si lo pone privado) y `git@github-voce23:voce23/code_art.git` (CODE ART; privado; commit 8ad633a, ~295 MB comprimidos). Identidad de commits (solo en esos repos): `voce23` / `voce23@users.noreply.github.com`.
- Para subir: `git add -A && git commit -m "…" && git push` desde cada carpeta. CODE ART excluye `LIBROS-CLAUDE/`, `salida/`, videos, claves y copias fechadas del grafo. Los videos (salida ~17 GB, proyectos ~20 GB) NO caben en GitHub: necesitan copia en disco externo.

## Hecho
- Carpeta, lista de 76 videos (`datos/lista-de-videos.md`), sitio local y icono.
- **Video 1 «Qué es Claude Code (y qué no es)»: HECHO el 26-dic** (4:38, final 60 fps, guía `guias/01.md` con PDF/EPUB; proyecto `CODE ART/proyectos/2026-12-26-curso-code-01-…`). En el sitio: /video/01/. Falta su revisión por el creador (oír «Yango»). 
- **Video 2 «Planes, costos y límites»: HECHO el 26-dic** (4:13, final 60 fps, guía `guias/02.md`; /video/02/). **Siguiente: video 3 «Instalar todo en Debian».** El video 3 debe enseñar a comprobar la variable ANTHROPIC_API_KEY en un solo comando (promesa del video 2).

## Siguiente
- **Video 1** «Qué es Claude Code (y qué no es)»: consultar libros + docs, escribir `idea.md` y guion, presentarlo al creador para su visto bueno.
- Preguntas abiertas: ninguna por ahora.

## Pendiente largo plazo
- Antes de publicar el curso: reverificar todo con la documentación oficial vigente, aclarar que no es oficial, revisar música y voz (etiqueta de IA), y una pasada legal (no es asesoría legal).
- Módulo 8: investigar qué pasarela de pago funciona en Bolivia antes de grabarlo.

## Publicación (26-dic-2026)
Videos 1 y 2 preparados para YouTube y Facebook en `CODE ART/salida/<proyecto>/youtube/` (3 miniaturas A/B/C, título, descripción con capítulos y fuentes, etiquetas, comentario fijado) y `facebook/` (portada vertical 1080×1920, texto, comentario). Las miniaturas se dibujan con `herramientas/miniaturas.mjs` y `video/miniaturas.js` de cada proyecto. El creador los sube él mismo (nada se publica solo). Falta: sus decisiones (título, miniatura principal) y las capturas de estadísticas a 24-48 h y 7 días.

## Canal de YouTube (26-dic-2026)
Canal nuevo **«Proyectos con Claude Code»** (@ProyectosConClaudeCode), eslogan «Para principiantes, paso a paso»: el curso es solo su primera serie; después vienen proyectos (web, apps, automatizaciones), novedades y trucos, sin salir del nicho Claude Code. Kit en `canal/` (banner, foto, marca de agua, `CANAL.md`). Lo crea el creador desde youtube.com/account → «Crear un canal» (ya tiene 4 canales: Maps That Reveal The World, Diabetes en Mapas, Mapas que revelan el mundo, The Real Math).

## Dónde nos quedamos (26-dic-2026, fin del día)
- **Hechos:** videos 1 y 2 (en el sitio local, con guía PDF/EPUB); miniaturas A/B/C, textos de YouTube y portadas/textos de Facebook de los dos (en `CODE ART/salida/<video>/youtube|facebook/`); kit del canal en `canal/` (`CANAL.md`, banner, foto, marca de agua).
- **Canal:** «Proyectos con Claude Code» (@ProyectosConClaudeCode), «Para principiantes, paso a paso». El creador lo estaba creando en YouTube (ya tiene 4 canales en la cuenta). Última cosa: **no le dejaba subir la miniatura**; lo más probable es que falte **verificar el teléfono** (youtube.com/verify, dentro del canal nuevo). También debe subir el banner nuevo (reajustado para que no se corte) y llenar «Configuración predeterminada» (título vacío, descripción base, visibilidad privada, categoría Educación, español).
- **Pendiente del creador:** crear/terminar el canal y verificarlo; subir los videos 1 y 2; decidir si el repositorio `curso_claudecode` (hoy público) se enlaza o pasa a privado; revisar la pronunciación «Yango» (Django); correo de contacto del canal.
- **Siguiente trabajo:** video 3 «Instalar todo en Debian: Node, Git, VS Code y Claude Code» (con salida real de la terminal y la comprobación de `ANTHROPIC_API_KEY` en un solo comando, promesa del video 2); luego tráiler del canal (30-45 s) si lo pide.

## Duración (26-dic-2026)
**Cada video del curso dura 8 minutos o más** (8 a 10, sin relleno): el creador lo había dicho (razón: **monetizar**; los anuncios en medio del video solo entran en videos de 8 minutos o más) y los videos 1 (4:37) y 2 (4:13) salieron cortos. Desde el video 3 se cumple. Decisión (26-dic): los videos 1 y 2 se quedan como están; desde el 3 todos duran 8 minutos o más.

- **Video 3 «Instalar todo en Debian»: HECHO el 26-dic** (9:03, final 60 fps, guía `guias/03.md`; /video/03/). Primer video de 8+ min. **Siguiente: video 4 «VS Code y su terminal, sin miedo».** Falta: miniaturas/textos de YouTube y Facebook del 3 (no hechos) y su revisión.

## Cambio de rumbo del video 3 (26-dic-2026)
El creador: el video 3 es «muy complicado»; los videos deben ser **entendibles por un principiante absoluto** (eso es lo importante; **el tiempo es lo de menos, hasta 30 minutos**). Se rehace el video 3 (v2): sin Node, un solo camino, analogías, comandos de práctica, cada paso con «qué debes ver». Además, **cada video lleva un archivo `comandos/NN.txt` descargable** (botón «Comandos (TXT)» junto al PDF y el EPUB; ya hechos 01, 02 y 03). Los siguientes videos se escriben así desde el guion: un principiante que nunca vio una terminal debe poder seguirlos.

- **Video 3 v2 (principiante absoluto): HECHO el 26-dic** (12:58, final 60 fps; guía y TXT; /video/03/). Reemplazó a la v1 (9:03, descartada). Windows y Mac: rótulo en pantalla + comandos en el TXT/guía. **Siguiente: video 4 «VS Code y la terminal a fondo».** Falta: miniaturas/textos de YouTube y Facebook del 3 y su revisión.

## Método aprobado (26-dic-2026)
El creador aprobó el video 3 v2 y dijo: «este método vamos a usar en los siguientes videos». Está escrito en `METODO-PRINCIPIANTE.md` (leerlo antes de cada guion): gancho al principiante, ejemplos de la vida diaria, un solo camino por paso, «qué debes ver», palabras sencillas, errores típicos uno por uno, TXT de comandos, guion para leer aprobado antes de la voz.

## Biblioteca de consulta: libro nuevo L6 (26-dic-2026)
- **L6** *Web Development with Django 6, 3.ª ed.* (Chris Guest, Ben Shaw, Saurabh Badhwar y Bharath Chandra K S; Packt, marzo de 2026; 15 capítulos con ejercicios y código): EPUB y zip de código en `CODE ART/LIBROS-CLAUDE/DJANGO6-OTRO/`. Texto extraído en `herramientas/libros-texto/L6_*.txt` (no se sube a GitHub; son libros de Packt, uso personal).
- **Regla del creador (26-dic): «debes usar todos los libros que te envíe, de acuerdo al caso o necesidad».** Antes de cada guion se consulta la biblioteca completa (L1 a L6 y los que lleguen) y se usa lo que corresponda al tema; de todos salen ideas y el video es creación propia (nada copiado).
- Mapa útil de L6 para la Parte 2 (proyecto con Django 6): cap. 1 proyecto, MVT y vistas (M6-M7) · 2 modelos y migraciones (M7) · 3 vistas, URLs y plantillas · 4 y 10 el administrador (M7-M8) · 5 archivos estáticos · 6 y 7 formularios y validación (M8) · 8 medios y subida de archivos (videos y PDF de las lecciones) · 9 sesiones y autenticación (cuentas, cursos de pago) · 11 plantillas avanzadas y vistas basadas en clases · 12 API REST (video 75) · **13 generar CSV, PDF y otros archivos binarios (PDF y EPUB descargables de cada lección)** · 14 pruebas (M10) · 15 despliegue (M10).
- Por tema: L5 (Django 6 By Example) es el libro principal del proyecto (tienda, pagos, e-learning, CMS, API, pruebas, despliegue); L6 es la guía por temas con ejercicios paso a paso (ideal para los videos de principiantes de Django). L1-L3 para Claude Code; L4 para JavaScript/frontend si hace falta.

## REGLA DE ORO del curso (26-dic-2026)
«El uso de los libros y la página oficial de Claude Code es nuestra regla de oro.» Cada video: consultar toda la biblioteca (L1-L6 y los que lleguen, según el caso) y la documentación oficial (code.claude.com y lo oficial de cada herramienta); ideas y datos de ahí, video de creación propia; `idea.md` con su tabla «Fuentes»; comandos probados de verdad. Está en `AGENTS.md` de CODE ART y en `METODO-PRINCIPIANTE.md`.

- **Video 4 «VS Code y la terminal a fondo»: HECHO el 26-dic** (10:18, final 60 fps; guion aprobado; guía `guias/04.md` + PDF/EPUB; `comandos/04.txt`; /video/04/). Falta: miniaturas/textos de YouTube y Facebook del 3 y del 4, y su revisión. **Siguiente: video 5 «Tu primera sesión con Claude Code»** (método + regla de oro: todos los libros y docs, idea.md con Fuentes, guion para leer aprobado antes de la voz).
- **Video 4: APROBADO (26-dic).** **Video 5 «Tu primera sesión con Claude Code»: HECHO el 26-dic** (guion aprobado; 8:51, final 60 fps; guía `guias/05.md` + PDF/EPUB; `comandos/05.txt`; /video/05/). Falta: miniaturas/textos de YouTube y Facebook de los videos 3, 4 y 5, y su revisión. Hallazgo: en v2.1.283+ el modo inicial es `auto`; el video arranca con `claude --permission-mode manual`. **Siguiente: video 6 «Claude Code dentro de VS Code».**
- **Video 6 «Claude Code dentro de VS Code»: HECHO el 26-dic** (guion aprobado; 8:31, final 60 fps; guía `guias/06.md` + PDF/EPUB; `comandos/06.txt`; /video/06/). Falta: miniaturas/textos de YouTube y Facebook de los videos 3 a 6, y su revisión. Hallazgos: la extensión no agrega `claude` a la terminal; el panel arranca en modo Auto. **Siguiente: video 7 «Seguridad desde el día uno».**
- **Video 7 «Seguridad desde el día uno»: HECHO el 26-dic** (guion aprobado; 8:03 con pantalla final; final 60 fps; guía `guias/07.md` + PDF/EPUB; `comandos/07.txt`; /video/07/). Falta: miniaturas/textos de YouTube y Facebook de los videos 3 a 7, y su revisión. **Siguiente: video 8 «Guardar tu trabajo en GitHub».**
- **Video 8 «Guardar tu trabajo en GitHub»: HECHO el 26-dic** (guion aprobado; 9:31 con pantalla final; final 60 fps; guía `guias/08.md` + PDF/EPUB; `comandos/08.txt`; /video/08/). Con esto termina el **Módulo 0** (videos 1-8). Falta: miniaturas/textos de YouTube y Facebook de los videos 3 a 8, y su revisión. **Siguiente: video 9 «Cómo funciona una sesión: contexto, /clear y /compact»** (Módulo 1).
