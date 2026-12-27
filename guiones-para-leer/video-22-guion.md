# Video 22: Modelos y migraciones: la base de datos con PostgreSQL (para principiante absoluto): guion para leer


## Para quién es este video

¿Quieres que tu sitio guarde información, y no sabes por dónde empezar? Este video es para ti.

Hoy creas tu primera tabla en la base de datos, y la conectas con la página de inicio.

No hace falta saber de bases de datos. Copias los archivos, y yo te explico qué hace cada línea.

Y los comandos y los archivos están en un documento de texto, debajo del video.


## Qué vamos a ver

Imagina una hoja de cálculo. Tiene columnas, con un nombre cada una. Y filas, con los datos. Eso es una tabla.

Una base de datos es un archivero con muchas de esas hojas. Y PostgreSQL es el archivero que instalaste en el video trece.

Pero Django no te obliga a hablar con el archivero en su idioma, que se llama SQL. Tú escribes Python, y Django traduce. Ese traductor se llama ORM.

Tú escribes un modelo: el plano de la tabla, hecho con una clase de Python.

Después, una migración: las instrucciones de obra para construir la tabla de verdad.

Hoy lo usamos para algo real: guardar el nombre del sitio, su lema y el texto del inicio. Así dejan de estar escritos dentro del código.


## Lo que necesitas

Necesitas cuatro cosas.

Uno: el proyecto del video veintiuno, con sus quince pruebas en verde.

Dos: PostgreSQL encendido. Si tu computadora se reinició, puede estar apagado.

Tres: la terminal, dentro de la carpeta lms, con el entorno virtual activo.

Y cuatro: unos cuarenta minutos.


## Primer paso: el modelo

Primer paso: escribir el modelo, el plano de la tabla.

Abre el archivo models punto py, dentro de la carpeta paginas. Hoy solo tiene un comentario. Borra todo y escribe la clase.

La clase se llama AjustesSitio. Cada clase de este archivo se convierte en una tabla.

Dentro hay tres campos. Cada campo será una columna.

El primero es el nombre del sitio. Es un CharField: texto corto, con un máximo de sesenta letras.

El segundo es el lema. También texto corto, de hasta ciento veinte.

Y el tercero es el texto del inicio. Es un TextField: texto largo, sin límite. Con blank igual a True se puede dejar vacío.

Cada campo lleva un valor por defecto: lo que vale si no dices nada. Por ejemplo, el nombre vale Cursosia.

Ojo con esto: ese valor lo pone Django, desde Python. No lo pone la base de datos. Lo vamos a comprobar en un momento.

Más abajo hay tres cosas más. La clase Meta, con el nombre bonito en español.

El método str, con dos guiones bajos a cada lado: cuando muestres un objeto, saldrá su nombre, y no algo raro.

Y el método cargar: devuelve los ajustes, y si la tabla está vacía, crea la fila con los valores por defecto.

Esta tabla tendrá una sola fila: los ajustes son de todo el sitio, no hacen falta dos. Por eso el método save siempre guarda en la fila número uno.

Y fíjate: todavía no existe ninguna tabla. Solo escribiste el plano.


## Segundo paso: la migración

Segundo paso: la migración. Son las instrucciones para construir la tabla.

Primero corre verificar punto sh, la rutina del video anterior. Se detiene en el paso tres, y dice: hay cambios en los modelos sin migración. Es lo correcto: cambiaste el plano, y falta la orden de obra.

Mira cómo está ahora. Escribe: python manage punto py showmigrations paginas. Dice: no migrations. Ninguna.

Crea la migración: makemigrations, un espacio, paginas. Dice que creó el archivo cero cero cero uno initial, y: Create model AjustesSitio.

Ese archivo queda en la carpeta migrations. Es Python normal, y se guarda en Git junto con el resto del proyecto.

La documentación oficial de Django las compara con un control de versiones para tu base de datos. makemigrations prepara el cambio, como un commit, y migrate lo aplica.

Antes de aplicarla, mira qué va a hacer, sin hacerlo: sqlmigrate, paginas, cero cero cero uno.

Te muestra el SQL: un CREATE TABLE. El nombre de la tabla junta el de la app y el del modelo: paginas, guion bajo, ajustessitio.

