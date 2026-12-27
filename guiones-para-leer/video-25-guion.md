# Video 25: Formularios y validación: recibir datos con seguridad (para principiante absoluto): guion para leer


## Para quién es este video

¿Quieres que tu sitio reciba mensajes de forma segura? Este video es para ti.

Hoy creas una página de contacto, con un formulario que revisa lo que escriben, y que se protege.

No hace falta saber programar. Copias los archivos, y yo te explico qué hace cada uno. Y están en un documento de texto, debajo del video.


## Qué vamos a ver

Un formulario es como una tarjeta en papel. La persona la llena, y te la entrega.

Tu trabajo es revisarla antes de guardarla. ¿El nombre está lleno? ¿El correo parece un correo? ¿El mensaje dice algo? Eso se llama validación.

Y hay una regla de oro: todo lo que llega de afuera es sospechoso, hasta que lo revisas en el servidor.

Django te ayuda con el portero: el formulario revisa todo lo que entra. Y con dos protecciones: un token secreto, y el escape del texto.

Y los mensajes quedan guardados, para que el dueño los lea desde el panel de administración.


## Lo que necesitas

Necesitas cuatro cosas.

Uno: el proyecto del video veinticuatro, con sus treinta y cinco pruebas en verde.

Dos: PostgreSQL encendido. Si tu computadora se reinició, puede estar apagado.

Tres: la terminal, dentro de la carpeta lms, con el entorno virtual activo.

Y cuatro: tu usuario del panel, del video veintitrés, y una hora.

Y recuerda la regla del video anterior: antes de un cambio grande, tu trabajo ya guardado con commit.


## Dos ideas previas

Dos ideas, antes de escribir.

Primera: GET y POST. Cuando abres una página, el navegador pregunta. Eso es GET. Cuando pulsas Enviar, el navegador entrega datos. Eso es POST.

La regla práctica: si repetir la petición no cambia nada, es GET. Si repetirla crea duplicados, es POST. Un formulario que guarda algo usa POST.

Segunda: valida siempre en el servidor. El navegador puede revisar también, pero alguien puede saltarse esa revisión.

La buena noticia: en Django defines las reglas una sola vez, y el formulario las aplica.


## Primer paso: el modelo

Primer paso: el modelo. Necesitamos dónde guardar los mensajes.

Al final de models punto py, agrega una clase nueva: MensajeContacto.

Tiene cinco campos. El nombre, de hasta ochenta letras. El correo, con EmailField: un texto que debe parecer un correo. Y el mensaje, un texto largo.

Después, la fecha de recepción. Con auto_now_add igual a True, la pone Django solo, al crear el mensaje.

Y leído: una casilla para que el dueño marque los que ya leyó. Nace en falso.

En Meta, ordering con un signo menos antes de creado: del más nuevo al más viejo. Y los nombres en español, en singular y en plural.

Corre makemigrations, y migrate. Dice: Create model MensajeContacto, y después: Applying, cero cero cero tres, OK.


## Segundo paso: el formulario

Segundo paso: el formulario. Es el portero.

Django tiene dos clases. Form, para formularios sueltos. Y ModelForm, para formularios atados a un modelo. Usamos ModelForm.

Crea forms punto py, y escribe la clase ContactoForm. Dentro, una clase Meta.

Dice de qué modelo es, y cuáles campos muestra: nombre, correo y mensaje. La fecha y la casilla de leído no las llena el visitante.

Las reglas básicas vienen del modelo. El nombre es obligatorio y tiene un máximo. El correo debe parecer un correo. Tú no las escribes: Django las deduce.

Pero agregamos una regla propia: clean_mensaje. Los métodos que empiezan con clean guion bajo se ejecutan al validar ese campo.

Quita los espacios de los extremos. Y si quedan menos de diez letras, lanza un error con un mensaje que verá la persona.


## Tercer paso: la vista y la dirección

Tercer paso: la vista.

La vista decide qué hacer. Si llega un GET, muestra el formulario vacío. Si llega un POST, revisa y guarda.

En views punto py, importa messages, redirect, y tu formulario. Y escribe la función contacto.

Primero pregunta: ¿el método es POST? Si es así, arma el formulario con lo que llegó: request punto POST.

Después llama a is_valid. El portero revisa todas las reglas.

Si todo está bien, guarda con formulario punto save. Deja un aviso con messages punto success. Y redirige a la misma página.

Si algo está mal, no guarda. Vuelve a mostrar el formulario con los errores, y con lo que la persona ya escribió.

¿Por qué redirigir? Porque si mostraras la página directamente, al recargar se enviaría otra vez. Con la redirección, recargar solo vuelve a mostrar.

En urls punto py, agrega la dirección: contacto, barra. Con el nombre contacto.


## Cuarto paso: la plantilla

Cuarto paso: la plantilla.

Crea contacto punto html, dentro de paginas, templates, paginas.

Es un formulario con method igual a post. Y justo debajo, una línea clave: percent csrf_token. Esa línea pone el token secreto. Sin ella, Django rechaza el envío.

Después, un for que recorre los tres campos. Para cada uno, la etiqueta, el cuadro, y sus errores.

Todo lo que muestran las llaves dobles, Django lo escapa solo. Si alguien escribe una etiqueta script, se ve como texto, y no se ejecuta.

En base punto html, agrega el enlace Contacto al menú. Y un bloque para los avisos, justo arriba del contenido: ahí saldrá el gracias.

