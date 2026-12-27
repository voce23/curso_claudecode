# Video 26: Cuentas: registro e inicio de sesión (para principiante absoluto): guion para leer


## Para quién es este video

¿Quieres que creen su cuenta en tu sitio, con seguridad? Este video es para ti.

Hoy dejas que se registren, que entren y que salgan, con seguridad.

No hace falta saber programar. Copias los archivos, y yo te explico qué hace cada uno. Y están en un documento de texto, debajo del video.


## Qué vamos a ver

Hay dos preguntas distintas. ¿Quién eres? Eso es autenticación. Y, ¿qué puedes hacer? Eso es autorización. Hoy hacemos la primera.

Primera idea: la sesión es el ticket del guardarropa. Cuando entras, te dan un ticket con un número. Tu abrigo se queda en el guardarropa. Tú solo llevas el número.

Con las sesiones pasa igual. El servidor te da una cookie con un número al azar. Lo que se sabe de ti se queda en el servidor.

Segunda idea: la contraseña no se guarda. Se guarda su huella, que se llama hash. Una huella se calcula en un solo sentido: no se puede deshacer.

Y tercera: un buen acceso no le ayuda a un atacante. No dice si falló el usuario o la contraseña.


## Lo que necesitas

Necesitas cuatro cosas.

Uno: el proyecto del video veinticinco, con sus cuarenta y ocho pruebas en verde.

Dos: PostgreSQL encendido. Si tu computadora se reinició, puede estar apagado.

Tres: la terminal, dentro de la carpeta lms, con el entorno virtual activo.

Y cuatro: un navegador, y una hora.

Y tu trabajo ya guardado con commit: tu punto de guardado.


## Primer paso: el formulario de registro

Primer paso: el formulario de registro.

Tu proyecto ya tiene un usuario propio, desde el video dieciocho. Falta el formulario para crear cuentas.

Django trae uno: UserCreationForm. Ya sabe pedir la contraseña dos veces, y revisarla. Lo ampliamos con el correo.

Crea cuentas barra forms punto py. La clase se llama RegistroForm.

Agrega el campo del correo, obligatorio. Y en Meta, el modelo es tu Usuario, con los campos usuario y correo.

Luego, una regla propia: clean_email. Quita espacios, pasa el correo a minúsculas, y comprueba que no haya otra cuenta con ese correo.

Y sin importar las mayúsculas. Así, ANA arroba Example, y ana arroba example, cuentan como el mismo.

Las reglas de la contraseña no están aquí. Vienen de los ajustes, y las veremos en un momento.


## Segundo paso: las vistas

Segundo paso: las vistas.

En views punto py de cuentas, escribimos dos.

La primera, registro. Si la persona ya tiene sesión, la manda al inicio. Si llega un POST y el formulario es válido, guarda la cuenta.

Al guardar, la contraseña se cifra. Se guarda su hash, nunca tal cual.

Después llama a login. Eso inicia la sesión: guarda el número del usuario. Deja un aviso de bienvenida, y redirige.

La segunda, mi_cuenta. Lleva arriba una marca: login_required. Significa: esta página solo se ve con sesión.

Si alguien sin sesión intenta entrar, Django lo manda a la página de entrar, y recuerda a dónde iba.


## Tercer paso: las direcciones

Tercer paso: las direcciones y los ajustes.

Para entrar y salir no escribimos vistas. Django trae LoginView y LogoutView, ya probadas en miles de proyectos. No reinventes la seguridad: usa lo que ya viene hecho.

Crea cuentas barra urls punto py. Cuatro direcciones: registro, entrar, salir, y cuenta.

En config barra urls punto py, incluye las direcciones de cuentas, antes de las de paginas.

En settings punto py, tres ajustes nuevos. LOGIN_URL: a dónde mandar a quien intenta ver una página protegida. LOGIN_REDIRECT_URL: a dónde ir después de entrar. Y LOGOUT_REDIRECT_URL: a dónde ir después de salir.

La documentación oficial dice que LogoutView cierra la sesión con peticiones POST.


## Cuarto paso: las plantillas

Cuarto paso: las plantillas.

Crea la carpeta cuentas, templates, cuentas. Dos veces cuentas. Y dentro, tres archivos: registro, entrar, y mi cuenta.

Registro y entrar son formularios, como el de contacto. Con su token, y sus errores por campo. En el registro, además, se muestran las reglas de la contraseña, antes de que te equivoques.

En entrar hay un campo oculto: next. Recuerda a dónde ibas.

Ahora, el menú. En base punto html, cambia una cosa. Si hay sesión, muestra tu nombre y un botón Salir. Si no, muestra Entrar y Crear cuenta.

Fíjate en algo. Salir es un formulario con POST, no un enlace.

¿Por qué? Si fuera un enlace, cualquier página ajena podría cerrarte la sesión sin que lo sepas. Con POST y token, solo tu sitio puede hacerlo.

Corre check. Dice: no issues.


## Quinto paso: probarlo

Quinto paso: probarlo en el navegador.

Enciende el servidor. El menú dice: Entrar, y Crear cuenta.

Prueba uno: una contraseña débil. Escribe un usuario, un correo, y la contraseña uno dos tres cuatro cinco seis siete ocho.

