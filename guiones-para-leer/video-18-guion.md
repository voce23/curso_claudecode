# Video 18: Crear el proyecto con Django 6 (para principiante absoluto): guion para leer


## Para quién es este video

Si nunca creaste un proyecto de programación, este video es para ti.

Hoy vas a ver tu plataforma de cursos funcionando en el navegador, por primera vez.

No hace falta saber programar. Vas a copiar los comandos, y yo te explico qué hace cada uno.

Y los comandos están en un archivo de texto, debajo del video.


## Qué vamos a ver

Imagina que vas a construir una casa. En los videos anteriores preparaste el terreno: la herramienta, y el depósito de materiales.

Hoy levantamos la estructura, y encendemos las luces, para comprobar que todo funciona.

Vamos a usar Django, la herramienta con la que se construye la plataforma. Y vamos a aprender cinco palabras.

Proyecto: la carpeta con todo lo de tu plataforma. Servidor: un programa que entrega páginas, y hoy vive en tu computadora. Ajustes: las decisiones del proyecto, como el idioma. Migración: las instrucciones para preparar la base de datos. Y prueba automática: un programa que revisa que todo sigue funcionando.

Y tu proyecto va a quedar en el navegador, con sus pruebas en verde.


## Lo que necesitas

Necesitas cuatro cosas.

Uno: la carpeta lms, con su entorno virtual, del video doce.

Dos: la base de datos PostgreSQL con su usuario cursosia, del video trece.

Tres: un navegador, el que ya usas.

Y cuatro: unos veinte minutos.


## Primer paso: preparar el entorno

Primer paso: preparar el entorno.

En la terminal entra a la carpeta del proyecto: cd, un espacio, lms. Enter.

Ahora activa el entorno virtual: source, un espacio, punto, venv, barra, bin, barra, activate. Enter.

Qué debes ver: al principio de la línea aparece, entre paréntesis, la palabra venv. Eso significa que el entorno está activo.

Ahora instala dos ayudantes nuevos: pip, un espacio, install, un espacio, python, guion, decouple, dos signos de igual, tres punto ocho. Y pytest, guion, django.

Python decouple sirve para leer tus claves desde un archivo secreto. Y pytest django, para las pruebas.

Después, guarda las versiones exactas: pip freeze, mayor que, requirements punto txt.

Comprueba tu Django con: python, un espacio, guion m, un espacio, django, un espacio, dos guiones, version. Debe decir seis punto cero.


## Segundo paso: crear el proyecto

Segundo paso: crear el proyecto.

Escribe: django, guion, admin, un espacio, startproject, un espacio, config, un espacio, y un punto. Enter.

El punto final es importante. Significa: aquí mismo, en esta carpeta. Sin el punto, Django crearía otra carpeta adentro.

Qué debes ver: el comando no dice nada. Es normal. Escribe ls, y aparecen dos cosas nuevas: manage punto py, y una carpeta llamada config.

Manage punto py es el control remoto del proyecto. Con él enciendes el servidor, y preparas la base de datos.

Y la carpeta config guarda los ajustes. Dentro hay un archivo llamado settings, punto, py: los ajustes. Y otro llamado urls, punto, py: el mapa de direcciones de tu sitio.


## Tercer paso: ajustes seguros

Tercer paso: ajustes seguros.

Django crea el archivo de ajustes con una clave secreta escrita adentro. Eso no sirve: ese archivo se sube a Git, y las claves nunca se suben.

Los libros del curso, y la documentación oficial, dicen lo mismo: la clave secreta no va en el código.

Vamos a sacar tres cosas del código, y ponerlas en el archivo punto env, que no se sube.

La primera: SECRET_KEY, la llave maestra de tu sitio. Genérala con: python, guion c, y la instrucción que está en el archivo de comandos. Copia el resultado larguísimo en tu punto env.

La segunda: DEBUG igual a True. Es el modo taller: muestra los errores con detalle. Solo en tu computadora.

Y la tercera: ALLOWED_HOSTS, la lista de direcciones permitidas. Pon: 127 punto 0 punto 0 punto 1, localhost, y cursosia punto test.

En settings, cada una se lee con la palabra config. Y la base de datos ahora es PostgreSQL, con los datos de tu punto env.

Además, cambiamos el idioma a español, y la hora, a La Paz.

Qué debes ver: al escribir python manage punto py check, dice: System check identified no issues. Cero problemas.


## Cuarto paso: tu propio usuario

Cuarto paso: crear tu propio usuario.

Parece raro, pero es un consejo de la documentación oficial: si empiezas un proyecto nuevo, crea tu propio modelo de usuario desde el principio.

Un modelo es la forma de guardar un tipo de datos. El usuario es la persona que entra a tu plataforma.

Hoy será igual al de Django. Pero así, cuando queramos agregarle cosas, como un teléfono, no hay que rehacer nada.

Y tiene que hacerse antes de la primera migración. Después, cambiarlo es muy difícil.

Escribe: python manage punto py startapp cuentas. Una app es un pedazo del proyecto. Esta guardará todo lo de las cuentas.

