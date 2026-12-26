# Video 13: PostgreSQL en tu computadora (para principiante absoluto): guion para leer


## Para quién es este video

Si base de datos te suena a algo muy técnico, este video es para ti.

Hoy instalas PostgreSQL, lo enciendes, y creas la base de datos de nuestro proyecto.

Y para terminar, haces que Python hable con ella, y te conteste.

Los comandos y el código están en un archivo de texto, debajo del video.


## Qué vamos a ver

Te acuerdas de la despensa del video nueve, donde se guardan los ingredientes de la página.

PostgreSQL es el encargado de esa despensa: guarda la información, y la entrega cuando se la piden.

Es un programa que tiene que estar encendido, como una tienda que tiene que estar abierta.

Dentro de PostgreSQL crearemos nuestro propio estante: una base de datos llamada cursosia.

Piénsalo así: PostgreSQL es el edificio, tu base de datos es un departamento, y tu usuario tiene la llave de ese departamento.

Y una llave para abrirlo: un usuario, con su contraseña.

Esa contraseña es un secreto, así que no se escribe en cualquier archivo. Ya verás dónde va.


## Lo que necesitas

Necesitas cuatro cosas.

Uno: Debian, y tu contraseña de administrador, como en el video tres.

Dos: la carpeta cursosia con su entorno virtual, del video doce.

Tres: conexión a internet para descargar.

Y cuatro: unos veinte minutos.

Si te falta algo de esto, mira los videos anteriores: ahí lo dejamos listo.


## Primer paso: instalar PostgreSQL

Primer paso: instalar PostgreSQL.

Escribe: sudo, un espacio, apt, un espacio, install, un espacio, postgresql. Pulsa Enter.

Te pide tu contraseña de administrador, y no se ve al escribirla. Es normal.

Apt te muestra lo que va a instalar, y te pregunta si quieres continuar. Escribe la letra s, y Enter.

Si PostgreSQL ya estaba instalado, apt te lo dirá, y no pasa nada. Pasa al siguiente paso.

En Mac y en Windows se instala distinto. Los pasos están en el archivo de texto.


## Segundo paso: encenderlo

Segundo paso: encender PostgreSQL.

Escribe: sudo, un espacio, systemctl, un espacio, start, un espacio, postgresql.

Para comprobar que está encendido, escribe: pg guion lsclusters.

Qué debes ver: una línea que dice main, el puerto cinco cuatro tres dos, y la palabra online. Online significa: encendido.

El puerto es como la puerta por donde se entra a PostgreSQL. El de siempre es el cinco cuatro tres dos.

Una cosa importante: si apagas la computadora, PostgreSQL se apaga. Mientras trabajes en el proyecto, comprueba que esté encendido.

En Mac y en Windows, encenderlo es distinto. Cómo hacerlo también está en el archivo de texto.


## Tercer paso: entrar a PostgreSQL

Tercer paso: entrar como administrador de la base.

Escribe: sudo, un espacio, guion u, un espacio, postgres, un espacio, psql.

Ese es el usuario administrador de PostgreSQL: puede hacer todo. Por eso lo usamos solo para crear tu usuario y tu base.

Qué debes ver: un nuevo prompt que dice postgres, signo de número. Estás dentro de PostgreSQL.

Aquí se habla en SQL, el idioma de las bases de datos. Escribe: select, un espacio, version, paréntesis, punto y coma.

Verás la versión de PostgreSQL, por ejemplo, diecisiete. Para salir, escribe: barra invertida, q.


## Cuarto paso: tu usuario y tu base

Cuarto paso: crear tu usuario y tu base de datos.

Escribe: sudo, un espacio, guion u, un espacio, postgres, un espacio, createuser, un espacio, guion guion pwprompt, un espacio, cursosia.

Te pide inventar una contraseña, dos veces. Escribe una tuya, y guárdala bien: no se verá al escribirla.

Ahora la base: sudo, guion u, postgres, createdb, un espacio, guion guion owner igual cursosia, un espacio, cursosia.

Eso crea una base de datos llamada cursosia, y le dice que el dueño es tu usuario.

Usamos el mismo nombre, cursosia, para el usuario y para la base: así es fácil recordarlos.


## Quinto paso: probar tu llave

Quinto paso: probar tu llave.

Escribe: psql, un espacio, guion h, un espacio, localhost, un espacio, guion U, un espacio, cursosia, un espacio, guion d, un espacio, cursosia.

Localhost es la dirección de tu propia computadora: la misma idea que cursosia punto test, del video nueve.

Te pide la contraseña que inventaste. Escríbela, y Enter.

