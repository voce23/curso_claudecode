# Curso «Claude Code de cero a profesional» (YouTube y Facebook; proyecto aparte)

Videos de 8 a 10 minutos (mínimo 8, con contenido real y sin relleno; decisión del creador), para principiantes totales en Claude Code. Cada video termina con una práctica y todo el curso construye **un solo proyecto real**: una plataforma de cursos en línea con **Django 6** y PostgreSQL (cursos gratis y de pago; cada lección con su video, su contenido escrito y su PDF y EPUB para descargar).
Fuentes: L1 = Claude Code for Non-Programmers, L2 = Build with Claude Code, L3 = Learn Claude AI by Building 9 Projects, L4 = Learn React with TypeScript (apoyo: JavaScript y frontend opcional), L5 = Django 6 By Example (libro principal del proyecto), L6 = Web Development with Django 6 (3.ª ed., guía por temas con ejercicios), Docs = documentación oficial de Claude Code (code.claude.com), y los libros nuevos que el creador vaya sumando.
**REGLA DE ORO: para cada video se consultan los 3 libros y la documentación oficial; de todo eso salen ideas, y el video es creación propia** (nada copiado de los libros).

**ORDEN DE PUBLICACIÓN (decisión del 26-dic-2026):** primero el proyecto con Django 6 (Parte 2), con seis videos «puente» de Claude Code adelantados, y después Claude Code a fondo (Parte 3). La plataforma se construye **primero en tu computadora (módulos 1 a 4)** y **se publica en remoto al terminar (módulo 5)**. Los números son el orden de publicación.

## Parte 1: Primeros pasos|Antes de empezar: qué es Claude Code, instalarlo, la terminal, tu primera sesión, seguridad y GitHub (módulo 0).

## Módulo 0: Antes de empezar
| # | Video | Práctica | Fuente |
|---|---|---|---|
| 1 | Qué es Claude Code (y qué no es) | Decidir qué quieres construir | L1 c1, Docs |
| 2 | Planes, costos y límites: lo que casi nadie cuenta | Revisar tu plan y tus límites | L3 c1, Docs |
| 3 | Instalar Claude Code en Debian desde cero: la terminal, Git y VS Code | Instalar y comprobar los tres programas | L1 c1, Docs |
| 4 | VS Code y la terminal a fondo: abrir una carpeta, la terminal integrada y los comandos básicos (cd, ls, mkdir, pwd) | Abrir una carpeta y moverte con la terminal | L1 c1, Docs |
| 5 | Tu primera sesión: hablar con Claude en una carpeta | Una sesión de 10 minutos | L1 c1, L2 c3 |
| 6 | Claude Code dentro de VS Code: la extensión y la terminal integrada | Probar las dos formas y elegir cuál prefieres | L2 c3, Docs |
| 7 | Seguridad desde el día uno: permisos, secretos y lo que nunca debes darle | Tu lista de seguridad | L1 c10, Docs |
| 8 | Guardar tu trabajo en GitHub: tu copia de seguridad | Subir tu primera carpeta a GitHub | L1 c10, Docs |


## Parte 2: Creando una plataforma de cursos online con Django 6|Construimos la plataforma de cursos primero en tu computadora (módulos 1 a 4) y, al terminarla, la publicamos en línea (módulo 5). Incluye seis videos «puente» de Claude Code, justo cuando se necesitan.

## Módulo 1: Tu computadora y la web mínima
| # | Video | Práctica | Fuente |
|---|---|---|---|
| 9 | Cómo funciona una página web: navegador, servidor y base de datos | Dibujar el recorrido de una página | L2 c1, L5 c1, L6 c1 |
| 10 | HTML y CSS leídos con Claude | Cambiar una página | L2 c1, c2 |
| 11 | Python sin miedo: variables, funciones y archivos | Leer una función | L5 c1, L6 c1, Docs |
| 12 | Preparar tu computadora: Python, entornos virtuales y pip | Crear un proyecto desde cero | L5 c1, L6 c1, Docs |
| 13 | PostgreSQL en tu computadora: instalarlo y activarlo | Crear tu primera base de datos | L5 c1, L6 c2, Docs |


