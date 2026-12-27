# Video 21: Verificar siempre: correr, probar y revisar lo que hizo Claude (para principiante absoluto): guion para leer


## Para quién es este video

¿Claude dice «listo», y no sabes si creerle? Este video es para ti.

Hoy aprendes una rutina corta para comprobar cualquier cambio que haga Claude.

No hace falta saber programar. Copias los archivos, y yo te explico qué hace cada uno.

Y los comandos y los archivos están en un documento de texto, debajo del video.


## Qué vamos a ver

Piensa en el mecánico que te devuelve el carro. Te dice: ya quedó. ¿Te vas sin mirar?

Una persona cuidadosa hace tres cosas. Enciende el motor, para ver si arranca. Da una vuelta de prueba. Y mira la hoja de lo que le cambiaron.

Con Claude es igual. Correr, probar, y revisar. Esas son las tres.

Y una cuarta: pedirle la evidencia. No un «listo», sino lo que de verdad pasó.

Claude es muy bueno, y casi siempre acierta. Pero cuando se equivoca, lo dice con la misma seguridad. Por eso verificamos siempre.

Hoy lo hacemos con un cambio real, en tu proyecto: una página de contacto.


## Lo que necesitas

Necesitas cuatro cosas.

Uno: el proyecto del video veinte, con sus catorce pruebas en verde.

Dos: PostgreSQL encendido. Si tu computadora se reinició, puede estar apagado.

Tres: Claude Code funcionando.

Y cuatro: unos treinta minutos.


## Por qué «listo» no alcanza

La documentación oficial de Claude Code lo explica así: Claude se detiene cuando el trabajo parece terminado.

Y si no tiene nada que ejecutar para comprobarlo, parece terminado es todo lo que tiene.

Por eso hacemos dos cosas. Le damos algo que correr, que responda sí o no. Y además lo corremos nosotros.

Lo más sencillo que responde sí o no es una prueba automática. Ya las conoces, del video dieciocho.


## Primer paso: la rutina de cuatro revisiones

Primer paso: una rutina de cuatro revisiones, en un solo archivo.

En la carpeta lms, crea el archivo verificar punto sh.

Es un archivo de comandos. Los ejecuta uno tras otro, y se detiene en el primero que falle.

La primera revisión es git status. Te muestra qué archivos cambiaron.

La segunda es manage punto py check. Django revisa que el proyecto esté bien armado.

La tercera es makemigrations, con guion guion check. Pregunta: ¿cambiaste un modelo y olvidaste su migración? Si es así, falla. En el siguiente video lo vemos con calma.

Y la cuarta es pytest: todas las pruebas.

Al final, el archivo te recuerda lo que no puede hacer por ti: abrir el sitio y mirarlo con tus ojos.

Ahora dale permiso de ejecución: chmod, un espacio, más x, un espacio, verificar punto sh.

Si te olvidas, sale: Permiso denegado. Es el error número uno de este paso.

Escribe: punto, barra, verificar punto sh.

Qué debes ver: los cuatro pasos, uno debajo del otro. Y al final: TODO EN ORDEN. Con quince pruebas pasando.

Si sale «no encuentro python», o «Django no está instalado», falta activar el entorno. Source, punto venv, barra bin, barra activate.


## Segundo paso: una prueba nueva

Segundo paso: una prueba nueva.

Crea el archivo tests, barra, test_migraciones punto py.

Hace lo mismo que la tercera revisión, pero adentro de pytest. Así, aunque nadie corra el script, las pruebas avisan si falta una migración.

Escribe: python, guion m, pytest.

Qué debes ver: quince passed. Las catorce de antes, y la nueva.


## Tercer paso: guardar, y escribir la regla

Tercer paso: guardar, y escribir la regla.

Abre CLAUDE punto md, el archivo del video quince. Cambia la regla que dice: antes de dar algo por terminado.

La nueva dice: ejecutar verificar punto sh, revisar git status y git diff, y mostrar la evidencia: el comando y su salida, no solo «listo».