En el archivo models, escribimos una clase llamada Usuario, que hereda de AbstractUser. Son pocas líneas.

Y en settings, avisamos: AUTH_USER_MODEL igual a cuentas punto Usuario.


## Quinto paso: preparar la base de datos

Quinto paso: preparar la base de datos.

Escribe: python manage punto py makemigrations cuentas. Eso escribe las instrucciones, la migración.

Qué debes ver: Create model Usuario. Se creó una instrucción para guardar usuarios.

Ahora, la ejecutas: python manage punto py migrate.

Qué debes ver: una lista larga. Applying, y el nombre, y al final, OK. Cada línea es una tabla que se creó en PostgreSQL.

Fíjate en una: cuentas, punto, cero cero cero uno, initial, OK. Es la tabla de tu usuario propio. Se creó antes que la del panel de administración, como debe ser.


## Sexto paso: encender el servidor

Sexto paso: encender el servidor.

Escribe: python manage punto py runserver.

Qué debes ver: Starting development server at, http, dos puntos, barra barra, 127 punto 0 punto 0 punto 1, dos puntos, 8000. Esa es la dirección de tu plataforma.

Abre tu navegador, y escribe esa dirección.

Y ahí está: un cohete, y el mensaje: la instalación funcionó con éxito, felicitaciones.

Ese es tu proyecto, funcionando por primera vez. Todavía no tiene páginas propias: la veremos en el siguiente video.

También funciona la pantalla de acceso del panel de administración. Escribe, después de la dirección, barra, admin. La usaremos pronto.

Para apagar el servidor, vuelve a la terminal, y pulsa Control y C.

Una nota sobre las seguridades. Si alguien intenta entrar con otra dirección, que no está en tu lista, Django responde con un error cuatrocientos. Es la lista de direcciones permitidas, trabajando.


## Séptimo paso: las pruebas

Séptimo paso: las pruebas.

Una prueba automática es un programa que revisa que tu proyecto funciona. Cada vez que cambies algo, la ejecutas, y sabes si rompiste algo.

Ya dejé tres pruebas. Una revisa que tu usuario es el propio. Otra, que se puede crear un usuario en la base. Y otra, que la pantalla del panel carga.

Antes, un permiso. Para probar, pytest crea una base de datos temporal, y tu usuario cursosia todavía no puede. Escribe: sudo, un espacio, guion u, un espacio, postgres, psql, guion c, y la instrucción del archivo de comandos: ALTER ROLE cursosia CREATEDB. Te pide tu clave de sudo.

Qué debes ver: ALTER ROLE.

Ahora escribe: python, guion m, pytest. Y debes ver: tres, passed. Tres pruebas pasaron, en verde.


## Guardar tu trabajo

Ya funciona. Hora de guardarlo.

Escribe: git status. Fíjate en lo que aparece: config, cuentas, manage punto py, y las pruebas. Y fíjate en lo que no aparece: el archivo punto env. Está en el punto gitignore, y no se sube. Tus claves están a salvo.

Después: git add, un espacio, punto. Y git commit, con un mensaje. Y la etiqueta: git tag video guion dieciocho.

Como en el video ocho: una etiqueta por video, para volver a este momento cuando quieras.

Y una última cosa: ya completé la hoja del proyecto. En claude punto m d, ahora dice cómo se ejecuta Cursosia: tres comandos.


## Si algo sale mal

Si algo sale mal, respira. Estos son los errores de verdad que aparecieron en mis pruebas.

Uno: No module named django. El entorno virtual no está activo. Repite el primer paso: source, punto, venv, bin, activate.

Dos: UndefinedValueError, SECRET_KEY not found. Falta la clave en tu punto env. Genérala, y agrégala.

Tres: la autentificación password falló, o en inglés, password authentication failed. La contraseña de tu punto env no es la de la base de datos. Revísala.

Cuatro: Error, that port is already in use. Ya hay un servidor encendido. Apágalo con Control y C, o usa otro puerto: runserver, y el número, por ejemplo, 8001.

Cinco: Invalid HTTP_HOST header. La dirección con la que entraste no está en ALLOWED_HOSTS. Agrégala a la lista, y reinicia.

Y seis: se ha denegado el permiso para crear la base de datos, o en inglés, permission denied to create database. Falta el permiso de CREATEDB del séptimo paso.

Si algo no se arregla, copia el mensaje exacto y compártelo en los comentarios.


## Tu práctica

Resumen: creaste el proyecto, sacaste las claves del código, hiciste tu propio usuario, preparaste la base, encendiste el servidor, y pasaste las pruebas.

Tu práctica, paso uno: activa el entorno e instala los ayudantes.

Paso dos: crea el proyecto con startproject y el punto.

Paso tres: pon tus claves en el punto env, y revisa con check.

Paso cuatro: crea tu usuario propio, y ejecuta las migraciones.

Paso cinco: enciende el servidor, y mira tu página en el navegador.

Y paso seis: ejecuta pytest, hasta ver tres passed.

Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.

Recuerda: no hace falta que te salga a la primera. Repetir el ejercicio es parte de aprender.

En el siguiente video: tu primera página propia, con direcciones, vistas, y plantillas.
