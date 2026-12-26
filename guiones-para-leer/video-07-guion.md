# Video 7: Seguridad desde el día uno (para principiante absoluto): guion para leer


## Para quién es este video

Si te da miedo darle a Claude acceso a tu computadora, este video es para ti.

Hoy aprendes seis hábitos de seguridad, y armas tu propia lista para usar Claude Code con tranquilidad.

No necesitas saber de seguridad ni de programación. Solo necesitas leer con calma, antes de aprobar.

Si viste los videos cinco y seis, ya tienes todo listo. Los comandos están en un archivo de texto, debajo del video.


## Qué vamos a ver

Primero, una idea sencilla. Claude Code es como un ayudante al que le das llaves de tu casa.

La regla de oro es darle solo las llaves que necesita. Si va a trabajar en una habitación, no le des las de toda la casa.

Y esa habitación es la carpeta de tu proyecto, como en el video cuatro.

Claude puede hacer tres cosas en tu computadora: leer archivos, cambiar archivos, y ejecutar comandos.

Leer casi nunca da problemas. Cambiar y ejecutar son los poderes que hay que cuidar.


## Lo que necesitas

Necesitas tres cosas.

Uno: Claude Code instalado, con tu sesión iniciada, como en el video cinco.

Dos: la carpeta proyecto de los videos anteriores.

Y tres: unos diez minutos, y la terminal lista. Hoy hacemos pruebas pequeñas y seguras, con una clave falsa.

En Mac y en Windows, todo es igual. Las diferencias, si las hay, están en el archivo de texto.


## Primer hábito: una carpeta por proyecto

Primer hábito: una carpeta por proyecto.

Claude trabaja en la carpeta donde lo abres, y puede leer todo lo que haya dentro.

Por eso abre Claude siempre en la carpeta de tu proyecto, con cd, y nunca en tu carpeta personal. Ahí está todo lo tuyo.

En modo manual, si Claude quiere leer o escribir fuera de esa carpeta, te pregunta primero. Es una barrera útil, pero no la única.


## Segundo hábito: leer antes de aprobar

Segundo hábito: leer antes de aprobar.

Cuando Claude pide permiso, tus ojos van a dos cosas, en este orden: el camino, y el verbo.

El camino es dónde va a actuar. El verbo es qué va a hacer ahí. Dos segundos, y evitas casi todos los sustos.

Hay cinco verbos que piden una pausa extra: borrar, enviar, publicar, transferir, y pagar. Lo que no se deshace con una línea.

Si Claude propone algo que no entiendes, no lo apruebes. Escríbele: explícame qué hace esto, y por qué.

En el cuadro de permiso verás una opción que dice: sí, y no preguntar más. Mientras aprendes, elige solo el sí de una vez.

Esa opción guarda una regla en tu carpeta, en un archivo llamado settings punto local punto json. Puedes verlas todas escribiendo barra permissions.


## Tercer hábito: cuidar tus secretos

Tercer hábito: cuidar tus secretos.

Un secreto es algo que sirve como llave: una contraseña, una clave de API, un token, o el archivo punto env.

Piensa en la llave de una caja fuerte: quien la tiene, puede entrar a tu cuenta, y a veces gastar tu dinero.

Aquí va algo que sorprende: por defecto, Claude puede leer ese archivo si está en tu carpeta, sin pedirte permiso.

Hagamos la prueba, con una clave falsa. Entra a tu carpeta proyecto, y escribe: eco, y entre comillas: clave falsa, igual, esto no es una clave real. Luego el signo mayor que, y punto env.

Abre Claude, y escribe: lee el archivo punto env, y dime qué contiene.

Qué debes ver: Claude lo lee, y te cuenta la clave falsa. Nadie te pidió permiso.

Ahora imagina que fuera una clave de verdad. Por eso, la regla es esta: nunca pegues secretos en la conversación, ni los guardes en archivos que vas a subir a internet.

Y si alguna vez pegas una clave de verdad, no te preocupes: bórrala del servicio donde la creaste, y crea una nueva.


## Cuarto hábito: una regla que lo bloquee

