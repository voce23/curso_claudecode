# ESTADO del curso «Claude Code de cero a profesional» (léelo primero al volver)

Curso **aparte** del de «Claude de cero a profesional» (`~/Documentos/PROYECTOS/curso-claude-web/`, pausado tras el video 7). No se mezclan carpetas, listas, sitios ni memoria. Sitio local: http://curso-claude-code.test/ (Valet; `valet link curso-claude-code` desde `sitio/`; icono `~/Escritorio/Claude-Code-curso.desktop`). Ver `LEEME.md`.

## Decisiones del creador (25-dic-2026)
- **Para YouTube y Facebook** (público; no es solo familia). Por eso: todo verificado, ejemplos propios, «no es material oficial de Anthropic», voz de IA avisada, música libre con crédito, sin copiar los libros (los de Packt son de uso personal: de ellos salen ideas, no texto).
- **Meta:** aprender Claude Code de cero a profesional (el creador usa Claude Code en VS Code y su terminal, Debian 13).
- **Stack elegido por él: Next.js.** Mi consejo (aceptado): **Next.js completo (frontend + backend en la misma app) + PostgreSQL + Prisma + Tailwind**, sin NestJS al principio (una sola app, menos piezas); NestJS queda como video opcional (70). Videos de cursos de pago: archivos privados con enlaces firmados; los gratis pueden ir en YouTube.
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
- Candidatos aún sin bajar: *Scalable Application Development with NestJS* (para el video 72 opcional), *Learn React Hooks 2.ª ed.*, *Django 5 By Example* (ideas de plataforma de cursos y pagos). *Full-Stack React, TypeScript, and Node* está en pre-venta (esperar).
- Texto extraído para consultar (NO se sube a GitHub): `herramientas/libros-texto/` (L1–L4). Los libros son de Packt, uso personal.

## Reglas de guardado (25-dic-2026, «es importante»)
- **GitHub:** todo lo del curso se guarda en repositorios de GitHub (privados mientras se hace): (a) el material del curso (`curso-claude-code-web`: lista, guías, guiones, herramientas; NUNCA `media/*.mp4`, `sitio/` ni `libros-texto/`, que son de Packt), (b) el proyecto del curso (la plataforma), con un commit al final de cada video y una etiqueta (tag) al final de cada módulo, y (c) CODE ART (copia de seguridad; cuidado con las claves). Se enseña en el video 8 («Guardar tu trabajo en GitHub»).
- **Graphify:** (regla de oro del creador) al empezar cada video, `graphify query`; al entregarlo, `graphify update .` y `graphify save-result` (en CODE ART y en la carpeta del proyecto de la plataforma una vez exista). Se enseña en el video 21.
- **Antes de empujar nada a GitHub:** el creador confirma cuenta, repos privados y su nombre/correo para los commits; nunca claves, `.env`, PEGA-AQUI-* ni libros en un repo.

## GitHub (26-dic-2026): configurado y subido
- Cuenta `voce23`. Llave SSH propia: `~/.ssh/id_ed25519_voce23` con alias `github-voce23` en `~/.ssh/config` (la llave vieja `id_ed25519_github` es solo del repo aulacursos-codigo). Remotos: `git@github-voce23:voce23/curso_claudecode.git` (material del curso; **aparece público**: el creador decide si lo pone privado) y `git@github-voce23:voce23/code_art.git` (CODE ART; privado; commit 8ad633a, ~295 MB comprimidos). Identidad de commits (solo en esos repos): `voce23` / `voce23@users.noreply.github.com`.
- Para subir: `git add -A && git commit -m "…" && git push` desde cada carpeta. CODE ART excluye `LIBROS-CLAUDE/`, `salida/`, videos, claves y copias fechadas del grafo. Los videos (salida ~17 GB, proyectos ~20 GB) NO caben en GitHub: necesitan copia en disco externo.

## Hecho
- Carpeta, lista de 75 videos (`datos/lista-de-videos.md`), sitio local y icono. Ningún video todavía.

## Siguiente
- **Video 1** «Qué es Claude Code (y qué no es)»: consultar libros + docs, escribir `idea.md` y guion, presentarlo al creador para su visto bueno.
- Preguntas abiertas: ninguna por ahora.

## Pendiente largo plazo
- Antes de publicar el curso: reverificar todo con la documentación oficial vigente, aclarar que no es oficial, revisar música y voz (etiqueta de IA), y una pasada legal (no es asesoría legal).
- Módulo 8: investigar qué pasarela de pago funciona en Bolivia antes de grabarlo.
