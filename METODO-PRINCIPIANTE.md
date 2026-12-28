# Método del curso: «para un principiante absoluto» (aprobado por el creador el 26-dic-2026)

> **El video 3 (v2, 12:58) es el video estrella: su formato se copia en todos los siguientes (confirmado por el creador el 26-dic-2026).**

> **REGLA DE ORO DEL CURSO (26-dic-2026):** «el uso de los libros y la página oficial de Claude Code es nuestra regla de oro». Antes de cada guion se consultan **todos los libros de la biblioteca** (según el caso o la necesidad) **y la documentación oficial**; de todo salen ideas y el video es creación propia. `idea.md` lleva su tabla «Fuentes» (qué se usó de cada libro y de cada página oficial). Sin esa consulta no se escribe el guion.
> **Todas las reglas de oro reunidas: `REGLAS-DE-ORO.md`.**

> **Regla de oro del tutorial (28-dic-2026): en cada lección, cada cosa se explica con su concepto** (qué es, para qué sirve, una analogía y dónde encaja), antes de la instrucción. Detalle en `REGLAS-DE-ORO.md`, regla 2 bis.

El creador, tras ver el video 3 (v2): «excelente, me gusta, está muy bien explicado por partes con palabras sencillas; este método vamos a usar en los siguientes videos». Es la regla de **todos los videos de la Parte 1 y la Parte 2**: quien llega no sabe qué es una terminal ni Claude Code. Lo importante es que se entienda; el tiempo es lo de menos (mínimo 8 minutos, puede llegar a 30; el video 3 dura 12:58).

## La receta (en este orden)
1. **Gancho directo al principiante:** «Si nunca usaste una terminal, este video es para ti». Promete un resultado concreto y que no hace falta saber programar. Dile cómo seguir el video (pausar, repetir) y que los comandos están en un TXT.
2. **Qué vamos a ver, con ejemplos de la vida diaria:** cada cosa nueva con una imagen cotidiana (la terminal es como mandar mensajes de texto a la computadora; VS Code es tu escritorio de trabajo; Git es una máquina del tiempo; apt es una tienda de aplicaciones por texto; una variable es una etiqueta con un nombre y un dato; el sistema operativo es el programa principal).
3. **Lo que necesitas:** una lista corta y numerada (cuatro cosas), con cómo comprobar cada una (por ejemplo, Configuración › Acerca de).
4. **Perderle el miedo:** desmitificar («no es peligrosa»), practicar primero con comandos inocuos (`echo Hola`, `date`), explicar el prompt, el cursor y la tecla Enter.
5. **Un solo camino por paso.** Lo opcional, lo avanzado y las alternativas van a la **guía escrita**, no al video.
6. **Cada paso con el mismo orden:** qué haces → el comando en pantalla → **qué debes ver** («si ves esto, vas bien») → si sale un error, qué revisar.
7. **Cada palabra nueva se explica al aparecer**, con palabras sencillas. Los comandos se dicen en palabras («escribe git, un espacio, dos guiones seguidos, y la palabra version»).
8. **Los tropiezos típicos de un novato, uno por uno y con calma:** la contraseña que no se ve, Control V que no pega, el instalador sin barra de progreso, abrir una terminal nueva, esperar sin cerrar la ventana.
9. **Salidas reales de la terminal** (ejecutadas de verdad, sin claves) y avisar cuando algo es un ejemplo («EJEMPLO»); nada de copiar la interfaz de otro producto.
10. **Capítulo «si algo sale mal»:** leer el error, comparar con el TXT, copiar el mensaje exacto y compartirlo en los comentarios; nunca pegar comandos de desconocidos; nunca pegar una clave.
11. **Cierre:** resumen, práctica en pasos numerados (anota lo que respondió cada comando) y el siguiente video.
12. **Otros sistemas** (Windows, Mac): un rótulo en pantalla y los comandos en el TXT y la guía; el video se muestra en Debian.

## Lo que se entrega con cada video
- El video (con **golpes** repartidos: un dato o contraste cada 30 s como máximo, la regla de oro sigue).
- **`comandos/NN.txt`:** un comando por línea, comentarios con `#`, texto sencillo, secciones por paso (botón «Comandos (TXT)» en el sitio).
- **Guía `guias/NN.md`** (PDF y EPUB), **escrita como tutorial para principiantes absolutos** (regla del creador, 27-dic-2026; modelo: `guias/20.md`): ideas previas en palabras sencillas, mapa de qué cambia, cada paso con «qué vamos a hacer y por qué → cómo se hace → qué significa cada parte → qué debes ver», «Cómo funciona por dentro», errores con su porqué, glosario ampliado, práctica y repaso con respuestas. Ver `ACUERDOS.md`.
- Miniaturas y textos de YouTube y Facebook (como en los videos 1 a 3).