Los estilos del formulario están en el documento de texto.

Corre manage punto py check. Dice: no issues.


## Quinto paso: probarlo

Quinto paso: probarlo en el navegador.

Enciende el servidor, y abre: barra contacto.

Aparece el formulario, con sus tres campos y el botón Enviar mensaje.

Prueba uno: pulsa Enviar con todo vacío. Cada campo dice: este campo es obligatorio.

Prueba dos y tres: escribe tu nombre, un correo mal escrito, y el mensaje Hola.

Aparecen dos errores. El correo dice que no es válido. Y el mensaje: escribe un mensaje un poco más largo.

Fíjate en dos cosas. Cada error aparece junto a su campo. Y el nombre que ya escribiste sigue ahí. Nadie quiere escribir todo de nuevo.

Prueba cuatro: corrige el correo, escribe un mensaje de verdad, y envía.

Vuelves a la página, con un aviso verde: gracias, recibimos tu mensaje.

Ahora recarga con F cinco. El aviso ya no sale, y el mensaje no se envía dos veces.


## Sexto paso: la seguridad

Sexto paso: comprobar la seguridad.

Las medidas de seguridad se comprueban, no se creen. Vamos a enviar el formulario como lo haría un programa malicioso: sin el token.

Con el servidor encendido, en otra terminal, escribe curl, con guion s, y una dirección. Con guion X POST, y unos datos.

Responde: cuatrocientos tres. Prohibido.

Django rechazó el envío, porque no traía el token secreto de tu formulario. Ese token es distinto para cada visitante.

Y si miras la base, sigue habiendo un solo mensaje: el del envío bueno.


## Séptimo paso: el panel

Séptimo paso: los mensajes en el panel.

Cada función nueva se registra en el panel. Así el dueño lee los mensajes sin tocar código.

En admin punto py, importa tu modelo nuevo, y escribe la clase MensajeContactoAdmin.

list_display define las columnas: nombre, correo, fecha y leído. list_filter agrega un filtro por leídos. Y search_fields, un buscador.

Y readonly_fields: esos campos se ven, pero no se pueden cambiar. Lo que escribió la persona no se toca. Solo se marca como leído.

Además, has_add_permission devuelve False: nadie escribe mensajes a mano.

Entra al panel. En Páginas del sitio, aparece Mensajes de contacto. Ahí está la lista, con su filtro y su buscador.

Abre uno. Solo puedes marcar la casilla Leído. Lo demás se ve, pero no se cambia.


## Octavo paso: las pruebas

Octavo paso: las pruebas.

Corre pytest. Treinta y cinco, en verde: nada se rompió.

Crea test contacto punto py, con trece pruebas nuevas.

Comprueban que la página carga con su formulario y su token. Que un mensaje válido se guarda, se agradece una sola vez, y redirige.

Que un correo mal escrito, un mensaje muy corto, los campos vacíos, y un nombre demasiado largo se rechazan, sin guardar nada. Y que el formulario conserva lo escrito.

Que sin el token, el envío se rechaza. Que el HTML que escribe la gente se muestra como texto, en el formulario y en el panel.

Y las del panel: la lista muestra los mensajes, se pueden marcar como leídos, y no se pueden añadir a mano.

Corre pytest otra vez: cuarenta y ocho, todas en verde. Y verificar punto sh: todo en orden.


## Noveno paso: guardar

Noveno paso: guardar.

Escribe git add, git commit, y la etiqueta video veinticinco.

Fíjate que se guardaron el formulario, la plantilla, la migración y las pruebas.


## Si algo sale mal

Si algo sale mal, hay cinco errores típicos.

Uno: CSRF verification failed. Falta el token en el formulario. Agrega percent csrf_token, debajo de la etiqueta form.

Dos: NoReverseMatch, contacto. Falta la dirección en urls punto py, o su nombre.

Tres: TemplateDoesNotExist. El archivo de la plantilla está en otra carpeta.

Cuatro: no existe la relación, paginas mensajecontacto. Falta correr migrate.

Y cinco: al recargar, el navegador pregunta si reenviar. Falta el redirect, después de guardar.

Si ninguno es el tuyo: copia el mensaje exacto, completo, y compártelo en los comentarios. Nunca pegues tu contraseña.


## Tu práctica

Tu práctica, en seis pasos.

Uno: crea el modelo, el formulario, la vista y la plantilla. Anota qué dice showmigrations antes y después.

Dos: haz las cuatro pruebas del navegador, y anota los mensajes de error.

Tres: recarga después de un envío correcto, y comprueba que no se envía dos veces.

Cuatro: con curl, comprueba que un envío sin token da cuatrocientos tres.

Cinco: mira tus mensajes en el panel, marca uno como leído, y corre verificar punto sh.

Y seis: pídele a Claude un campo opcional de teléfono, con su validación y sus pruebas, y que te muestre la salida. Revisa su cambio con git diff.


## Lo que aprendiste

Todo lo que llega de afuera se valida en el servidor.

Un ModelForm define las reglas una sola vez, y se arma desde el modelo.

El token CSRF evita envíos falsificados, y Django escapa el texto al mostrarlo.

Después de guardar, se redirige, para no duplicar el envío.

Y los mensajes quedan guardados, y el dueño los lee en el panel.


## El siguiente video

En el siguiente video: cuentas. Vas a dejar que las personas se registren, y entren a tu sitio.

Nos vemos en el video veintiséis.
