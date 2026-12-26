# Video 15: CLAUDE.md, la memoria del proyecto (para principiante absoluto): guion para leer


## Para quién es este video

Si cada vez que abres Claude tienes que explicarle todo otra vez, este video es para ti.

Hoy vas a escribir un archivo corto, que Claude lee solo, cada vez que empieza a trabajar en tu proyecto.

No hace falta saber programar. Es un archivo de texto, como una nota.

Y los comandos están en un archivo de texto, debajo del video.


## Qué vamos a ver

Imagina que hoy empieza un empleado nuevo en tu negocio. No sabe cómo te llamas, ni qué vendes, ni qué cosas no se tocan.

¿Qué haces? Le dejas una hoja de bienvenida sobre su escritorio.

Claude es ese empleado. Y cada vez que abres una sesión nueva, es su primer día.

Como viste en el video catorce, la sesión es la mesa de trabajo, y se vacía al empezar otra.

La hoja de bienvenida se llama claude, punto, m, d. La M y la D vienen de markdown, que es una forma sencilla de escribir texto.

Claude la lee solo, al empezar, antes de que escribas nada. Es el cuaderno que se queda guardado de un día a otro.

Hoy la escribes, compruebas que Claude la lee, dejas que Claude haga una por ti, y aprendes lo que no debe llevar.

Y una advertencia honesta: la hoja ayuda mucho, pero no es una orden que se cumpla siempre. Lo vas a ver con tus ojos.


## Lo que necesitas

Necesitas cuatro cosas.

Uno: Claude Code funcionando, como en el video cinco.

Dos: una carpeta para practicar. Una carpeta nueva y vacía sirve perfecto.

Tres: un editor para escribir texto. Sirve Visual Studio Code, como en el video cuatro.

Y cuatro: unos quince minutos.


## Primer paso: Claude sin la hoja

Primer paso: ver cómo se comporta Claude sin la hoja.

En la terminal, entra a tu carpeta vacía. Escribe: mkdir, un espacio, mi, guion, proyecto. Enter. Luego: cd, un espacio, mi, guion, proyecto. Enter.

Ahora escribe: claude, un espacio, dos guiones seguidos, permission, guion, mode, un espacio, manual.

Y pregúntale: ¿Cómo se llama este proyecto y qué base de datos usa? Responde en una línea.

Qué debes ver: Claude te dice que no puede saberlo, porque la carpeta está vacía.

Es lo correcto. No inventa. Solo que no tiene de dónde sacar la respuesta.

Sal de Claude con: barra, exit.


## Segundo paso: escribir tu primera hoja

Segundo paso: escribir la hoja.

Abre tu carpeta en Visual Studio Code. Crea un archivo nuevo, y ponle el nombre: claude, punto, m, d. Las letras de claude, en mayúsculas, y las de m d, en minúsculas.

Y escribe cinco líneas. Una: el título, un signo de numeral, y las palabras Mi proyecto.

Dos: qué es, una tienda de prueba para practicar.

Tres: el nombre, Cursosia Demo.

Cuatro: la base de datos, PostgreSQL.

Y cinco: una regla, responde siempre en español, y termina cada respuesta con la palabra Listo. Esa última la usamos para una prueba, en un momento.

Guarda con Control, y la letra S.

Qué debes ver: el archivo guardado dentro de tu carpeta. Puedes comprobarlo en la terminal con: ls. Y para leerlo, cat, un espacio, claude, punto, m, d.

Fíjate en lo corto que es. Eso es a propósito. Ahora lo vemos.


## Tercer paso: una sesión nueva

Tercer paso: abrir una sesión nueva.

Esto es importante: Claude lee la hoja solo al empezar. Si ya tenías una sesión abierta, sal con exit, y entra de nuevo.

Escribe otra vez: claude, permission, mode, manual. Y haz la misma pregunta: ¿Cómo se llama este proyecto y qué base de datos usa?

Qué debes ver: Claude responde: Cursosia Demo, y PostgreSQL. Y muchas veces te aclara que lo sacó del archivo claude punto m d.

Compara con el primer paso. Es la misma pregunta, en la misma carpeta, pero ahora sabe. Esa es toda la magia.


## Cuarto paso: que Claude escriba la hoja por ti

Cuarto paso: dejar que Claude escriba una por ti, con el comando barra, init. Init viene de initialization, que es iniciar.

Para probarlo, usa una carpeta que tenga algo de trabajo. Si no tienes una, en el archivo de comandos hay dos líneas que crean dos archivitos de Python de ejemplo.

Dentro de Claude, escribe: barra, init, y Enter.

Qué debes ver: Claude mira los archivos de la carpeta, y crea el claude punto m d. Con cómo se ejecutan las pruebas, y cómo está organizado el proyecto.

