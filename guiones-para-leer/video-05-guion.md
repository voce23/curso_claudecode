# Video 5: Tu primera sesión con Claude Code (para principiante absoluto): guion para leer


## Para quién es este video

Si nunca le hablaste a Claude Code, este video es para ti.

Hoy abres tu primera sesión: una conversación de verdad, en una carpeta de verdad.

Le vas a preguntar qué hay en tu carpeta. Le vas a pedir que cree un archivo. Y vas a ver cómo te pide permiso antes de tocar nada.

No necesitas saber programar. Solo necesitas escribir en español, como si le hablaras a una persona.

Si viste los videos tres y cuatro, ya tienes todo listo. Los comandos están en un archivo de texto, debajo del video.


## Qué vamos a hacer

Primero, una idea sencilla. Imagina que contratas a un ayudante nuevo, y lo sientas en una oficina.

Esa oficina es una carpeta de tu computadora. Tu ayudante ve lo que hay dentro, y te entiende en español.

Pero es un ayudante prudente: antes de crear o cambiar algo, te pide permiso.

A esa conversación se le llama sesión. Cada sesión queda ligada a la carpeta donde la abres.

Lo que tú le escribes es una petición. En inglés se le llama prompt, y lo vas a ver mucho en internet.

Eso es todo. Una carpeta, un ayudante, tus peticiones, y tu permiso.


## Lo que necesitas

Necesitas cuatro cosas.

Uno: Claude Code instalado, como en el video tres. Compruébalo con claude, un espacio, dos guiones seguidos, y la palabra version.

Dos: una cuenta de pago de Claude, con la sesión iniciada. Si todavía no la tienes, puedes mirar este video y pagar después.

Tres: la terminal lista, como en el video cuatro.

Y cuatro: la carpeta proyecto, que creamos en ese video. Si no la tienes, créala con mkdir, y escribe su nombre.

En Mac y en Windows, los comandos de hoy son iguales. Si hay diferencias, están en el archivo de texto.


## Primer paso: abrir la sesión

Primer paso: abrir la sesión en la carpeta correcta.

Abre la terminal. Entra en la carpeta con cd, un espacio, y la palabra proyecto.

Mira el prompt de la terminal: ahora termina con la palabra proyecto. Ya estás dentro de la oficina.

Ahora escribe claude, un espacio, dos guiones seguidos, la palabra permission, un guion, la palabra mode, un espacio, y la palabra manual. Pulsa Enter.

¿Qué es eso del modo manual? Es una forma de trabajo en la que Claude te pregunta antes de crear o cambiar archivos.

En versiones nuevas, Claude puede arrancar en modo automático: ahí un revisor automático vigila cada acción, en vez de preguntarte a ti.

Para aprender, es mejor ver cada permiso. Por eso hoy lo abrimos en modo manual.

Qué debes ver: la versión, el modelo y la carpeta donde estás, y debajo, una caja de texto donde escribes.

La primera vez en una carpeta, Claude pregunta si confías en ella. Para tus propias carpetas, elige que sí, con las flechas y Enter.

Y si te pide iniciar sesión, se abre el navegador, como en el video tres. Tu contraseña se escribe solo ahí, nunca en la terminal.

En esta pantalla no se hace clic. Escribes, y pulsas Enter para enviar.


## Segundo paso: tu primera pregunta

Segundo paso: tu primera pregunta.

Escribe, en español: ¿Qué hay en esta carpeta? Explícamelo con palabras sencillas. Y pulsa Enter.

Mira cómo trabaja. Claude lee los archivos de la carpeta, y luego te responde.

Fíjate: leer no necesita permiso. Mirar dentro de la carpeta donde estás no cambia nada, así que Claude no te pregunta.

Qué debes ver: una respuesta en español que nombra tus archivos, por ejemplo notas punto txt y saludo punto txt.

Si la carpeta está vacía, te lo dirá. No es un error.

Ojo: Claude responde distinto cada vez, como una persona. Tu respuesta no tiene que ser igual a la del video.

Un consejo para pedir bien: sé concreto. Pedir ayúdame es muy vago. Pedir explícame esta carpeta en tres frases, es claro.


## Tercer paso: pídele que cree un archivo

Tercer paso: pídele que haga algo.

Escribe: Crea un archivo llamado bienvenida punto txt, con una frase corta de bienvenida. Y pulsa Enter.

Aquí aparece lo importante: Claude se detiene y te pide permiso. No lo hará hasta que tú digas que sí.