Recuerda: CLAUDE punto md es contexto, no una orden. Ayuda, pero no lo garantiza. Por eso igual verificas tú.

Después guarda: git add, un espacio, punto. Git commit, con un mensaje. Y git tag video guion veintiuno.


## Cuarto paso: un cambio de Claude, en una rama de prueba

Cuarto paso: un cambio de Claude, en una rama de prueba.

Una rama es un camino paralelo de tu proyecto. Lo que pasa ahí no toca tu camino principal, que se llama main, hasta que tú lo decidas.

Escribe: git switch, un espacio, guion c, un espacio, prueba guion contacto.

Con git branch ves tus ramas. La que tiene la estrella es donde estás.

Ahora abre Claude, en modo manual, y pídele: agrega una página de contacto, en la dirección barra contacto barra, con su enlace en el menú de arriba y una prueba. Y cuando termines, dime qué archivos cambiaste y qué comprobaste.

Claude te pedirá permisos. Lee el camino y el verbo, como en el video siete.

Qué debes ver: Claude cuenta qué hizo. En mi prueba, cambió cuatro archivos y creó uno nuevo.

Lo probé dos veces. La primera, Claude corrió verificar punto sh, y me trajo el resultado.

La segunda, no pudo ejecutar Python, porque pedía aprobación. Y lo dijo: por eso todavía no la doy por terminada.

Dos respuestas distintas, las dos honestas. Pero fíjate: en ninguna de las dos tuve que creerle. Voy a comprobarlo yo.


## Quinto paso: revisar lo que cambió

Quinto paso: revisar lo que cambió.

Sal de Claude con barra exit, y escribe: git status.

Qué debes ver: cuatro archivos con una M, que significa modificado. Y uno con dos signos de interrogación: es nuevo, y Git todavía no lo sigue.

Ahora escribe: git diff. Es la lista de cambios, línea por línea. Las que empiezan con un más, son agregadas. Las que empiezan con un menos, son quitadas.

Léelo todo. Son menos de quince líneas. Una ruta nueva, una vista, un enlace en el menú, y una prueba.

Dentro de Claude también hay dos ayudas. Barra diff muestra los cambios. Y barra code guion review pide una revisión con ojos nuevos: un revisor que no vio tu conversación.

En mi prueba salió en inglés, y encontró dos detalles.

Uno: el archivo nuevo, contacto punto html, todavía no estaba en Git. Si guardas con git commit guion a, se queda fuera. Y en otra computadora, la página daría error.

Dos: el texto de contacto está fijo en la plantilla. Tu regla pide que todo se administre desde el panel del dueño. Eso queda para más adelante.

Son avisos pequeños. Pero un «listo» no te los habría dicho.

Y es una ayuda, no un reemplazo. Leer el cambio sigue siendo tu trabajo.


## Sexto paso: correr, y mirar con tus ojos

Sexto paso: correr, y mirar con tus ojos.

Escribe otra vez punto, barra, verificar punto sh.

Qué debes ver: TODO EN ORDEN, y dieciséis pruebas: las quince de antes, y la nueva de Claude.

Ahora enciende el servidor: python manage punto py runserver. Y abre 127 punto 0 punto 0 punto 1, dos puntos, 8000, barra, contacto.

Qué debes ver: la página de contacto, con el mismo diseño. Y el menú de arriba trae un enlace nuevo: Contacto. Prueba también inicio y acerca.

Ninguna prueba reemplaza tus ojos. Y tus ojos no reemplazan las pruebas. Se necesitan los dos.


## Séptimo paso: pedir la evidencia

Séptimo paso: pedir la evidencia.

«Pasaron las pruebas», a secas, dice muy poco. La documentación oficial recomienda pedir la evidencia: el comando que corrió, y su salida.

Abre Claude otra vez y escribe: dime las pruebas con evidencia. Vuelve a correr verificar punto sh, y pégame la salida tal cual, sin resumirla. No cambies ningún archivo.

Qué debes ver: la salida completa, igual a la que viste tú. Si fuera distinta, ahí está tu primera pista.


## Octavo paso: cuando algo falla

Octavo paso: cuando algo falla.

