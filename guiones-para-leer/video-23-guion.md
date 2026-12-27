# Video 23: El panel de administración de Django (para principiante absoluto): guion para leer


## Para quién es este video

¿Quieres cambiar los textos de tu sitio sin tocar el código? Este video es para ti.

Hoy conoces el panel de administración de Django, y lo dejas listo para el dueño del sitio.

No hace falta saber programar. Casi todo se hace con clics, y los pocos archivos que escribimos están en un documento de texto, debajo del video.


## Qué vamos a ver

Piensa en el tablero de un negocio. Ahí el dueño cambia los precios y los avisos, sin entrar a la cocina.

Django trae uno ya hecho. Se llama el panel de administración, y se usa desde el navegador.

Lo mejor es que se arma solo, mirando tus modelos. Tú le dices qué tablas mostrar, y él dibuja las pantallas.

Hoy entras con tu usuario de dueño, muestras los ajustes del sitio, y cambias un texto del inicio desde ahí.

Y después creas a una persona de tu equipo que solo puede cambiar esos textos, y nada más.


## Lo que necesitas

Necesitas cuatro cosas.

Uno: el proyecto del video veintidós, con sus veinticuatro pruebas en verde.

Dos: PostgreSQL encendido. Si tu computadora se reinició, puede estar apagado.

Tres: la terminal, dentro de la carpeta lms, con el entorno virtual activo.

Y cuatro: un navegador, y unos cuarenta minutos.


## Primer paso: tu usuario de dueño

Primer paso: crear tu usuario de dueño.

Para entrar al panel necesitas una cuenta especial: el superusuario. Es el dueño, y puede hacerlo todo.

Escribe: python manage punto py createsuperuser.

Te hace tres preguntas. Primero, el nombre de usuario. Elige el que quieras.

Después, tu correo. Puede quedar vacío.

Y la contraseña. No se ve mientras la escribes, y te la pide dos veces. Eso es normal.

Usa una contraseña larga y única, y no se la des a nadie. Este panel manda sobre todo el sitio.

Si es muy corta, o muy parecida a tu usuario, Django te avisa. Elige otra.

Al final dice: Superuser created successfully. Superusuario creado con éxito.

Y si algún día olvidas la contraseña: python manage punto py changepassword, y tu nombre de usuario.


## Segundo paso: entrar al panel

Segundo paso: entrar al panel.

Enciende el servidor: python manage punto py runserver. Y en el navegador abre: barra admin.

Aparece una pantalla de acceso. Escribe tu usuario y tu contraseña.

Si te equivocas, dice: por favor introduzca el nombre de usuario y la clave correctos para una cuenta de personal. Y recuerda que las mayúsculas cuentan.

Adentro ves dos secciones. Autenticación y autorización, con los Grupos. Y Cuentas, con los Usuarios.

Los usuarios están ahí desde el video dieciocho, cuando registramos el modelo Usuario. Los grupos vienen con Django.

Pero fíjate: los ajustes del sitio no aparecen. Django no adivina qué tablas mostrar. Hay que decírselo.


## Tercer paso: registrar los ajustes del sitio

Tercer paso: registrar los ajustes del sitio.

Abre el archivo admin punto py, dentro de la carpeta paginas. Hoy solo tiene un comentario.

Borra todo y escribe cuatro líneas. Importas admin, importas tu modelo, y escribes: admin punto site punto register, y el nombre del modelo.

Guarda y recarga el panel. Ahora hay una sección nueva: Paginas, con Ajustes del sitio.

Entra. Ves una fila con el nombre de tu sitio: la que creaste en el video anterior.

Pero mira dos cosas. Arriba hay un botón para añadir. Y en la lista hay una acción para eliminar.

Nuestra tabla solo admite una fila. Si usas añadir, no crea otra: reemplaza la que ya había, con los valores por defecto. Y si la eliminas, vuelve a nacer vacía.

Eso no sirve para un dueño. Vamos a personalizar el panel.


