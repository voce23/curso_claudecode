# Video 16: Plan mode, primero pensar y después tocar (para principiante absoluto): guion para leer


## Para quién es este video

¿Te da miedo que Claude cambie tus archivos sin avisar? Este video es para ti.

Hoy aprendes a pedirle primero un plan. Claude lo escribe, tú lo lees, y no cambia nada hasta que digas que sí.

No hace falta saber programar. Vas a ver, con tus propios ojos, que los archivos no se tocan.

Y los comandos están en un archivo de texto, debajo del video.


## Qué vamos a ver

Imagina que quieres tumbar una pared de tu casa, y llega un albañil.

Antes de romper nada, te muestra el plano: qué pared va a tocar, cómo, y cuánto tarda. Tú lo miras, y dices: adelante, o espera, cambia esto.

Eso mismo hace el modo plan, que en inglés se llama plan mode.

En este modo, Claude solo lee y propone. Mira tus archivos, piensa, y escribe un plan paso a paso.

Pero no cambia nada. Todavía no. Primero lo apruebas tú.

Es como mirar el mapa antes de salir de viaje: primero pensar, y después tocar.

Hoy aprendes a entrar a este modo, a leer el plan, y a aprobarlo.


## Lo que necesitas

Necesitas cuatro cosas.

Uno: Claude Code funcionando, como en el video cinco.

Dos: una carpeta de práctica. En el archivo de comandos hay dos líneas que crean dos archivitos de ejemplo.

Tres: saber que hoy trabajamos en modo manual, el que usaste en los videos anteriores.

Y cuatro: unos diez minutos.


## Primer paso: preparar la carpeta

Primer paso: preparar la carpeta de práctica.

En la terminal, escribe: mkdir, un espacio, calculadora. Enter. Luego: cd, un espacio, calculadora. Enter.

Ahora crea los dos archivitos. Copia y pega las dos líneas que están en el archivo de comandos.

Uno es una calculadora de Python que solo sabe sumar. El otro es una prueba de la suma.

Qué debes ver: al escribir ls, aparecen dos archivos: calculadora punto py, y test, guion bajo, calculadora punto py.

Ahora abre Claude en modo manual: claude, un espacio, dos guiones seguidos, permission, guion, mode, un espacio, manual.

Si te pregunta si confías en la carpeta, lee el mensaje. Es tu carpeta, y la creaste tú, así que puedes elegir que sí.


## Segundo paso: entrar al modo plan

Segundo paso: entrar al modo plan.

Mira la parte de abajo de la pantalla. Debe decir: manual mode on, modo manual activado.

Ahora pulsa la tecla Shift, y sin soltarla, la tecla Tab. Es la tecla con dos flechas, arriba del bloqueo de mayúsculas.

Qué debes ver: la línea de abajo cambia a: accept edits on. Eso significa: aceptar ediciones. Este todavía no es el modo plan.

Cuidado: en este modo, Claude cambia tus archivos sin preguntarte cada vez. Hoy no lo queremos.

Pulsa Shift y Tab otra vez.

Qué debes ver: plan mode on. Ahí estás. Si pulsas una vez más, pasa a otro modo, el modo auto. Y si sigues, vuelve al manual.

Es un círculo: manual, aceptar ediciones, plan, auto, y otra vez manual.

También puedes entrar de otra forma: al abrir Claude, escribe dos guiones, permission, mode, plan.

Y dentro de Claude, existe el comando barra, plan, seguido de tu tarea.


## Tercer paso: pedir la tarea

Tercer paso: pedirle la tarea.

Con el modo plan activo, escribe: Agrega a la calculadora las funciones restar y multiplicar, con sus pruebas. Enter.

Qué debes ver: Claude empieza a leer tus archivos. Mira la calculadora, mira la prueba, y piensa.

Y después aparece el plan. En mi prueba decía: uno, en calculadora punto py, agregar restar y multiplicar. Dos, en el archivo de pruebas, agregar una prueba para cada una. Y tres, ejecutar las pruebas para comprobar.

Fíjate en lo importante: Claude todavía no escribió nada.

Yo lo comprobé. Antes de aprobar, comparé los archivos con el comando md5sum, que da una huella de cada archivo. Las huellas eran idénticas: no cambió ni una letra.


## Cuarto paso: leer el plan

Cuarto paso: leer el plan, con calma.

Un plan se lee con tres preguntas.