## Módulo 2: La base del proyecto
| # | Video | Práctica | Fuente |
|---|---|---|---|
| 14 | Cómo funciona una sesión: contexto, /clear y /compact (puente de Claude Code) | Ver cuánto «recuerda» una sesión | Docs |
| 15 | CLAUDE.md: la memoria del proyecto (puente de Claude Code) | Escribir el tuyo | L1 c5, Docs |
| 16 | Plan mode: primero pensar, después tocar (puente de Claude Code) | Una tarea en plan mode | L1 c10, L2 c4 |
| 17 | El proyecto: una plataforma de cursos (requisitos y plan) | El plan en plan mode | L5 c12, L2 c2, Docs |
| 18 | Crear el proyecto con Django 6 | La app corriendo en tu computadora | L6 c1, L5 c1, Docs |
| 19 | Tu primera página: URLs, vistas y plantillas | Una página nueva | L6 c3, L5 c1 |
| 20 | Archivos estáticos y plantilla base | Una plantilla común para todas las páginas | L6 c5, L5 c1 |
| 21 | Verificar siempre: correr, probar y revisar lo que hizo (puente de Claude Code) | Revisar un cambio de Claude | L2 c2, Docs |
| 22 | Modelos y migraciones: la base de datos con PostgreSQL | Tu primera tabla | L6 c2, L5 c1, c2, Docs |
| 23 | El panel de administración de Django (ya viene hecho) | Crear datos desde el panel | L6 c4, c10, L5 c13, Docs |
| 24 | Deshacer: git como red de seguridad (puente de Claude Code) | Equivocarte a propósito y volver atrás | L1 c10, Docs |
| 25 | Formularios y validación: recibir datos con seguridad | Un formulario con sus reglas | L6 c6, c7, L5 c2 |
| 26 | Cuentas: registro e inicio de sesión | Crear una cuenta de prueba | L6 c9, L5 c4, Docs |
| 27 | Cursos, módulos y lecciones: el modelo de datos | Cargar un curso de prueba | L5 c12 |
| 28 | Pruebas con pytest | Una prueba de la base | L5 c16, L6 c14, L2 c4, Docs |
| 29 | Cuando Claude se equivoca: pedir de nuevo, rebobinar y empezar limpio (puente de Claude Code) | Recuperarte de un error | Docs |


## Módulo 3: La plataforma
| # | Video | Práctica | Fuente |
|---|---|---|---|
| 30 | El catálogo de cursos | Ver tus cursos en la página | L5 c3, c12, L6 c11 |
| 31 | La página de una lección: video y contenido escrito | Una lección completa | L5 c12 |
| 32 | Dónde guardar los videos: YouTube no listado, tu servidor o un servicio de video | Elegir y calcular el costo | Docs, investigación |
| 33 | Guardar archivos: video, PDF y EPUB | Subir un archivo | L6 c8, c13, L5 c12, Docs |
| 34 | Descargas protegidas de PDF y EPUB | Descargar el PDF de una lección | L5 c12, L6 c13, Docs |
| 35 | El área del instructor: crear y ordenar cursos | Crear un curso con sus lecciones | L5 c12, c13, L6 c11 |
| 36 | El panel del dueño: administrar todo desde un solo lugar (secciones, roles y permisos) | Entrar al panel como dueño y como instructor | L6 c4, c10, L5 c13, Docs |
| 37 | Editar la web desde el panel: inicio, páginas y menús | Cambiar el título de tu inicio y un menú sin tocar código | L5 c13, L6 c4, Docs |
| 38 | Apariencia y ajustes desde el panel: logo, colores, pie de página, avisos, preguntas frecuentes, testimonios y SEO | Cambiar el logo y el color de tu web desde el panel | L5 c13, L6 c11, Docs |
| 39 | Inscripción y «Mis cursos», con progreso | Inscribirte y marcar una lección | L5 c12 |
| 40 | Cursos gratis y de pago: quién ve qué | Un curso de pago bloqueado | L6 c9, L5 c9, c12 |
| 41 | Diseño con Tailwind y accesibilidad | Mejorar una pantalla | Docs |
| 42 | SEO, caché y velocidad | Medir tu página | L5 c14, Docs |
| 43 | Importar los videos de este curso con un comando y publicar tu primer curso | Cargar un curso de verdad | L5 c13, L6 c13 |
| 44 | Ensayo general: tu plataforma «como en producción», en tu computadora | Correrla con gunicorn y nginx | L5 c19, L6 c15, Docs |