## Cuarto paso: un panel a la medida

Cuarto paso: un panel a la medida.

Reemplaza el contenido de admin punto py con la versión completa.

Arriba van tres textos que salen en todo el panel: el título de la cabecera, el nombre de la pestaña, y el título de la portada. Los ponemos en español, con el nombre de tu sitio.

Después, una clase para los ajustes. Se llama AjustesSitioAdmin, y la marcamos con arroba admin punto register.

Dentro está fieldsets. Sirve para ordenar los campos en grupos, cada uno con su título. Hacemos dos: Textos principales, con el nombre y el lema; y Página de inicio, con el texto.

Después, has_add_permission, que devuelve False: nadie puede añadir. Y has_delete_permission, igual: nadie puede borrar.

Por último, changelist_view. Una lista de una sola fila no sirve de nada. Así que, al abrir Ajustes del sitio, te lleva directo a la ficha para editarla.

Y un detalle más, en models punto py: un método llamado get_absolute_url. Le dice al panel cuál es la página pública de este objeto. Con él aparece el botón: Ver en el sitio.

Corre manage punto py check. Dice: no issues. Y makemigrations con guion guion check: no changes detected. Un método nuevo no cambia la tabla, y no hace falta una migración.


## Quinto paso: los nombres en español

Quinto paso: los nombres en español.

Todavía dice Paginas, sin tilde. Ese nombre sale de la app.

En apps punto py de paginas, agrega una línea: verbose_name igual a Páginas del sitio. Y en el de cuentas: Cuentas y usuarios.

Un cambio más, en models punto py, dentro de Meta: el nombre del modelo, en singular, será: ajuste del sitio.

Importa. El panel arma frases como: el ajuste del sitio se cambió correctamente. Con ajustes, saldría: el ajustes del sitio. Mal escrito.

Cambiar la Meta de un modelo también pide una migración. Corre makemigrations con guion guion check: avisa que hay un cambio.

Créala con makemigrations, y aplícala con migrate. Se llama cero cero cero dos, y dice: Change Meta options.

Solo cambian los nombres del modelo. No toca tus datos.


## Sexto paso: cambiar un texto desde el panel

Sexto paso: cambiar un texto desde el panel.

Entra a Páginas del sitio, y después a Ajustes del sitio.

Te lleva directo a la ficha. Hay dos grupos de campos, y arriba a la derecha, el botón Ver en el sitio.

Cambia el lema: Aprende a tu ritmo. Y también el texto del inicio.

Pulsa Guardar. Arriba dice: el ajuste del sitio, Cursosia, se cambió correctamente.

Pulsa Ver en el sitio. Ahí está: el lema nuevo, el texto nuevo, y hasta el pie de página.

Cambiaste lo que ve el público sin abrir un archivo, y sin escribir una línea de código.


## Séptimo paso: tu equipo, con grupos y permisos

Séptimo paso: tu equipo.

Hasta ahora entraste tú, el dueño, que puede todo. Pero a veces quieres que otra persona edite los textos, y nada más.

Para eso están los permisos. Django crea cuatro por cada modelo: añadir, ver, cambiar y borrar.

Y para no dar permisos uno por uno, se usan los grupos. Un grupo es un conjunto de permisos con un nombre. Quien entra al grupo, los hereda.

Crea un grupo: en Autenticación y autorización, entra a Grupos y pulsa Añadir. Ponle de nombre: Editores.

En la lista de permisos busca: Can change, ajustes del sitio. Cambiar los ajustes. Pásalo a la lista de elegidos con el botón, y guarda.

Ahora la persona. En Cuentas y usuarios, entra a Usuarios y pulsa Añadir. Un nombre, por ejemplo editora, y una contraseña de práctica. Guarda y continúa editando.

Marca la casilla Es staff. Sin eso, no puede entrar al panel. Y en Grupos, pasa Editores a la lista de elegidos. Guarda.

Abre una ventana privada del navegador, y entra como editora.