Tiene cuatro columnas: el id, que Django agrega solo, y tus tres campos.

Vuelve a mirar con showmigrations. Ahora aparece con un cuadrito vacío: existe, pero todavía no se aplicó.

Ahora sí: python manage punto py migrate. Dice: Applying paginas punto cero cero cero uno initial, OK.

Y showmigrations otra vez: el cuadrito tiene una equis. Aplicada. La tabla existe.


## Tercer paso: mirar la tabla en PostgreSQL

Tercer paso: mirar la tabla con tus propios ojos, directamente en PostgreSQL.

Escribe: python manage punto py dbshell. Se abre psql, el programa de PostgreSQL. Django le pasa tu usuario y tu base; tú no escribes la contraseña.

Escribe barra invertida, la letra d, un espacio, y el nombre de la tabla. Barra invertida d significa: descríbeme esta tabla.

Ahí están las cuatro columnas, con sus tipos. Y el id es la clave primaria: el número único de cada fila.

Fíjate en la columna que dice valor por omisión. Está vacía en el nombre y en el lema. Es lo que dije: el valor por defecto no está en la base. Lo pone Django.

Ahora escribe SELECT, un asterisco, FROM, el nombre de la tabla, y punto y coma. Dice: cero filas. La tabla existe, pero está vacía.

Para salir: barra invertida, la letra q.


## Cuarto paso: crear, leer y cambiar datos desde Python

Cuarto paso: guardar datos, sin escribir SQL. Usamos el shell de Django: python manage punto py shell.

Es un Python que ya tiene tu proyecto cargado. Importa el modelo, y cuenta las filas: cero.

Ahora llama a cargar. Devuelve Cursosia: ese es el nombre que mostró el método str. Cuenta otra vez: uno. Cargar creó la fila con los valores por defecto.

Lee el lema: Cursos en línea, a tu ritmo.

Cámbialo: lema igual a Aprende a tu ritmo. Y mira qué hay en la base: sigue diciendo lo de antes. Cambiar el objeto no cambia la base. Falta guardar.

Escribe save. Ahora sí, la base dice: Aprende a tu ritmo.

Y un tropiezo típico. Crea un objeto nuevo, con otro nombre, y guárdalo. La tabla sigue con una sola fila. Pero mira el lema: volvió al de antes.

Un objeto nuevo reemplaza la fila entera. Por eso los cambios se hacen siempre sobre el objeto que te devuelve cargar.

Sal con exit. El nombre quedó como Otro nombre. Déjalo así: lo vamos a ver en la página.


## Quinto paso: la página usa la tabla

Quinto paso: que la página muestre lo que hay en la base.

Abre views punto py. Hay una función nueva: carga los ajustes, y arma los textos con el nombre, el lema y el texto del inicio. Las dos vistas, inicio y acerca, la usan.

Antes, el nombre y el lema estaban escritos a mano dentro de la vista. Ahora vienen de la base.

En la plantilla del inicio, el texto fijo se cambia por la variable texto inicio.

Y en base punto html, el pie de página: antes llevaba el lema escrito a mano, y ahora usa la variable lema. Así cambia en todas las páginas a la vez.

Enciende el servidor y abre la página. Dice: Otro nombre. ¿Te acuerdas? Es el que dejamos en el shell. Los textos vienen de la base, no del código.

Detén el servidor y arregla los datos, otra vez desde el shell: nombre igual a Cursosia, texto del inicio igual a Pronto abrimos las inscripciones, y guardar.

Enciende de nuevo, y recarga: ya dice Cursosia, y el texto nuevo. Cambiaste lo que ve el público sin tocar un solo archivo.

En el siguiente video lo haremos desde el panel de administración, sin shell.


## Sexto paso: las pruebas

Sexto paso: las pruebas.

Corre pytest. Fallan siete pruebas. El error dice: Database access not allowed. Acceso a la base no permitido.

Pasa porque las páginas ahora consultan la base, y pytest bloquea ese acceso hasta que la prueba lo pida.

La solución: en los dos archivos de pruebas de las páginas, arriba escribe import pytest. Y después de los import, una línea: pytestmark igual a pytest punto mark punto django guion bajo db.

