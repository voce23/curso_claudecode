# Video 10: HTML y CSS leídos con Claude (para principiante absoluto): guion para leer


## Para quién es este video

Si el código web te parece otro idioma, este video es para ti.

Hoy aprendes a leer ese código sin saber programar, con un ayudante que te lo explica línea por línea: Claude.

Y hoy mismo cambias tú una página de verdad: el color de un título y un botón nuevo.

Puedes pausar y repetir cuando quieras. El código que vamos a usar está en un archivo de texto, debajo del video.


## Qué vamos a ver

Una página web es como una casa: esa es la idea.

El HTML son las paredes y las habitaciones: la estructura. Dice qué hay: un título, un párrafo, un botón.

El CSS es la pintura y la decoración: el color de las paredes, el tamaño de las letras, dónde va cada cosa.

Y JavaScript son las luces y las puertas que se mueven: las acciones.

Y Claude es como un traductor que te explica lo que dice cada línea, y que además puede hacer los cambios por ti.


## Lo que necesitas

Necesitas tres cosas.

Uno: Claude Code funcionando, como en el video cinco.

Dos: VS Code, el editor de los videos anteriores, para escribir y guardar el archivo.

Y tres: tu navegador, y unos quince minutos.

Nada de esto cambia tu computadora: solo vamos a trabajar dentro de una carpeta nueva.


## Primer paso: tu primera página

Primer paso: preparar tu carpeta y tu primera página.

En la terminal, escribe: mkdir, un espacio, mi guion pagina. Pulsa Enter. Así creas una carpeta.

Ahora entra a ella: cd, un espacio, mi guion pagina. Y abre el editor ahí: code, un espacio, y un punto.

Qué debes ver: el editor, con la carpeta vacía a la izquierda.

Crea un archivo nuevo y llámalo index punto html. Copia el código del archivo de texto, pégalo, y guarda con Control S.

Ese archivo es tu página. Es solo texto, igual que una nota.


## Segundo paso: verla en el navegador

Segundo paso: abrirla en el navegador.

Busca el archivo en tu carpeta de archivos y ábrelo con doble clic. Se abre con tu navegador, igual en Linux, Mac y Windows.

Qué debes ver: una página con fondo color crema, un título grande color naranja que dice Hola, mundo, y un párrafo debajo.

Fíjate: arriba no dice una dirección de internet. Tu navegador está leyendo un archivo que está en tu propia computadora.


## Tercer paso: el HTML, la estructura

Tercer paso: leer el HTML.

Mira el archivo. Verás cosas entre signos menor que y mayor que. Se llaman etiquetas.

Casi todas vienen en pareja: una que abre, y otra que cierra, con una barra. Como unos paréntesis.

Algunas llevan un dato extra dentro, como lang igual a es, que avisa que la página está en español.

Por ejemplo, la etiqueta h uno es el título grande. Lo que está entre las dos etiquetas, Hola, mundo, es lo que se ve.

Y la etiqueta p es un párrafo, un bloque de texto normal.

Todo el archivo tiene dos partes. La cabeza, que en inglés es head, guarda cosas que no se ven, como el título de la pestaña.

Y el cuerpo, que en inglés es bodi, guarda lo que sí se ve en la página.


## Cuarto paso: el CSS, la pintura

Cuarto paso: leer el CSS.

Arriba del archivo, dentro de la etiqueta estail, están las reglas de decoración.

Cada regla tiene tres partes. A quién se aplica, qué cosa cambia, y cómo.

Por ejemplo: h uno, y entre llaves, color, dos puntos, darkorange, punto y coma. Significa: a los títulos, ponles color naranja oscuro.

Los colores tienen nombre en inglés, como blue, que es azul, o green, que es verde. También hay códigos con numeral, que son colores más exactos.

Eso es todo: quién, qué cambia, y cómo. Casi todo el CSS se lee así.

No tienes que entender todo a la vez. Lee de arriba hacia abajo, una regla a la vez, y deja que Claude te ayude con el resto.