Aparecen avisos claros: esta contraseña es demasiado común. Y: es completamente numérica. Nadie se crea una cuenta con una contraseña que un programa adivinaría enseguida.

Prueba dos: todo bien. Una contraseña larga y única.

Entras solo. El menú muestra tu nombre, y Salir. Y arriba: bienvenido, tu cuenta está lista.

Abre barra cuenta. Ahí están tu usuario y tu correo.

Prueba tres: pulsa Salir. El menú vuelve a Entrar y Crear cuenta.

Prueba cuatro: abre barra cuenta otra vez, sin sesión. Te manda a entrar, y fíjate en la dirección: signo de interrogación, next, igual, barra cuenta. Recuerda a dónde ibas.

Prueba cinco: una contraseña equivocada. El aviso dice: introduzca un usuario y una clave correctos. No dice cuál de los dos falló. Así no se le ayuda a un atacante.

Prueba seis: entra bien. Vas directo a cuenta, donde querías ir.


## Sexto paso: cómo se guarda la contraseña

Sexto paso: mira cómo se guarda tu contraseña.

Las medidas de seguridad se comprueban, no se creen. Vamos a mirar la base de datos.

Escribe python manage punto py dbshell. Y dentro, una consulta: select username, y los primeros treinta y seis caracteres de password, de la tabla de cuentas.

Aparece tu usuario. Y la contraseña empieza así: pbkdf2 guion sha256, signo de dólar, uno dos cero cero cero cero cero, y más.

Eso no es tu contraseña. Es su huella. Se lee en partes: el algoritmo, las vueltas, la sal y el hash.

Las vueltas son más de un millón: el cálculo es lento a propósito, para frenar a quien pruebe millones de contraseñas.

Y la sal es un valor al azar. Dos personas con la misma contraseña tienen huellas distintas.

Y una comprobación más: salir debe ser POST. Con curl, pide la dirección salir con GET. Responde cuatrocientos cinco: método no permitido. Un enlace cualquiera no puede cerrar tu sesión.

Y la cookie de la sesión se llama sessionid. En nuestras pruebas es un valor de treinta y dos caracteres al azar. Sale marcada HttpOnly: el JavaScript de la página no puede leerla.


## Séptimo paso: las pruebas

Séptimo paso: las pruebas.

Corre pytest. Cuarenta y ocho, en verde.

Crea test cuentas punto py, con dieciocho pruebas nuevas.

Comprueban que un registro válido crea la cuenta y entra solo. Que la contraseña se guarda cifrada: empieza con pbkdf2, y no es la clave escrita.

Que se rechazan las contraseñas distintas, las cortas, las comunes, las que son solo números, y las parecidas al usuario.

Que no se repite el usuario ni el correo, ni cambiando las mayúsculas.

Que el error al entrar es el mismo para un usuario que existe, y para uno que no.

Que next funciona, pero nunca manda a otro sitio: una dirección ajena termina en el inicio.

Que salir es POST, y que sin el token no se puede entrar.

Corre pytest otra vez: sesenta y seis, todas en verde. Y verificar punto sh: todo en orden.


## Octavo paso: guardar

Octavo paso: guardar.

Escribe git add, git commit, y la etiqueta video veintiséis.


## Lo que falta

Un aviso honesto. Este video no cubre todo.

No recupera contraseñas por correo: eso llega cuando el sitio mande correos. Tampoco bloquea a quien pruebe muchas contraseñas. Ni confirma el correo con un enlace.

Esas medidas vienen después, al preparar la publicación.


## Si algo sale mal

Si algo sale mal, hay cinco errores típicos.

Uno: NoReverseMatch, entrar. Falta incluir las direcciones de cuentas, en config barra urls punto py.

Dos: TemplateDoesNotExist. La carpeta de las plantillas está mal. Son dos veces cuentas.

Tres: cuatrocientos cinco al pulsar Salir. Salir es un enlace, y debe ser un formulario con POST.

Cuatro: CSRF verification failed. Falta el token.

Y cinco: después de entrar, aparece un cuatrocientos cuatro. Revisa LOGIN_REDIRECT_URL.

Si ninguno es el tuyo: copia el mensaje exacto, completo, y compártelo en los comentarios. Nunca pegues una contraseña.


## Tu práctica

Tu práctica, en seis pasos.

Uno: crea el formulario, las vistas, las direcciones y las plantillas.

Dos: haz las pruebas del navegador, y anota lo que dice cada una.

Tres: mira con dbshell cómo empieza la contraseña guardada.

Cuatro: con curl, comprueba que pedir salir con GET da cuatrocientos cinco.

Cinco: corre verificar punto sh, y anota cuántas pruebas pasan.

Y seis: pídele a Claude la página de cambiar contraseña, con sus pruebas, y que te muestre la salida. Revisa su cambio con git diff.


## Lo que aprendiste

Autenticación es saber quién eres. La sesión es un ticket: la cookie lleva un número, y lo demás se queda en el servidor.

La contraseña no se guarda: se guarda su huella.

Un buen acceso no revela qué falló, no manda a otros sitios, y cierra la sesión solo por POST.

Y usa lo que Django ya trae hecho.


## El siguiente video

En el siguiente video: cursos, módulos y lecciones. Vas a modelar lo más importante de tu plataforma.

Nos vemos en el video veintisiete.
