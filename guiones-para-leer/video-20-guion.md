# Video 20: Archivos estáticos y plantilla base: todas las páginas con el mismo diseño (para principiante absoluto): guion para leer


## Para quién es este video

¿Tus páginas se ven simples? Este video es para ti.

Hoy todas tus páginas van a compartir el mismo diseño: un logo, un menú arriba, y un pie de página. Escritos una sola vez, sin repetir código.

No hace falta saber programar. Copias los archivos, y yo te explico qué hace cada uno.

Y los comandos y los archivos están en un documento de texto, debajo del video.


## Qué vamos a ver

Piensa en el papel con membrete de una empresa. El logo y los datos ya vienen impresos. Tú solo escribes la carta encima.

En Django, ese papel se llama plantilla base. Y cada página escribe solamente su parte.

Y el logo, y los colores, viven en unos archivos que casi nunca cambian. Se llaman archivos estáticos.

Estático significa quieto. Un archivo de estilos, que se llama CSS, es estático. Una imagen también.

Las plantillas, en cambio, sí cambian: Django las llena con datos cada vez que alguien las pide.

Entonces hoy hacemos dos cosas. Guardamos el estilo y el logo en un cajón. Y escribimos el papel con membrete.


## Lo que necesitas

Necesitas cuatro cosas.

Uno: el proyecto del video diecinueve, con sus ocho pruebas en verde.

Dos: PostgreSQL encendido. Si tu computadora se reinició, puede estar apagado.

Tres: tu navegador.

Y cuatro: unos veinticinco minutos.


## Primero, el problema

El problema: tus dos páginas repiten el mismo código.

Abre las plantillas inicio punto html, y acerca punto html, del video anterior.

Las dos tienen un bloque de estilo, escrito dos veces. Las dos tienen la misma estructura. Y las dos escriben su propio título.

Si mañana quieres cambiar el color de los enlaces, tienes que cambiar los dos archivos. Con cincuenta páginas, cambiarías cincuenta.

En programación hay una regla muy sencilla: no te repitas. Cada cosa se escribe una sola vez.


## Primer paso: el cajón de los estáticos

Primer paso: preparar el cajón.

En la terminal, dentro de la carpeta lms, con el entorno activo, escribe: mkdir, un espacio, guion p, un espacio, static barra css, un espacio, static barra img, un espacio, templates.

Mkdir significa: crear carpeta. Y el guion p le permite crear una carpeta dentro de otra.

Qué debes ver: no dice nada, pero aparecen tres carpetas. Static, con css e img adentro. Y templates.

Static es el cajón de los archivos que no cambian. Css es para los estilos, e img es para las imágenes. Y templates es para la plantilla base, que escribimos en un momento.

Ahora crea el archivo static, barra, css, barra, estilos punto css.

Es un archivo de reglas, como el del video diez. Cada regla dice cómo se ve algo. Por ejemplo: los títulos, grandes. El menú, en fila. El pie, centrado.

Al principio hay una lista de colores con nombre. Así, para cambiar un color, lo cambias en un solo lugar.

Después crea static, barra, img, barra, logo punto svg. Es una imagen dibujada con texto, así que se ve nítida en cualquier tamaño.

Los dos archivos completos están en el documento de texto.


## Segundo paso: avisarle a Django

Segundo paso: avisarle a Django dónde están las carpetas.

Django no mira todas las carpetas de tu proyecto. Hay que decirle dos cosas. Abre config, barra, settings punto py.

La primera: dónde están las plantillas comunes. Busca TEMPLATES, y dentro, la palabra DIRS. Está vacía, con dos corchetes. Escribe adentro: BASE_DIR, una barra, y la palabra templates entre comillas.

BASE_DIR es la carpeta lms. Esa línea dice: busca plantillas también en lms barra templates.

La segunda: dónde están los estáticos. Más abajo ya existe STATIC_URL, que es la dirección con la que el navegador pide los estáticos: static barra.

Debajo, agrega: STATICFILES_DIRS, igual, entre corchetes, BASE_DIR, una barra, y la palabra static entre comillas. Esa es la lista de carpetas con estáticos.