Esa marca dice: estas pruebas pueden usar la base. Y cada una usa una base aparte, de prueba, que se borra sola. Tus datos no se tocan.

Ahora crea el archivo test ajustes punto py, con nueve pruebas nuevas.

Comprueban que la tabla empieza vacía y que cargar crea la fila. Que cargar dos veces no la duplica. Que un cambio guardado se queda. Que solo puede haber una fila.

Comprueban el tropiezo del objeto nuevo. El nombre de la tabla y el texto del objeto. Y que la página muestra los textos de la base.

Corre pytest otra vez: veinticuatro pruebas, todas en verde. Quince de antes, y nueve nuevas.

Ahora la rutina: verificar punto sh. Cuatro pasos. Esta vez el paso tres dice: No changes detected. Ya no falta ninguna migración.

Y al final: todo en orden. Lo último lo haces tú: abrir el sitio, y mirarlo.


## Séptimo paso: guardar

Séptimo paso: guardar.

Escribe git add, git commit, y la etiqueta video veintidós.

Y fíjate que se guardó también la migración, la que está en la carpeta migrations.


## Octavo paso: cambiar el modelo, una migración nueva

Octavo paso: ¿qué pasa si después cambias el modelo? Lo probamos en una rama de prueba, para no ensuciar lo que ya funciona.

Crea la rama: git switch, guion c, prueba guion campo.

En models punto py, agrega un campo nuevo: correo de contacto, un EmailField, que puede quedar vacío.

Corre verificar punto sh. Se detiene en el paso tres: falta la migración.

Corre makemigrations. Crea otro archivo: cero cero cero dos, Add field correo contacto. No toca el cero cero cero uno.

Mira el SQL: un ALTER TABLE, que solo agrega la columna. Tus datos no se tocan.

Aplícala con migrate. Y la columna aparece en la tabla.

La documentación oficial dice que casi nunca necesitas editar una migración a mano. Y una que ya aplicaste, mejor no la toques: crea otra nueva.

Como era solo una prueba, la deshacemos. Escribe: migrate, paginas, cero cero cero uno. Dice: Unapplying, OK. La columna desaparece de la base.

Después: git restore, borra el archivo cero cero cero dos, vuelve a main, y borra la rama.

Corre verificar punto sh otra vez: todo en orden. Quedó todo como antes.


## Si algo sale mal

Si algo sale mal, hay tres errores típicos.

Uno: no existe la relación, paginas guion bajo ajustessitio. Escribiste el modelo y la vista, pero falta crear la tabla. Corre migrate.

Dos: Database access not allowed. Una prueba toca la base sin permiso. Agrega la marca django db.

Tres: connection refused. PostgreSQL está apagado. Enciéndelo con sudo systemctl start postgresql.

Y si ninguno es el tuyo: copia el mensaje exacto, completo, y compártelo en los comentarios. Nunca pegues tu contraseña.


## Tu práctica

Tu práctica, en cinco pasos.

Uno: crea el modelo, la migración, y aplícala. Anota qué dice showmigrations antes y después.

Dos: mira la tabla con dbshell, y anota las columnas.

Tres: en el shell, cambia el lema, guarda, y recarga la página.

Cuatro: corre verificar punto sh, y anota cuántas pruebas pasan.

Y cinco: pídele a Claude que agregue el campo correo de contacto, que corra verificar punto sh, y que te muestre la salida. Revisa que haya creado una migración nueva, la cero cero cero dos, y que no haya tocado la cero cero cero uno.


## Lo que aprendiste

Un modelo es el plano de una tabla, escrito en Python.

Una migración son las instrucciones para construirla: makemigrations las crea, y migrate las aplica.

Con showmigrations ves cuáles ya se aplicaron, y con sqlmigrate ves el SQL sin ejecutarlo.

Y con el shell guardas y lees datos, sin escribir SQL.

Tu sitio ya no tiene sus textos escritos en el código: viven en la base de datos.


## El siguiente video

En el siguiente video: el panel de administración de Django. Ya viene hecho, y con él cambiarás estos textos desde el navegador, con un formulario.

Nos vemos en el video veintitrés.