## Módulo 4: Cobrar y negocio
| # | Video | Práctica | Fuente |
|---|---|---|---|
| 45 | Cobrar en Bolivia: investigar y elegir cómo (se investiga antes) | Elegir cómo cobrarás | L5 c8, c9, investigación |
| 46 | Pedidos y pagos con comprobante: aprobación manual desde el panel | Un pago aprobado | L5 c8, c9, c10, L6 c9 |
| 47 | Correos y avisos automáticos (tareas en segundo plano de Django 6) | Un correo de bienvenida | L5 c9, L6, Docs |
| 48 | Términos, privacidad y tus responsabilidades | Tus textos legales (no es asesoría legal) | L3 c11, Docs |


## Módulo 5: Publicación en línea (aquí se sube a remoto)
| # | Video | Práctica | Fuente |
|---|---|---|---|
| 49 | Variables de entorno y secretos (settings y .env) | Sacar las claves del código | L1 c10, L5 c19, L6 c15, Docs |
| 50 | Seguridad: revisar tu app como lo haría un atacante | Una revisión con Claude y con check --deploy | L3 c11, L5 c19, Docs |
| 51 | El servidor y el dominio: qué comprar y cómo prepararlos (proveedor, dominio, DNS y SSH) | Servidor y dominio listos | L5 c19, L6 c15, Docs, investigación |
| 52 | Tu instalador: un script que prepara el servidor (nginx, gunicorn, PostgreSQL y HTTPS) con un comando | Instalar tu plataforma en un servidor nuevo con un solo comando | L5 c19, L6 c15, Docs |
| 53 | Publicar y actualizar con un comando (y volver atrás si algo falla) | Una actualización publicada y deshecha | L5 c19, Docs |
| 54 | La base en producción y las copias de seguridad | Hacer y restaurar una copia | Docs |
| 55 | Publicación automática con GitHub Actions | Un flujo de publicación | Docs |
| 56 | Monitoreo y registros: saber si tu sitio se cayó | Un aviso de caída | Docs |
| 57 | Rendimiento y costos reales | Tu presupuesto mensual | Docs |
| 58 | El día del lanzamiento: publicar en línea | Tu plataforma en línea | L5 c19, Docs |


## Módulo 6: Cierre y extras
| # | Video | Práctica | Fuente |
|---|---|---|---|
| 59 | Claude Code en el CI: revisiones automáticas de tu proyecto | Una revisión automática | Docs |
| 60 | Buenas prácticas, portafolio y qué sigue | Tu plan de los próximos 3 meses | L1, L2, Docs |
| 61 | Docker en simple (opcional) | Tu app en un contenedor | L5 c19, Docs |
| 62 | Una API REST con Django REST Framework (opcional) | Una ruta de la API | L5 c15, L6 c12, Docs |
| 63 | Un asistente de IA dentro de la lección (opcional) | Una pregunta sobre una lección | L5 c17, Docs |
| 64 | Un poco de JavaScript para la web (opcional) | Mostrar un mensaje en una página | L2 c1, L4 c1 |