## Cómo se trabaja
1. Se consulta **toda la biblioteca** (los libros L1 a L6 y los que el creador siga enviando, según el tema) y la documentación oficial; los comandos se prueban de verdad en la máquina.
2. Se escribe el guion y se deja **para leer** (`guion-lectura.md`, copia en `guiones-para-leer/`). **El creador lo aprueba** (puede pedir retoques pequeños, como «sistema operativo» en el video 3) antes de hacer la voz.
3. La voz se hace **una sola vez**; si falta algo pequeño después (Windows/Mac), va como rótulo en pantalla y en el TXT/guía.
4. Una idea por escena: rótulos grandes, teclas dibujadas para los atajos, terminal con el texto que se va escribiendo, palomitas para «vas bien».

## Plantilla de capítulos (ejemplo del video 3)
Para quién es este video → Qué vamos a instalar → Lo que necesitas → La terminal, sin miedo → El permiso de administrador → Paso 1 → Paso 2 → Paso 3 → Si no lo encuentra → El primer arranque → Revisión → La trampa / lo especial del video → Si algo sale mal → Tu práctica.

## Parte 2 (proyecto con Django 6): TRES entregables por video (regla del creador, 26-dic-2026)
Cada video de la Parte 2 que construya algo deja **tres cosas hechas**, y no se le entrega nada sin las tres:
1. **El código del LMS** de ese paso, real, en `~/Documentos/PROYECTOS/plataforma-cursos-django/lms/` (un commit y una **etiqueta `video-NN`** por video; la rama principal siempre pasa sus pruebas).
2. **La prueba de que funciona**, ejecutada de verdad **antes de entregar**: `manage.py check`, migraciones limpias en una base nueva, `pytest` en verde, y una prueba de uso real (servidor encendido y los pasos de la práctica del video, con `curl`/Playwright; capturas de la app real). El resultado queda en `pruebas.md` del proyecto del video. Si algo falla, se arregla antes de grabar.
3. **El video** (guion, voz, escenas, guía, TXT), hecho **sobre el código ya probado**: las salidas, las capturas y los `diff` que se muestran son los reales. El guion usa lo que de verdad pasó.
Orden: libros y docs → código → pruebas → guion (con lo real) → el creador aprueba el guion y mira la app → voz, escenas, render → guía y sitio. Se le entrega: el video, el enlace a la etiqueta del código con cómo ejecutarlo, y el informe de pruebas.
Videos puramente conceptuales (como el 9) no llevan código del LMS; llevan, si hace falta, una práctica pequeña probada.

### Las prácticas las ejecuta Claude, no el creador (regla del 26-dic-2026)
«Ya no las prácticas de su cuenta: tú lo pruebas hasta que sea funcional.» Antes de entregar un video, **Claude ejecuta cada paso de «Tu práctica» tal como lo haría un alumno** (comandos del TXT, uno por uno, en una **carpeta, entorno virtual y base de datos limpios**) y repite hasta que todo funcione, guardando la evidencia en `pruebas.md`. **El creador no tiene que hacer las prácticas ni usar su cuenta**: solo revisa el resultado y aprueba. Lo único suyo es lo que solo él puede dar: una contraseña (por ejemplo, `sudo`), un permiso, o una acción en su propia cuenta (iniciar sesión en GitHub, comprar el servidor y el dominio, cuentas de cobro). Nada se publica ni se envía en su nombre sin su permiso.

### Cierre de cada video terminado (regla del 26-dic-2026): GitHub, graphify y memoria
Al terminar **cada** video se guarda todo: **(1) GitHub:** commit y push del proyecto del video (CODE ART), del material del curso (`curso-claude-code-web`) y, en la Parte 2, del código del LMS con su etiqueta `video-NN`; **(2) graphify:** `graphify update .` y `save-result` en CODE ART (y el grafo propio del LMS dentro de `lms/`); **(3) memoria de Claude:** lo hecho, lo pendiente y lo acordado. Todo lo acordado vive también en `ACUERDOS.md`.
