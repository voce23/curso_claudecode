# Video 11: Python sin miedo: variables, funciones y archivos (para principiante absoluto): guion para leer


## Para quién es este video

Si Python te da miedo, este video es para ti.

Hoy vas a escribir y ejecutar un programa de verdad, de siete líneas, sin haber programado nunca.

Vas a entender tres ideas: variable, función y archivo. Y cuando te trabes, Claude te lo explica.

Los comandos y el código están en un archivo de texto, debajo del video.


## Qué vamos a ver

Python es el lenguaje en el que está hecha nuestra cocina, Django. Por eso conviene conocerlo un poco.

Una variable es una caja con una etiqueta: en la etiqueta va el nombre, y dentro, un dato.

Una función es una receta: le das ingredientes, sigue unos pasos, y te devuelve un resultado.

Y un archivo es la hoja donde escribes la receta. Los de Python terminan en punto p y.

Y un programa es una lista de instrucciones que la computadora sigue de arriba hacia abajo, una línea a la vez.

No te preocupes por memorizar las palabras: las vas a ver muchas veces en los próximos videos, hasta que te resulten familiares.


## Lo que necesitas

Necesitas tres cosas.

Uno: Python. Casi todas las computadoras con Linux ya lo traen. Lo comprobamos ahora mismo.

Dos: VS Code y la terminal, como en los videos anteriores.

Y tres: unos veinte minutos. Y puedes pedirle ayuda a Claude cuando quieras.

Django seis necesita Python tres punto doce o más: por eso miramos el número de la versión.


## Primer paso: comprobar Python

Primer paso: comprobar que Python está instalado.

Escribe: python3, un espacio, dos guiones seguidos, y la palabra version. Pulsa Enter.

Qué debes ver: la palabra Python y un número, como tres punto trece. Si empieza por tres punto doce o más, vas bien.

En Linux y en Mac se escribe python3. En Windows, se escribe py. Si no aparece nada, lo preparamos en el video doce.

Una trampa de novato: si escribes solo python, sin el tres, Debian dice que no encuentra la orden. Es normal: usa python3.


## Segundo paso: tu primer programa

Segundo paso: tu primer programa.

En la terminal, escribe: mkdir, un espacio, mi guion python. Entra con cd, y abre el editor con code, un espacio, y un punto.

Crea un archivo nuevo, llámalo hola punto p y, y escribe una sola línea: print, paréntesis, comillas, Hola, mundo, comillas, paréntesis.

print significa mostrar en pantalla. Lo que va entre comillas es texto. Guarda con Control S.

Ahora ejecútalo: en la terminal, python3, un espacio, hola punto p y.

Qué debes ver: Hola, mundo. Acabas de ejecutar tu primer programa.

Python leyó tu archivo de arriba hacia abajo, y hizo lo que decía cada línea. Así funcionan todos los programas.


## Tercer paso: las variables

Tercer paso: las variables.

Crea otro archivo, cursos punto p y. Escribe: nombre, igual, comillas, Ana, comillas.

Eso crea una caja llamada nombre, y guarda dentro la palabra Ana. Las comillas dicen que es texto.

En la línea siguiente escribe: cursos, igual, tres. Sin comillas, porque es un número.

Los textos llevan comillas. Los números, no. Esa es la diferencia más importante.

Puedes cambiar lo que hay en la caja: si escribes nombre igual Luis, ahora la caja guarda Luis.

Y para ver lo que hay dentro, usas print con el nombre de la caja entre paréntesis. Pruébalo.

Los nombres de las cajas van sin espacios y sin tildes. Por ejemplo: nombre, o cursos.


## Cuarto paso: la función

Cuarto paso: la función.

Escribe: def, un espacio, saludar, y entre paréntesis: persona, coma, cantidad. Y dos puntos al final.

Esa línea crea la receta y le pone nombre: saludar. Persona y cantidad son los ingredientes que necesita.

Para no equivocarte al teclear, copia el código completo del archivo de texto, y pégalo.

Fíjate en la línea de abajo: empieza con cuatro espacios. En Python, esos espacios dicen: esta línea pertenece a la receta. Se llama sangría.

Y return significa devuelve: es lo que la receta te entrega al final.

