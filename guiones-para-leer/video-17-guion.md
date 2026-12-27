# Video 17: El proyecto, una plataforma de cursos: requisitos y plan (para principiante absoluto): guion para leer


## Para quién es este video

¿Quieres construir algo grande, pero no sabes por dónde empezar? Este video es para ti.

Hoy vas a escribir lo que quieres construir, y a pedirle a Claude un plan por etapas.

Es lo que haremos con el proyecto de este curso: una plataforma de cursos en línea.

No hace falta saber programar. Y los comandos están en un archivo de texto, debajo del video.


## Qué vamos a ver

Imagina que vas a construir una casa.

No empiezas poniendo ladrillos. Primero piensas: ¿para quién es? ¿cuántas habitaciones? ¿cuánto quieres gastar?

Eso se llaman los requisitos: lo que tu proyecto debe hacer, y para quién.

Después, con esos datos, se dibuja un plano, y la obra se hace por etapas: cimientos, paredes, techo.

En un proyecto de computadora es igual. El plan son los pasos, en orden, y cada uno se puede probar.

Hay una razón muy práctica. Un libro del curso lo dice así: lo que Claude construye es tan bueno como la descripción que le das.

Si le dices solo: hazme una página para mi negocio, te sale una plantilla cualquiera. Si le cuentas los detalles, te sale algo tuyo.

Y otro libro agrega: no pidas todo de una vez. Divide el proyecto en pasos pequeños, y comprueba cada uno.

Hoy lo haces con tus propias manos, y después vemos el plan real de Cursosia.


## Lo que necesitas

Necesitas cuatro cosas.

Uno: Claude Code funcionando, y el modo plan del video dieciséis.

Dos: una carpeta nueva y vacía.

Tres: una idea tuya, sencilla. Una página para tu negocio, una lista de tareas, lo que quieras. Yo uso una panadería.

Y cuatro: unos quince minutos.


## Primer paso: escribir tus requisitos

Primer paso: escribir tus requisitos.

Un truco para no olvidar nada: respóndete seis preguntas.

Por qué: ¿para qué lo quieres? Quién: ¿quién lo va a usar? Qué: ¿qué debe hacer? Cuándo: ¿para cuándo? Dónde: ¿en qué lugar va a funcionar? Y cómo: ¿con qué herramientas?

En la terminal escribe: mkdir, un espacio, mi, guion, plataforma. Enter. Luego: cd, un espacio, mi, guion, plataforma. Enter.

Ahora abre tu editor, y crea un archivo llamado: requisitos, punto, m, d.

Escribe una línea por pregunta. Mi ejemplo: por qué, quiero que mis clientes vean mi menú y pidan sin llamarme. Quién, mis clientes del barrio y yo. Qué, un menú con fotos, un formulario de pedido, y un panel para cambiar el menú. Cuándo, en un mes, de a poco. Dónde, primero en mi computadora, y al final en internet. Cómo, Python con Django y PostgreSQL.

Qué debes ver: un archivo corto, de seis líneas. No tiene que ser perfecto: después lo afinas.


## Segundo paso: pedir el plan

Segundo paso: pedirle el plan a Claude.

Abre Claude en modo manual, y entra al modo plan, pulsando Shift y Tab dos veces. Debe decir: plan mode on.

Ahora escribe: Lee requisitos punto m d, y haz un plan por etapas pequeñas, cada una con su forma de probarla, empezando por crear el proyecto. No cambies nada todavía.

Fíjate en las palabras: etapas pequeñas. Forma de probarla. Y no cambies nada.

Qué debes ver: Claude lee tu archivo, y responde con una tabla de etapas. En mi prueba salieron diez etapas, en cuatro semanas. Cada una dice qué se hace, y cómo la pruebas.

Y los archivos no cambian. En mi carpeta, solo había un archivo: requisitos punto m d.


## Tercer paso: leer el plan

Tercer paso: leer el plan, con tres preguntas.

Una: ¿cada etapa es pequeña? Si una etapa dice: hacer todo el sitio, es demasiado grande. Pídele que la parta.

Dos: ¿cada etapa dice cómo probarla? Sin eso, no sabes si funcionó.

Y tres: ¿qué supuso Claude? Mira esa parte con atención.

En mi prueba, Claude escribió: supuse que se paga al recoger, y que no hay reparto. Y me hizo preguntas: ¿cómo se llama la panadería? ¿quieres reparto?