Lee con calma lo que propone. Fíjate en dos cosas: qué archivo va a crear, y en qué carpeta.

Las palabras cambian un poco según tu versión. Pero siempre hay una opción para el sí, y otra para el no.

Una opción dice algo así como: sí, y permitir las ediciones de esta sesión. Por ahora no la elijas.

Queremos que te siga preguntando.

Elige la opción que dice sí, con las flechas, y pulsa Enter.

Qué debes ver: Claude te cuenta que creó bienvenida punto txt, y qué frase escribió dentro.

Compruébalo con Claude. Escribe: lee bienvenida punto txt y dime qué dice.

Eso fue una sesión completa: preguntaste, pediste algo, aprobaste, y comprobaste.


## Cuarto paso: practica decir que no

Cuarto paso: practica decir que no.

Mucha gente cree que tiene que aprobar todo. No es así. Tú mandas.

Escribe: Crea otro archivo llamado despedida punto txt. Cuando te pida permiso, elige la opción que dice que no.

Qué debes ver: Claude no crea el archivo, y te lo dice con claridad.

Así de simple es tener el control: en modo manual, nada cambia en tu computadora sin que tú lo apruebes.


## Cuatro cosas que te salvan

Ahora, cuatro cosas que te van a salvar en tu primera sesión.

Uno: la tecla Escape. Si Claude está trabajando y quieres que pare, pulsa Escape. Se detiene, y conserva lo que ya hizo.

Dos: barra, help. Escribe barra help, y te muestra los comandos que puedes usar. Todos los comandos de Claude empiezan con una barra.

Tres: barra, clear. Empieza una conversación nueva, vacía. Úsalo cuando cambies de tema, para que Claude no mezcle cosas.

Y cuatro: la arroba. Escribe una arroba y el nombre de un archivo, y Claude lo lee. Por ejemplo: arroba saludo punto txt.


## Quinto paso: salir y comprobar

Quinto paso: salir, y comprobar con tus propios ojos.

Para salir, escribe barra, exit, y pulsa Enter. Vuelves a tu terminal.

También sirve pulsar Control y D dos veces seguidas, con la caja vacía.

Ahora comprueba, ya sin Claude, con lo que aprendiste en el video cuatro. Escribe ls, y pulsa Enter.

Aparece bienvenida punto txt, junto a los demás archivos. Y no aparece despedida punto txt, porque dijiste que no.

Para ver su contenido, escribe cat, un espacio, y bienvenida punto txt.

Claude trabajó dentro de tu computadora, y tú lo comprobaste con tus propios ojos. Eso es confiar, verificando.


## Si algo sale mal

Si algo sale mal, respira. Casi siempre tiene un arreglo sencillo.

Si la terminal dice que no encuentra claude, vuelve al video tres: la computadora no sabe dónde buscarlo, y ahí está el arreglo.

Si Claude no te pidió permiso para crear el archivo, no te asustes: puede que tu sesión esté en modo automático.

Debajo de la caja de texto aparece el modo en el que estás.

Para cambiar de modo, pulsa Shift y Tab. Cada vez que las pulsas, pasa al siguiente modo. Repítelo hasta que diga Manual.

Si Claude entendió otra cosa, no pasa nada. Escríbele: no, quería otra cosa, y dile cómo. Es una conversación.

Si tarda mucho o va por mal camino, pulsa Escape, y dile qué necesitas.

Si algo de tu cuenta falla, escribe barra, status: te muestra tu versión, tu cuenta, y si hay conexión.

Una regla que no cambia: nunca le escribas a Claude tus contraseñas ni tus claves. No las necesita.

Y recuerda: Claude también puede equivocarse. Por eso lees antes de aprobar.

Si algo no se arregla, copia el mensaje exacto del error y compártelo en los comentarios.


## Tu práctica

Resumen: hoy abriste tu primera sesión con Claude Code, preguntaste, pediste un archivo, y dijiste que no.

Los comandos de hoy: claude, barra help, barra clear, barra status y barra exit.

Tu práctica, paso uno: entra en la carpeta proyecto, y abre Claude en modo manual.

Paso dos: pregúntale qué hay en la carpeta.

Paso tres: pídele que cree un archivo, y apruébalo.

Paso cuatro: pídele otro archivo, y di que no.

Paso cinco: sal con barra exit, y comprueba con ls y con cat.

Anota qué respondió cada paso. Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.

En el siguiente video: Claude Code dentro de VS Code, con su extensión.