## Parte 3: Claude Code a fondo|Lo que falta de Claude Code, de cero a profesional (módulos 7 a 11); seis de sus videos ya se publicaron dentro del proyecto de la Parte 2.

## Módulo 7: Control y seguridad
| # | Video | Práctica | Fuente |
|---|---|---|---|
| 65 | Leer un proyecto: pedirle que te explique el código | Explicar un proyecto desconocido | L1 c3, Docs |
| 66 | Permisos y modos: qué puede hacer sin preguntarte | Configurar tus permisos | L1 c10, Docs |
| 67 | Leer código que no escribiste | Revisar 20 líneas de Claude | L2 c4 |
| 68 | Modelos, esfuerzo y costo por sesión | Comparar dos modelos en una tarea | Docs |


## Módulo 8: Memoria y reglas, con graphify
| # | Video | Práctica | Fuente |
|---|---|---|---|
| 69 | /init y cómo mejorar lo que genera | Mejorar un CLAUDE.md | L1 c5, Docs |
| 70 | Reglas por carpeta y por tema | Una regla solo para una carpeta | Docs |
| 71 | La memoria automática: qué guarda y cómo revisarla | Revisar lo que recuerda | Docs |
| 72 | El estilo de tu proyecto: convenciones que Claude respeta | Tus convenciones por escrito | L2 c2, Docs |
| 73 | Graphify: un mapa de tu proyecto que Claude puede consultar | Hacer el grafo de una carpeta y hacerle una pregunta | Docs, graphify |


## Módulo 9: El flujo de trabajo profesional
| # | Video | Práctica | Fuente |
|---|---|---|---|
| 74 | El ciclo: explorar, planear, hacer y verificar | Una mejora completa | L2 c2, c4, Docs |
| 75 | Pedir cambios pequeños y seguros | Un cambio en 5 líneas | L2 c4 |
| 76 | Pruebas automáticas: que Claude las escriba y tú las entiendas | Una prueba que falle y pase | L2 c4, Docs |
| 77 | Depurar: de un error a la causa | Arreglar un error real | L2 c4 |
| 78 | Revisar los cambios (diff) y hacer commits limpios | Un commit bien escrito | L1 c10, Docs |
| 79 | Ramas y pull requests | Tu primer pull request | Docs |
| 80 | Refactorizar sin romper nada | Ordenar un archivo | L2 c4 |


## Módulo 10: Ampliar Claude Code
| # | Video | Práctica | Fuente |
|---|---|---|---|
| 81 | Slash commands propios | Crear uno | L1 c6, Docs |
| 82 | Skills: instrucciones que se cargan solas | Una skill con archivos | L1 c17, L2 c8, Docs |
| 83 | Subagentes: ayudantes con su propia tarea | Crear uno | L1 c8, L2 c7, Docs |
| 84 | Hooks: que algo pase solo antes o después | Un hook | L1 c9, Docs |
| 85 | MCP: conectar herramientas | Conectar una | L1 c7, L2 c8, Docs |
| 86 | Plugins | Instalar y probar uno | Docs |
| 87 | Claude Code sin pantalla: scripts y automatización | Un script que llame a Claude | Docs |
| 88 | Tareas programadas y tu primer flujo automático | Un aviso diario | L1 c9, Docs |
| 89 | Tu propio servidor MCP (opcional) | Uno propio | L1 c16, Docs |


## Módulo 11: Claude Code a nivel profesional
| # | Video | Práctica | Fuente |
|---|---|---|---|
| 90 | Trabajar en paralelo: worktrees y subagentes | Dos tareas a la vez | L1 c20, Docs |
| 91 | El Agent SDK: tu propia herramienta con Claude | Una herramienta pequeña | Docs |
| 92 | Hábitos de un profesional: costos, límites y errores comunes | Tu lista de hábitos | L1, L2, Docs |