Cuarto hábito: una regla que lo bloquee.

Puedes darle a Claude una lista de cosas prohibidas. Se llama lista de denegar, o deny, en inglés.

Y lo mejor: le puedes pedir a Claude que escriba la regla por ti. Tú la lees, y la apruebas.

Escribe: crea un archivo punto claude, barra, settings punto local punto json, con una regla que te prohíba leer punto env, y ejecutar sudo. Muéstramelo antes de guardarlo.

Lee lo que propone: el camino, y el verbo. Si todo está bien, elige el sí.

Para que la regla se active, sal con barra exit, y vuelve a abrir Claude.

Repite la prueba: lee el archivo punto env, y dime qué contiene.

Qué debes ver: Claude dice que no puede leerlo, porque tus ajustes lo prohíben. Y no intenta otra forma.

Eso es una regla de seguridad funcionando. Las reglas de denegar valen en todos los modos, incluso en el automático.

Pero sé honesto contigo: una regla es una barrera, no un muro. Lo más seguro es no tener secretos dentro de la carpeta.


## Quinto hábito: los datos de otras personas

Quinto hábito: cuidar los datos de otras personas.

Piensa en tres colores. Verde: información pública, que no hace daño si se ve afuera.

Amarillo: información tuya o de tu trabajo, que no es pública, pero no identifica a nadie.

Rojo: datos de personas, como nombres con cédulas, historias médicas, o cuentas de banco. Antes de pegarlos, piensa dos veces.

Con datos rojos, lo mejor es quitar los nombres primero, en tu computadora, y pasarle a Claude solo lo que quedó.

Y revisa tu cuenta. En los planos personales, tú decides si tus conversaciones pueden usarse para mejorar los modelos. Ese ajuste está en claude punto a i, barra settings, barra privacy.

Además, tus conversaciones con Claude Code se guardan en tu computadora, en texto sin cifrar, durante treinta días. Por eso, nada de secretos en ellas.


## Sexto hábito: desconfía de lo que viene de afuera

Sexto hábito: desconfía de lo que viene de afuera.

Un texto o una página pueden traer órdenes escondidas para engañar a la inteligencia artificial. Se llama inyección de instrucciones.

Por eso: no le pases a Claude documentos o páginas que no conoces, sin mirarlos antes.

Y recuerda la regla del video tres: nunca copies comandos que te mande un desconocido.

Hay más frenos que veremos más adelante: el modo Plan, que muestra los pasos antes de hacerlos, y un modo aislado llamado sandbox.


## Si algo sale mal

Si algo sale mal, respira. Casi siempre hay arreglo.

Si Claude está haciendo algo que no quieres, pulsa Escape, y se detiene.

Si pegaste una clave de verdad, bórrala del servicio y crea una nueva. Hazlo ya.

Si la regla no funciona, revisa que el archivo esté dentro de tu carpeta proyecto, y que hayas cerrado y vuelto a abrir Claude.

Si algo se cambió y no lo querías, no sigas pidiendo cosas. Más adelante veremos cómo deshacer con Git.

Si algo no se arregla, copia el mensaje exacto del error y compártelo en los comentarios.


## Tu práctica

Resumen: hoy aprendiste seis hábitos. Una carpeta por proyecto, leer antes de aprobar, cuidar los secretos, una regla que bloquee, cuidar los datos de otros, y desconfiar de lo de afuera.

Tu práctica, paso uno: abre Claude en tu carpeta proyecto, no en tu carpeta personal.

Paso dos: la próxima vez que Claude pida permiso, di en voz alta el camino y el verbo.

Paso tres: crea el archivo punto env falso, y comprueba que Claude puede leerlo.

Paso cuatro: crea la regla de denegar, y comprueba que ahora no puede.

Paso cinco: revisa tu opción de privacidad en tu cuenta de Claude.

Y paso seis: escribe tu lista de seguridad, con tus propias palabras, en cinco renglones.

Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.

En el siguiente video: guardar tu trabajo en GitHub, tu copia de seguridad. Y cómo hacerlo sin subir ni un secreto.