Y una tercera línea, para cuando publiques el sitio: STATIC_ROOT, igual, BASE_DIR, una barra, y staticfiles entre comillas. Hoy no la usamos, pero así el proyecto queda listo.

Qué debes ver: nada cambia todavía. Si el servidor está encendido, se reinicia solo.


## Tercer paso: ver que Django reparte el archivo

Tercer paso: comprobar que Django reparte tus archivos.

Enciende el servidor: python manage punto py runserver.

En el navegador escribe: 127 punto 0 punto 0 punto 1, dos puntos, 8000, barra, static, barra, css, barra, estilos punto css.

Qué debes ver: el texto de tu archivo de estilos. Letras, llaves y colores. Y con la dirección static, barra, img, barra, logo punto svg, ves el logo.

Fíjate en la idea. Toda dirección que empieza con static barra, Django la busca en tu carpeta static.

Y hay un comando para preguntarle dónde está un archivo: python manage punto py findstatic, un espacio, css barra estilos punto css.

Qué debes ver: la palabra Found, que significa: encontrado, y la ruta completa del archivo. Si dice que no lo encuentra, algo está mal escrito. Lo vemos al final.


## Cuarto paso: la plantilla base

Cuarto paso: el papel con membrete.

Crea el archivo templates, barra, base punto html.

La primera línea es: llave, porcentaje, load static, porcentaje, llave. Load significa: cargar. Le dice a Django: voy a usar las etiquetas de los archivos estáticos. Sin esta línea, Django no entiende la etiqueta static.

Dentro de la cabeza de la página, va el enlace a los estilos. Una etiqueta link, con href igual a: llave, porcentaje, static, comilla, css barra estilos punto css, comilla, porcentaje, llave.

Esa etiqueta construye la dirección por ti: barra, static, barra, css, barra, estilos punto css. ¿Por qué no escribirla a mano? Porque el día que los estáticos vivan en otro servidor, cambias un solo ajuste, y no cincuenta plantillas.

En el cuerpo va primero la cabecera: el logo, con la misma etiqueta static, el nombre del sitio, y un menú con dos enlaces. Los enlaces usan la etiqueta url, del video anterior.

Al final va el pie de página, con el nombre del sitio.

Y en el medio, lo más importante: llave, porcentaje, block, contenido, porcentaje, llave. Y justo después: llave, porcentaje, endblock, porcentaje, llave.

Un block es un hueco grande. Cada página lo va a llenar con su propio contenido. También hay otro hueco, para el título, que ya trae el nombre del sitio como valor por defecto.

Qué debes ver: un archivo de texto con HTML, y tres tipos de llaves: dobles, para datos; con porcentaje, para etiquetas; y los dos huecos.


## Quinto paso: las páginas hijas

Quinto paso: las páginas hijas.

Abre inicio punto html. Borra todo, y escribe como primera línea: llave, porcentaje, extends, comilla, base punto html, comilla, porcentaje, llave.

Extends significa: extiende. Dice: esta página usa el papel con membrete base punto html.

Después abre un block contenido, escribe lo de siempre: el título, el lema, el párrafo y el enlace, y cierra con endblock.

Con acerca punto html, haz lo mismo. Y además llena el hueco del título, con block titulo: Acerca de, y el nombre del sitio.

Mira lo que pasó. Cada página tenía unas veinte líneas. Ahora tiene seis. Solo escribe lo que la hace distinta.

Y una regla: extends siempre va en la primera línea. Si pones otra etiqueta antes, Django da error.


## Sexto paso: verlo en el navegador

Sexto paso: verlo en el navegador.

Abre 127 punto 0 punto 0 punto 1, dos puntos, 8000.

Qué debes ver: arriba, el logo y el nombre, con el menú a la derecha. Debajo, tu contenido. Y abajo, el pie de página. Y acerca tiene exactamente el mismo diseño.

Si la página se ve sin estilo, con letras negras sobre blanco, prueba una recarga fuerte: Control, Shift, y R. El navegador guarda copias de los estáticos para no bajarlos otra vez, y a veces conserva una vieja.

Ahora la prueba de verdad. Abre estilos punto css, y cambia el color de la marca por otro, por ejemplo un rojo. Guarda, y recarga.