Qué debes ver: un prompt que dice cursosia, signo de mayor. Entraste con tu propio usuario, a tu propia base.

Para jugar un poco, crea una tabla de prueba. Está en el archivo de texto: copia, pega, y mira.

Una tabla es como una hoja de cálculo, ¿te acuerdas? Cada fila es un dato. Cuando termines, la borramos.

Para salir, otra vez barra invertida, q.


## Sexto paso: el archivo punto env

Sexto paso: guardar los datos de conexión.

En tu carpeta cursosia, crea el archivo punto env. Copia el modelo del archivo de texto, y pon tu contraseña.

Los nombres que pones ahí son los que Django leerá después: la base, el usuario, la contraseña, la dirección y el puerto.

Este es el archivo de los secretos. Por eso lo pusimos en el punto gitignore, en el video doce: nunca se sube a Git.

Y fíjate en una trampa: Claude puede leer ese archivo sin pedirte permiso. Por eso, nunca le pegues tu contraseña, ni le pidas que lo abra.

Acuérdate de la regla de denegar del video siete: ahí puedes prohibirle que lea el punto env.


## Séptimo paso: conectar desde Python

Séptimo paso: que Python hable con la base.

Activa tu entorno virtual. Y escribe: pip install, y entre comillas: psycopg, corchete, binary, corchete.

Si el comando pip no se encuentra, acuérdate de activar el entorno, como en el video doce.

Psycopg es el intérprete: el traductor entre Python y PostgreSQL.

Guarda la lista otra vez: pip freeze, mayor que, requirements punto t x t. Ahora incluye psycopg.

Crea el archivo comprobar guion bd punto p y. Copia su código del archivo de texto: lee tu punto env, y se conecta.

Ejecútalo: python, un espacio, comprobar guion bd punto p y.

Qué debes ver: tu usuario, el nombre de la base, y la versión de PostgreSQL. Si lo ves, tu proyecto ya tiene base de datos.


## Octavo paso: leerlo con Claude

Octavo paso: que Claude te lo explique.

Abre Claude en tu carpeta, y pídele: Explícame el archivo comprobar guion bd punto p y, con palabras muy sencillas. No cambies nada.

Qué debes ver: Claude explica cómo el programa lee los datos del punto env, se conecta, y muestra tres cosas.


## Los errores más comunes

Los errores más comunes, y qué significan.

Si dice conexión rehusada, PostgreSQL está apagado. Enciéndelo con el comando del segundo paso.

Si dice la autentificación password falló, la contraseña no es la que inventaste. Revisa tu punto env.

Si dice no existe la base de datos, el nombre está mal escrito, o no creaste la base.

Y si dice autentificación peer falló, o no existe el rol, entraste sin usar tu usuario. Usa el comando con guion h localhost.

Y un consejo: antes de preocuparte, mira primero si PostgreSQL está encendido. Casi siempre es eso.


## Para qué sirve en el proyecto

Una cosa más: para qué sirve todo esto en el proyecto.

Django usará exactamente estos datos para guardar usuarios, cursos y pagos. Lo conectamos en el video dieciocho.

El proyecto del curso ya tiene esta base, con una etiqueta de Git llamada video trece. Sin contraseñas: solo el modelo.


## Si algo sale mal

Si algo sale mal, respira. Nada de esto puede dañar tu computadora, y puedes borrar la base y crearla de nuevo.

Si no te acuerdas de la contraseña, no pasa nada: se cambia con un comando, desde el usuario administrador.

Y si algo se pone muy raro, puedes borrar la base y crearla otra vez: por eso lo practicamos con datos de prueba.

Si algo no se arregla, copia el mensaje exacto, pero sin tu contraseña, y compártelo en los comentarios.


## Tu práctica

Resumen: PostgreSQL es la despensa, la base cursosia es tu estante, el usuario es la llave, y el punto env guarda el secreto.

Tu práctica, paso uno: instala y enciende PostgreSQL, y comprueba que diga online.

Paso dos: crea el usuario y la base cursosia.

Paso tres: entra con tu usuario, y crea una tabla de prueba.

Paso cuatro: guarda los datos en el punto env.

Paso cinco: instala psycopg, y ejecuta comprobar guion bd.

Y paso seis: pídele a Claude que te explique el programa.

Si algo no funcionó, copia el mensaje exacto, sin tu contraseña, y compártelo en los comentarios.

Recuerda: no hace falta que te salga a la primera. Repetir el ejercicio es parte de aprender.

En el siguiente video: cómo funciona una sesión de Claude Code, y qué recuerda.

