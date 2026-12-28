# Las reglas de oro del curso «Proyectos con Claude Code»

Reunidas el 28-dic-2026 a pedido del creador. Cada regla dice quién la dio y dónde vive su detalle. **Si el creador da una nueva, se anota aquí el mismo día** (y en la memoria de Claude Code).

## De este curso

### 1. Los libros y la documentación oficial (26-dic-2026)
«El uso de los libros y la página oficial de Claude Code es nuestra regla de oro.» Y: «debes usar todos los libros que te envíe, de acuerdo al caso o necesidad».
- Antes de **cada** guion se **leen de verdad** los capítulos que tocan el tema en **toda** la biblioteca (`herramientas/libros-texto/`: L1-L3 Claude Code, L4 JavaScript, L5-L6 Django; y los que lleguen) y la documentación oficial (code.claude.com, docs de Django, pytest…).
- **Se busca antes de decir «sin material»:** nunca se anota que un libro no trae nada sin haberlo buscado en sus capítulos (`grep` en el texto extraído). Claude Code → L1, L2 y L3 (empezar por el índice de cada uno); Django → L5 y L6.
- `idea.md` lleva su tabla «Fuentes» con **los capítulos que se leyeron**, y lo que ni los libros ni la documentación dicen se **comprueba en la práctica** y se declara.
- El video es creación propia: las ideas salen de ahí, nada se copia. Detalle: `ESTADO.md`, `METODO-PRINCIPIANTE.md`, `ACUERDOS.md`.

### 2. Se entrega solo lo verificado (28-dic-2026)
Cada video son **cinco cosas**: **el video (mp4), su guía en PDF y EPUB, su TXT de comandos y el código del LMS** (commit + etiqueta `video-NN`). **Todo se revisa antes de entregar, y se corrige hasta que funcione. Solo cuando está verificado se le entrega al creador; nunca a medias ni con un «listo» sin evidencia.**
- **Código:** `./verificar.sh` en verde, y la práctica del alumno en un clon limpio, con navegador real cuando hay páginas.
- **TXT y guía:** los archivos y comandos salen **del propio TXT** y quedan **idénticos** al LMS; las salidas de la guía son las reales; el PDF y el EPUB se generan y se comprueba que tengan sus imágenes.
- **Video:** el mp4 **existe**, se miden su duración y sus fotogramas, y los planos se revisan en la hoja de fotogramas.
- **Sitio y servidor:** la página `/video/NN/` y el mp4 responden, y `lms.yase.my` corre el commit (`ssh servidor-casa 'sudo -n sitio actualizar cursosia main'`).
- Si algo falla, se arregla **antes** de decir que está terminado.

### 2 bis. En el tutorial de cada lección, cada cosa se explica con su concepto (28-dic-2026)
El creador: «el tutorial que está en la lección sería mejor explicado cada cosa con su concepto». Vale para la **guía** (PDF, EPUB y página) y para el **TXT**; el video sigue el mismo orden.
- **Cada cosa nueva lleva su concepto, antes o junto a la instrucción:** cada comando, cada archivo, cada línea importante de código, cada palabra técnica y cada opción (`-v`, `-n`…). El concepto responde, con palabras sencillas: **qué es**, **para qué sirve**, **cómo se imagina** (una analogía de la vida diaria) y **dónde encaja** en lo que ya se vio.
- **Nada de «escribe esto» sin saber qué es:** una orden o un fragmento de código no se muestra si todavía no se explicó la idea que usa. Primero el concepto, luego el cómo.
- **Una palabra técnica se define la primera vez que aparece** (en el momento, no solo en el glosario) y el glosario del final las reúne.
- Se mantiene el orden del modelo: qué vamos a hacer y por qué → concepto → cómo se hace → qué significa cada parte → qué debes ver. Las cajas «Idea clave» resumen el concepto en una frase.
- Al escribir cada guía se repasa, cosa por cosa: «¿un principiante absoluto sabe qué es esto y para qué sirve?». Si no, se agrega su concepto **antes de entregar** (regla 2).
- Rige **desde el video 31**; las guías anteriores se pueden repasar con esta regla cuando el creador lo pida.

### 3. Prohibido mentir (siempre)
Lo que no se probó se dice (por ejemplo, `/rewind` en el video 29); lo que la documentación y la práctica no coinciden, también. Datos reales, con su fuente. Detalle: `guia/regla-de-oro.md` de CODE ART.

### 4. Seguridad
Secretos solo en `.env`; ninguna contraseña en el chat, en Git ni en la memoria. Nada se publica ni se envía en nombre del creador sin su permiso. El `sudo` lo corre el creador (salvo el permiso único de `sitio actualizar cursosia main`). Cada función nueva se registra en el panel del dueño.

## De CODE ART (los videos) — `AGENTS.md` y `guia/`
*Para **este curso**, el creador decidió (28-dic-2026) que las reglas **6 (humor)** y **8 (más imágenes, menos letra)** **no se aplican**: el curso es un tutorial para principiantes, con su texto y sus paneles explicativos. Siguen valiendo la 5, la 7 y la 9 (cuando llegue el momento).*
5. **Los golpes repartidos** (`guia/regla-de-oro.md`): el tema en 5 s, el primer golpe entre el 5 y el 15, otro cada 20-30 s; lo mejor no va al final. `golpes.mjs` mide antes de gastar la voz.
6. **El formato viral, profesional, alegre y con humor** (`guia/formato-viral.md`): un toque de humor cada 15-20 s, ritmo rápido, voz con chispa. **No se aplica a este curso** (rige el formato del **video 3**, principiante absoluto, aprobado por el creador).
7. **Usar graphify** (`guia/regla-de-oro-graphify.md`): al **empezar** cada video, `graphify query "<tema>"`; al **entregar**, `graphify update .` y `graphify save-result`. «Sin consultar el grafo al empezar ni guardar al acabar, el video no está terminado.»
8. **Más imágenes, menos letra** (`guia/regla-de-oro-imagenes.md`): cada escena la cuenta una imagen; hasta 3 rótulos y unas 15 palabras; nada de listas de texto. **No se aplica a este curso.**
9. **La miniatura de impacto** (`guia/regla-de-oro-miniaturas.md`): vale para cuando se preparen YouTube y Facebook (hoy en pausa, a pedido del creador).