## Quinto paso: leerlo con Claude

Quinto paso: que Claude te lo explique.

En la terminal, dentro de tu carpeta, escribe: claude, un espacio, dos guiones seguidos, permission, guion, mode, un espacio, manual. Pulsa Enter.

Claude puede leer tus archivos porque abriste la sesión dentro de esa carpeta, como te mostré en el video siete.

Escribe esta petición: Explícame este archivo index punto html línea por línea, con palabras muy sencillas, como si no supiera programar. No cambies nada.

Qué debes ver: Claude lee el archivo, y te explica cada línea. Por ejemplo, que la primera línea le avisa al navegador que es una página web moderna.

Y que la regla del título le pone color naranja oscuro. Es justo lo que acabas de aprender.

Si algo no se entiende, pregúntale de nuevo: ¿qué hace la línea siete? Puedes pedirle ejemplos o que lo explique más fácil.

Un consejo: Claude puede equivocarse. Compara lo que dice con lo que ves en el navegador. Si coincide, vas bien.


## Sexto paso: pedirle un cambio

Sexto paso: pedirle que cambie algo.

Ahora sí queremos cambiar la página. Escribe: Cambia el color del título a azul, y agrega un botón que diga Ver cursos debajo del párrafo. Después dime qué cambiaste.

Claude te va a pedir permiso para modificar el archivo. Como en el video siete: lee el camino y el verbo, y si estás de acuerdo, elige sí.

Qué debes ver: Claude te cuenta que cambió el color del título, y que agregó un botón con su propio estilo.

Vuelve al navegador y pulsa F5 para recargar.

Qué debes ver: el título ahora es azul, y debajo del párrafo hay un botón que dice Ver cursos.

Aún no hace nada al pulsarlo: para eso hacen falta las acciones. Más adelante lo veremos.


## Séptimo paso: cambiar algo tú mismo

Séptimo paso: cambiar algo tú.

No necesitas a Claude para todo. En el editor, busca la palabra blue en la regla del título, y escribe green en su lugar.

Guarda con Control S, vuelve al navegador, y pulsa F5. Qué debes ver: el título ahora es verde.

Ya lo viste: es solo texto. Lo puedes cambiar tú, o pedírselo a Claude. Y si no te gusta, lo cambias otra vez.


## Para qué sirve en el proyecto

Una cosa más: para qué sirve todo esto en nuestro proyecto.

Las páginas de nuestra plataforma de cursos están hechas de HTML y CSS. Cuando Django las prepare, esas son las plantillas.

No tienes que memorizar nada: puedes abrir cualquier plantilla, pedirle a Claude que la explique, y cambiarla con su ayuda.

Más adelante, el CSS irá en su propio archivo, para que todas las páginas compartan el mismo diseño.


## Si algo sale mal

Si algo sale mal, respira. Es solo un archivo de texto, y siempre puedes volver a pegar el código del archivo de texto.

Si no ves el cambio en el navegador, revisa dos cosas: que guardaste el archivo con Control S, y que pulsaste F5.

Si la página se ve rara, o sin colores, probablemente falta cerrar una etiqueta, o una llave. Pídele a Claude: revisa este archivo y dime qué está mal.

Si no entiendes lo que Claude te pide permiso para hacer, no lo apruebes: pídele que te lo explique primero.

Si algo no se arregla, copia el mensaje exacto y compártelo en los comentarios del video.


## Tu práctica

Resumen: HTML es la estructura, CSS es el diseño, y Claude te explica y cambia el código con palabras sencillas.

Tu práctica, paso uno: crea la carpeta, y el archivo index punto html, con el código del archivo de texto.

Paso dos: ábrelo en el navegador.

Paso tres: abre Claude, y pídele que te explique el archivo línea por línea.

Paso cuatro: pídele que cambie el color del título, y que agregue un botón. Recarga con F5.

Y paso cinco: cambia tú un texto, guarda, y recarga.

Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.

En el siguiente video: Python sin miedo, el lenguaje de nuestra cocina.