Fíjate: solo ve Páginas del sitio, y Ajustes del sitio. No ve los usuarios ni los grupos.

Si intenta abrir la lista de usuarios escribiendo la dirección, el panel responde: cuatrocientos tres, prohibido.

Y si la sacas del grupo, el panel le dice: no cuenta con permiso para ver ni editar nada.

Así funciona el panel de un dueño: cada persona ve solo lo que necesita.

Un consejo: nunca le des a nadie el estado de superusuario solo para editar textos. Un grupo con un permiso es suficiente.


## Octavo paso: las pruebas

Octavo paso: las pruebas.

Corre pytest. Veinticuatro pruebas, en verde: nada se rompió.

Crea el archivo test admin punto py, con once pruebas nuevas.

Comprueban que, sin iniciar sesión, el panel te manda al acceso. Que el dueño ve el panel, con los títulos en español. Que la lista de ajustes te lleva directo a la ficha. Y que la ficha tiene sus dos grupos y el botón de ver en el sitio.

Que un cambio hecho en el panel se ve en el sitio. Que el aviso está bien escrito. Que los ajustes no se añaden ni se borran. Y que el panel lista a los usuarios.

Y las pruebas de permisos: un miembro del equipo sin permisos no ve los ajustes. Un grupo con el permiso sí deja editar. Y un usuario normal, que no es del equipo, no entra al panel.

Para eso, pytest trae un dueño de mentira, llamado admin_client. Todo ocurre en una base aparte, y tus usuarios reales no se tocan.

Corre pytest otra vez: treinta y cinco pruebas, todas en verde. Y verificar punto sh: todo en orden.


## Noveno paso: guardar

Noveno paso: guardar.

Escribe git add, git commit, y la etiqueta video veintitrés.

Y fíjate que se guardó también la migración cero cero cero dos, y las pruebas nuevas.


## Si algo sale mal

Si algo sale mal, hay cinco errores típicos.

Uno: no puedes entrar al panel. El usuario o la contraseña están mal, o esa persona no es del equipo. Revisa las mayúsculas, y la casilla Es staff.

Dos: olvidaste la contraseña. Corre changepassword, con tu nombre de usuario.

Tres: tu modelo no aparece en el panel. Falta registrarlo en admin punto py.

Cuatro: cuatrocientos tres, prohibido. Esa persona no tiene el permiso. Se lo das con un grupo.

Y cinco: no cuenta con permiso para ver ni editar nada. Es del equipo, pero sin ningún permiso. Agrégala a un grupo.

Si ninguno es el tuyo: copia el mensaje exacto, completo, y compártelo en los comentarios. Nunca pegues tu contraseña.


## Tu práctica

Tu práctica, en seis pasos.

Uno: crea tu superusuario y entra al panel. Anota qué secciones ves.

Dos: registra los ajustes con la versión corta, y mira qué pasa con el botón Añadir. Después pon la versión completa.

Tres: cambia el lema desde el panel, y compruébalo en el sitio.

Cuatro: crea el grupo Editores y una persona del equipo. Entra como ella, y anota qué ve y qué no.

Cinco: corre verificar punto sh, y anota cuántas pruebas pasan.

Y seis: pídele a Claude que registre el modelo Usuario con una búsqueda por nombre de usuario, y que te muestre la salida de verificar punto sh. Revisa su cambio con git diff.


## Lo que aprendiste

El panel de Django viene hecho, y se arma solo mirando tus modelos.

Para que un modelo aparezca, se registra en admin punto py.

Con ModelAdmin lo ajustas: los títulos, los campos en grupos, y quién puede añadir o borrar.

Los permisos se dan con grupos, y para entrar al panel hay que ser del equipo.

Y los textos de tu sitio ya se cambian desde el navegador.


## El siguiente video

En el siguiente video: Git como red de seguridad. Vas a equivocarte a propósito, y a volver atrás.

Nos vemos en el video veinticuatro.