Dos cosas que debes saber. Una: si ya tienes un claude punto m d, init no lo pisa. Te sugiere mejoras, y tú decides.

Y dos: init escribe lo que ve. Revísalo siempre. Si algo no es cierto, o sobra, bórralo.


## Quinto paso: ver y abrir tus memorias

Quinto paso: el comando barra, memory.

Escríbelo dentro de Claude. Te muestra una lista de los archivos de memoria que Claude puede leer, y te deja abrir cualquiera, para editarlo.

Hay dos tipos. Uno es tu hoja de proyecto, la que escribes tú. El otro es un archivo personal tuyo, que vale para todos tus proyectos.

Y hay un tercer tipo, la memoria automática: notas que Claude guarda por su cuenta, cuando le dices que recuerde algo.

La diferencia: la hoja la escribes tú, y las notas las escribe Claude. Ambas se pueden revisar, y borrar.


## La trampa: no es una orden

Ahora la advertencia honesta.

En mi prueba, la última línea pedía: termina cada respuesta con la palabra Listo.

Le hice dos preguntas nuevas, en sesiones nuevas. Las dos veces, no la cumplió.

Claude lee la hoja, la tiene a la vista, pero la trata como información, no como una ley.

Por eso: escribe pocas reglas, claras y concretas. Mejor decir: ejecuta las pruebas antes de terminar, que decir: haz bien las cosas.

La documentación oficial recomienda menos de doscientas líneas. Y un truco muy bueno: en cada línea pregúntate, si la borro, ¿Claude se equivocaría? Si no, bórrala.

Y si algo debe cumplirse siempre, sin excepción, existe otra herramienta, que se llama hook. La veremos más adelante en el curso.


## Qué poner y qué no poner

Qué sí poner.

Uno: qué es el proyecto, en una frase. Dos: cómo se prepara y cómo se ejecuta. Tres: las reglas que no se negocian. Y cuatro: las decisiones que ya tomaste, para que no las discuta de nuevo.

Qué no poner.

Nunca, nunca, contraseñas, claves, ni el contenido del archivo punto env. Esta hoja se sube a Git, y la pueden ver otras personas, como viste en los videos siete y ocho.

Tampoco poner cosas que Claude puede ver solo, mirando el código. Ni instrucciones muy largas de un trabajo puntual.


## Un ejemplo real: la hoja de Cursosia

Mira la hoja del proyecto de este curso, la plataforma de cursos.

Dice: qué es: una plataforma de cursos en línea. El stack: Python, Django y PostgreSQL. Cómo se prepara el entorno. Y una sección de reglas: los secretos solo van en el archivo punto env; los textos para el público, en español de Latinoamérica; antes de dar algo por terminado, ejecutar las pruebas; y cada video deja un commit y una etiqueta.

Son menos de treinta líneas. Cada línea evita un error.

Y esta hoja ya está guardada en Git, con la etiqueta video guion quince. Porque es parte del proyecto.

Conforme avancemos, la iremos actualizando. Cuando exista el comando para ejecutar la plataforma, lo agregaremos aquí.


## Si algo sale mal

Si algo sale mal, respira.

Si Claude no sabe lo que escribiste en la hoja, casi siempre es una de tres cosas.

Una: el nombre. Debe ser claude, punto, m, d, con la C, L, A, U, D, E en mayúsculas. En Linux, las mayúsculas importan.

Dos: la carpeta. El archivo debe estar en la carpeta donde abriste Claude.

Y tres: la sesión. Si ya estaba abierta cuando creaste el archivo, sal y vuelve a entrar.

Si Claude no cumple una regla, haz la regla más corta y más concreta. O revisa que no haya otra que la contradiga.

Si algo no se arregla, copia el mensaje exacto y compártelo en los comentarios.


## Tu práctica

Resumen: claude punto m d es la hoja de bienvenida que Claude lee al empezar; la escribes corta y concreta, sin secretos; init te hace un borrador; y no es una orden obligatoria.

Tu práctica, paso uno: en una carpeta vacía, abre Claude y pregúntale cómo se llama el proyecto. Anota qué responde.

Paso dos: escribe tu claude punto m d, de cinco líneas.

Paso tres: sal, vuelve a entrar, y repite la pregunta. Anota qué cambió.

Paso cuatro: en una carpeta con algún archivo, prueba barra, init, y revisa lo que escribió.

Y paso cinco: lee tu hoja línea por línea, y borra la que no evitaría un error.

Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.

Recuerda: no hace falta que te salga a la primera. Repetir el ejercicio es parte de aprender.

En el siguiente video: el modo plan. Primero pensar, y después tocar.