La última línea pone todo en marcha: print, y dentro, saludar, con el nombre y los cursos.

Ejecútalo: python3, un espacio, cursos punto p y. Qué debes ver: Hola, Ana. Tienes 3 cursos.

Cambia Ana por tu nombre, guarda, y ejecútalo otra vez. La receta es la misma, pero el resultado cambia.

Y lo mejor de una receta es que la puedes usar muchas veces, con otros ingredientes, sin escribirla otra vez.

Una cosa útil más: las líneas que empiezan con el signo numeral son comentarios. Python las ignora: sirven para dejarte notas.


## Quinto paso: leer un archivo

Quinto paso: leer un archivo.

Un programa también puede leer otro archivo. Crea uno de texto, llamado lista punto t x t, con tres líneas: tres nombres de cursos.

Y un programa nuevo, leer punto p y, que abre ese archivo, lo muestra, y lo cierra. Copia su código del archivo de texto.

Ejecútalo. Qué debes ver: las tres líneas de tu lista, tal como las escribiste.

Importante: el archivo de texto y el programa tienen que estar en la misma carpeta, para que Python lo encuentre.

Esto es lo que hace Django todo el tiempo: leer archivos, como las plantillas del video diez, y mostrarlos.


## Sexto paso: leerlo con Claude

Sexto paso: leerlo con Claude.

Abre Claude en tu carpeta: claude, un espacio, dos guiones seguidos, permission, guion, mode, un espacio, manual.

Escribe: Explícame el archivo cursos punto p y línea por línea, con palabras muy sencillas. No cambies nada.

Qué debes ver: Claude explica cada línea con comparaciones, como una cajita para la variable, y una receta para la función.

Y si no entiendes un error, pégaselo a Claude y pregúntale qué significa. Es el mejor momento para usarlo.

También puedes pedirle a Claude que escriba una función nueva. Pero léela primero, y entiéndela, antes de ejecutarla.


## Leer los errores

Los errores no son fracasos: son mensajes. Python te dice qué pasó, y en qué línea.

Un error puede dar miedo la primera vez, porque sale en inglés y largo. Pero casi siempre es algo muy pequeño: una comilla, un espacio.

Lee siempre la última línea del mensaje: ahí está el nombre del error y lo que falló.

Si olvidas la sangría, dice IndentationError: esperaba un bloque con sangría. Deja cuatro espacios, y listo.

Si escribes un nombre que no existe, dice NameError: ese nombre no está definido. Revisa cómo lo escribiste.

Si olvidas cerrar las comillas, dice SyntaxError: texto sin cerrar. Cierra las comillas.

Y si pides un archivo que no existe, dice FileNotFoundError: no encuentra el archivo. Revisa el nombre y la carpeta.


## Para qué sirve en el proyecto

Una cosa más: para qué sirve esto en nuestro proyecto.

Django está escrito en Python. La vista del video nueve, la que prepara la lista de cursos, es una función, como saludar.

No tienes que memorizar nada: con leer una función y preguntarle a Claude, ya puedes seguir el proyecto.


## Si algo sale mal

Si algo sale mal, respira. Un error solo es un mensaje: no rompe tu computadora.

Si dice que no encuentra la orden python, escribe python3, con el tres.

Si cambiaste algo y ya no funciona, vuelve a copiar el código del archivo de texto: siempre está ahí.

Si dice IndentationError, revisa que la línea de la función empiece con cuatro espacios.

Si algo no se arregla, copia el mensaje exacto y compártelo en los comentarios.


## Tu práctica

Resumen: una variable es una caja, una función es una receta, un archivo es una hoja, y Claude te explica lo que no entiendas.

Tu práctica, paso uno: comprueba tu versión de Python.

Paso dos: crea hola punto p y, y ejecútalo.

Paso tres: crea cursos punto p y, con la variable y la función, y cámbiale el nombre.

Paso cuatro: pídele a Claude que te lo explique línea por línea.

Y paso cinco: provoca un error a propósito, como olvidar la sangría, y léelo.

Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.

Recuerda: no hace falta que te salga a la primera. Repetir el ejercicio es parte de aprender.

En el siguiente video: preparar tu computadora para el proyecto, con entornos virtuales.