Una: ¿qué archivos va a tocar? Aquí, solo dos, los que esperabas.

Dos: ¿qué va a hacer en cada uno? Aquí, agregar funciones, no borrar nada.

Y tres: ¿cómo va a comprobar que funcionó? Aquí, con las pruebas.

Si algo te parece raro, o más grande de lo que pediste, este es el momento de parar. Todavía no pasó nada.

Si quieres cambiar algo, usa la tercera opción, que ahora vemos, y dile qué cambiar.


## Quinto paso: aprobar

Quinto paso: aprobar el plan.

Al terminar, Claude te pregunta: Would you like to proceed? Eso significa: ¿quieres continuar?

En mi prueba salieron tres opciones. La uno: Yes, and use auto mode. Sí, y sigue en modo auto, sin preguntarme.

La dos: Yes, manually approve edits. Sí, pero yo apruebo cada cambio.

Y la tres: Tell Claude what to change. Dile a Claude qué cambiar.

Mi consejo, si empiezas: elige la dos. Así ves cada cambio antes de que se escriba.

Las opciones pueden verse distintas en tu versión. Lee con calma.

También puedes pulsar Control y G para editar el plan tú mismo, en tu editor.

Qué debes ver, si eliges la dos: Claude te va mostrando cada cambio, y tú aceptas, uno por uno.

Para comprobar, escribe: cat, un espacio, calculadora punto py. Ahora hay tres funciones: sumar, restar, y multiplicar.


## Cuándo usarlo

Cuándo usar el modo plan.

Úsalo cuando no sabes qué va a tocar Claude. O cuando el cambio afecta a varios archivos. O cuando tocas algo delicado, como una base de datos.

Es mi consejo, no una regla oficial: si el cambio es de una línea, o es una pregunta, no hace falta.

Un buen hábito: si te preguntas, ¿qué va a tocar?, primero pide el plan.

En el proyecto de este curso, ya quedó escrito. En la hoja de Cursosia, el archivo claude punto m d, agregué esta regla: los cambios que toquen varios archivos, o la base de datos, primero en modo plan.

Está guardada en Git, con la etiqueta video guion dieciséis.


## Un cuidado importante

Ahora, un cuidado importante.

El modo plan no es una caja fuerte.

La documentación oficial dice que Claude bloquea sus herramientas para editar archivos hasta que apruebes. Pero un comando de terminal, que Claude ejecute mientras planea, podría cambiar archivos, según tu configuración.

Por eso: lee siempre lo que Claude te pide permiso para ejecutar, antes de aceptar.

En mi prueba, Claude quiso ejecutar las pruebas, y pidió permiso. Yo no lo di, y él lo avisó. Así debe ser.

El plan es una promesa que tú revisas, no una garantía.


## Si algo sale mal

Si algo sale mal, respira.

Si no ves plan mode on al pulsar Shift y Tab, quizá estás en otro modo, o tu versión es muy vieja. Pulsa varias veces hasta verlo.

Si entraste al plan por error, pulsa Shift y Tab otra vez, y sales. Pero ojo: si ya apareció el cuadro con las opciones, pulsa primero la tecla Escape, porque Shift y Tab ahí aprobaría el plan.

Si estás en Visual Studio Code, el modo se cambia con el indicador que está abajo de la caja de texto.

Si Claude cambió algo que no querías, no te preocupes. Más adelante, en el video veinticuatro, aprenderás a deshacer con Git.

Si algo no se arregla, copia el mensaje exacto y compártelo en los comentarios.


## Tu práctica

Resumen: el modo plan hace que Claude lea y proponga, sin tocar nada; con Shift y Tab entras; lees el plan; y lo apruebas, o lo cambias.

Tu práctica, paso uno: crea la carpeta calculadora, con sus dos archivos, y abre Claude en modo manual.

Paso dos: pulsa Shift y Tab dos veces, hasta ver plan mode on.

Paso tres: pídele agregar restar y multiplicar.

Paso cuatro: lee el plan con las tres preguntas, y no apruebes todavía. Comprueba que los archivos siguen igual.

Y paso cinco: aprueba con la opción dos, y mira el resultado con cat.

Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.

Recuerda: no hace falta que te salga a la primera. Repetir el ejercicio es parte de aprender.

En el siguiente video: el proyecto de este curso, una plataforma de cursos, con sus requisitos y su plan.