Hasta ahora todo salió bien. Para ver cómo se ven los fallos, vamos a provocar dos nosotros. No son errores de Claude: los hago yo, a propósito.

Primero, guarda lo bueno: git add, git commit.

Ejemplo uno. En paginas, barra, urls punto py, cambia el apodo acerca por about, solo ahí.

Escribe manage punto py check. Sale: no encontró problemas. Enciende el servidor: arranca sin quejarse.

Pero abre la página de inicio, y sale error quinientos: NoReverseMatch. Los enlaces buscan un apodo que ya no existe.

Escribe pytest. Fallan nueve pruebas. Las pruebas sí lo detectaron.

La lección: que arranque no es que funcione. Por eso hacen falta las pruebas, y no solo encender el servidor.

Deshaz el cambio con: git restore, paginas, barra, urls punto py.

Ejemplo dos. En cuentas, barra, models punto py, agrega un campo nuevo a Usuario: telefono. Y no escribas su migración.

Ahora escribe punto, barra, verificar punto sh. El paso dos pasa. Pero el paso tres se detiene: dice que falta una migración, y cuál sería.

Y pytest también falla: la tabla de la base de datos todavía no tiene esa columna.

Deshaz con: git restore, cuentas, barra, models punto py.


## Noveno paso: quedarte con el cambio o descartarlo

Noveno paso: quedarte con el cambio, o descartarlo.

Escribe git status. Debe decir que no hay nada por guardar.

Si te gustó la página de contacto, llévala a main: git switch main, y después git merge prueba guion contacto.

Si no te gustó, descártala: git switch main, y git branch guion D prueba guion contacto. La rama se borra y main queda intacta.

Por eso trabajamos en una rama de prueba: equivocarse sale gratis.


## Deshacer dentro de Claude

Una cosa más: deshacer dentro de Claude.

Barra rewind, o pulsar Esc dos veces con la caja vacía, abre un menú para volver atrás. Barra undo es lo mismo.

Según la documentación oficial, deshace las ediciones de archivos que hizo Claude con sus herramientas. Pero no lo que hagan comandos de la terminal, ni lo que cambies tú.

Para eso está Git. Es la red de seguridad. Esta parte no la probé de forma interactiva: te cuento lo que dice la documentación.


## Si algo sale mal

Si algo sale mal, respira. Estos son los errores de verdad que encontré.

Uno: Permiso denegado, al ejecutar verificar punto sh. Falta chmod más x.

Dos: FALLO, no encuentro python, o Django no está instalado. Falta activar el entorno.

Tres: connection refused. PostgreSQL está apagado: sudo systemctl start postgresql.

Cuatro: FALLO, hay cambios en los modelos sin migración. Ejecuta makemigrations, y revisa el archivo nuevo.

Cinco: Claude dice «listo», pero la página no carga. Corre verificar punto sh, abre el sitio, y lee git diff. No te quedes con el «listo».

Y seis: git switch dice que la rama ya existe. Usa otro nombre.

Si algo no se arregla, copia el mensaje exacto y compártelo en los comentarios.


## Tu práctica

Resumen: correr, probar, revisar, y pedir la evidencia. Una rutina de cuatro revisiones, y tus ojos.

Tu práctica, paso uno: crea verificar punto sh y la prueba de migraciones, y ejecuta la rutina hasta ver TODO EN ORDEN.

Paso dos: guarda con Git, y escribe la regla nueva en CLAUDE punto md.

Paso tres: en una rama de prueba, pídele a Claude la página de contacto.

Paso cuatro: revisa con git status y git diff, y lee todo lo que cambió.

Paso cinco: corre la rutina, abre la página, y pide la evidencia.

Paso seis: provoca el apodo roto, y mira cuál revisión lo detecta.

Y paso siete: decide si llevas el cambio a main, o lo descartas.

Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.

Recuerda: no hace falta que te salga a la primera. Repetir el ejercicio es parte de aprender.

En el siguiente video: modelos y migraciones. Vas a crear tu primera tabla en la base de datos de PostgreSQL.