Esto es oro. Un plan que te muestra sus supuestos, te deja corregirlos antes de construir nada.

Respóndele, o corrige lo que no sea cierto. Es tu proyecto.


## Cuarto paso: cuidado con las versiones

Cuarto paso: revisar las versiones.

En mi prueba pasó algo que conviene que veas. Claude propuso usar Django cinco punto dos. Pero hoy usamos Django seis.

Claude no se equivocó por maldad: sus planes salen de lo que aprendió, y las versiones cambian.

Por eso, revisa siempre las versiones de lo que propone. Si no es la que quieres, díselo: usa Django seis.

El plan es un borrador. Tú lo revisas, y tú decides.


## Quinto paso: guardar el plan

Quinto paso: guardar el plan en un archivo.

Un plan que se queda solo en la conversación, se pierde. Guardado en un archivo del proyecto, lo puedes releer cuando quieras, y Claude también.

Escribe: Corrige el plan para usar Django seis, y guárdalo en docs, barra, PLAN, punto, m, d. No hagas nada más.

Al aprobar, elige la opción dos, para ver cada cambio.

Qué debes ver: aparece una carpeta nueva, docs, con el archivo PLAN punto m d. Y adentro, el plan ya corregido, con Django seis.

Lee tu archivo con: cat, un espacio, docs, barra, PLAN, punto, m, d.


## El plan real de Cursosia

Ahora, el plan de verdad.

Cursosia es la plataforma de este curso. Sus requisitos, en seis respuestas.

Por qué: tener una plataforma de cursos propia, gratis y de pago, que el dueño administre sin tocar código. Quién: visitantes, alumnos, instructores, y el dueño. Qué: cursos con lecciones, con video, texto, y guías en PDF y EPUB; cuentas e inscripción; y pago con comprobante. Cuándo: por etapas, una por video. Dónde: primero en mi computadora, y al final en un servidor. Cómo: Python, Django seis, y PostgreSQL.

Le pedí a Claude, en modo plan, que leyera la hoja del proyecto, y armara el plan.

Salieron tres bloques. La base, con los videos dieciocho al veintinueve: el proyecto, las primeras páginas, el panel, las cuentas, y los cursos. La plataforma, del treinta al cuarenta y cuatro: catálogo, lecciones, descargas protegidas, inscripción, y el ensayo general. Y cobro y publicación, del cuarenta y cinco en adelante.

Cada etapa termina igual: pruebas que pasan, un commit, y una etiqueta de Git.

Claude descubrió algo útil. El usuario de la base de datos no puede crear bases nuevas, y las pruebas lo necesitan. Lo comprobé, y era cierto. Lo arreglamos en el video dieciocho.

Y señaló algo más: un video de YouTube no listado, lo puede ver cualquiera que tenga el enlace. Lo tendremos en cuenta para los cursos de pago.

El plan completo está guardado en el proyecto, en docs, barra, PLAN, punto, m, d, con la etiqueta video guion diecisiete.


## Si algo sale mal

Si algo sale mal, respira.

Si el plan es muy grande o muy vago, pídele: etapas más pequeñas, y cada una con su prueba.

Si propone cosas que no pediste, dile: quita esto.

Si usa una versión vieja, dile cuál quieres.

Si el plan no se guardó en el archivo, pídelo otra vez, con la ruta exacta. Y revisa que aprobaste el cambio.

Y recuerda: en modo plan no se cambia nada hasta que apruebes.

Si algo no se arregla, copia el mensaje exacto y compártelo en los comentarios.


## Tu práctica

Resumen: primero los requisitos, con seis preguntas; después el plan, por etapas pequeñas que se prueban; lo revisas, y lo guardas en un archivo.

Tu práctica, paso uno: crea la carpeta y escribe tu requisitos punto m d, con las seis respuestas.

Paso dos: abre Claude en modo plan, y pídele el plan por etapas.

Paso tres: léelo con las tres preguntas: etapas pequeñas, cómo probarlas, y qué supuso.

Paso cuatro: revisa las versiones, y corrige lo que haga falta.

Y paso cinco: guárdalo en docs, barra, PLAN, punto, m, d.

Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.

Recuerda: no hace falta que te salga a la primera. Repetir el ejercicio es parte de aprender.

En el siguiente video: crear el proyecto con Django seis, y verlo funcionando en tu navegador.