Qué debes ver: el color cambió en las dos páginas, tocando un solo archivo. Eso es lo que ganamos.


## Séptimo paso: las pruebas

Séptimo paso: las pruebas.

Agrega seis pruebas nuevas, en tests, barra, test_estaticos punto py.

Comprueban que la dirección de un estático es la correcta. Que Django encuentra los dos archivos. Que las dos páginas usan la plantilla base. Que enlazan los estilos y el logo. Que tienen menú y pie. Y que cada una pone su propio título.

Escribe: python, guion m, pytest.

Qué debes ver: catorce passed. Las ocho de antes, y las seis nuevas. Todo en verde.


## Para cuando publiques

Una última cosa, para cuando publiques tu sitio.

El servidor de prueba reparte los estáticos solo en tu computadora. En un servidor real, los reparte un programa especializado.

Para eso existe el comando: python manage punto py collectstatic. Copia todos los estáticos, los tuyos y los del panel de administración, a una carpeta: staticfiles.

Qué debes ver: la frase: ciento treinta y dos static files copied. Son ciento treinta y dos archivos.

Esa carpeta se puede volver a crear cuando quieras, así que no se sube a Git. Ahora no la necesitas, pero tu proyecto ya está listo.


## Guardar tu trabajo

Hora de guardar.

Escribe git status. Aparecen la carpeta static, la carpeta templates, y los cambios en settings y en las dos plantillas.

Después: git add, un espacio, punto. Git commit, con un mensaje. Y git tag video guion veinte.

Y en la hoja del proyecto, claude punto m d, anoté las dos carpetas nuevas.

Una cosa todavía falta. El nombre del sitio sigue llegando desde cada vista. Cuando tengamos el panel del dueño, saldrá de un solo lugar, y se podrá cambiar sin tocar código.


## Si algo sale mal

Si algo sale mal, respira. Estos son los errores de verdad que encontré.

Uno: la página carga, pero sin estilo. Mira la terminal donde corre el servidor: verás una línea con static, y el número cuatrocientos cuatro. Esa línea muestra el nombre exacto que pidió el navegador. Compáralo con el archivo real, letra por letra.

Dos: Template Syntax Error, Invalid block tag static. Falta la línea load static, en esa plantilla.

Tres: Template Does Not Exist, base punto html. Falta la línea DIRS en settings, o la carpeta templates está en otro lugar.

Cuatro: extends must be the first tag. Pusiste otra etiqueta antes de extends. Extends va primero.

Cinco: una página hija usa la etiqueta static, y da error. Cada plantilla que la use necesita su propia línea load static, después de extends. No se hereda de la base.

Seis: los estáticos dan cuatrocientos cuatro, aunque todo está bien escrito. Revisa que DEBUG sea True en tu archivo punto env. Con DEBUG en False, el servidor de prueba no los reparte. Y eso es lo correcto, porque en producción lo hace otro programa.

Y siete: cambias un archivo de estilos, y no se nota. Recarga fuerte, con Control, Shift y R.

Si algo no se arregla, copia el mensaje exacto y compártelo en los comentarios.


## Tu práctica

Resumen: dos ideas. Una plantilla base, que es el papel con membrete. Y los archivos estáticos, que son el logo y el estilo, guardados en un cajón.

Tu práctica, paso uno: crea las carpetas static, css, img, y templates, y los archivos estilos punto css y logo punto svg.

Paso dos: en settings, agrega DIRS, STATICFILES_DIRS, y STATIC_ROOT.

Paso tres: abre estilos punto css en el navegador, con la dirección static.

Paso cuatro: escribe la plantilla base, con load static, y sus dos huecos.

Paso cinco: haz que inicio y acerca extiendan la base.

Paso seis: cambia un color en estilos punto css, y mira las dos páginas.

Y paso siete: ejecuta pytest, hasta ver catorce passed.

Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.

Recuerda: no hace falta que te salga a la primera. Repetir el ejercicio es parte de aprender.

En el siguiente video: verificar siempre. Cómo correr, probar y revisar lo que hizo Claude, antes de dar algo por terminado.
