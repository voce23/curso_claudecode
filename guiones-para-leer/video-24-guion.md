# Video 24: Deshacer: Git como red de seguridad (para principiante absoluto): guion para leer


## Para quién es este video

¿Te da miedo romper algo y no poder volver atrás? Este video es para ti.

Hoy te equivocas a propósito, de cuatro maneras, y vuelves atrás con Git.

No hace falta saber Git. Y los comandos están en un documento de texto, debajo del video.


## Qué vamos a ver

Piensa en un videojuego con partidas guardadas. Si te equivocas, cargas la última partida y sigues.

Git hace lo mismo con tu proyecto. Cada commit es un punto de guardado.

Y hay tres lugares. La mesa de trabajo: lo que estás editando. La bandeja: lo que preparas para guardar. Y el archivo: los puntos de guardado, que ya no cambian.

Hoy practicamos cuatro errores. Un cambio que no guardaste. Un archivo borrado. Un commit malo. Y un commit que parece perdido.

Y también cómo encaja Claude Code, con su propio botón de deshacer, y por qué Git sigue siendo la red de seguridad.


## Lo que necesitas

Necesitas cuatro cosas.

Uno: el proyecto del video veintitrés, con sus treinta y cinco pruebas en verde.

Dos: PostgreSQL encendido. Si tu computadora se reinició, puede estar apagado.

Tres: la terminal, dentro de la carpeta lms, con el entorno virtual activo.

Y cuatro: unos cuarenta minutos.

Y una regla para hoy: todo se hace en una rama de prueba, nunca en main.


## Primero: una rama de prueba

Una rama de prueba es un camino paralelo de tu proyecto.

Escribe: git switch, guion c, prueba guion deshacer.

Dice: Cambiado a nueva rama.

Si algo sale mal, tiras el camino y main queda intacto. Equivocarse sale gratis.


## Error uno: un cambio sin guardar

Error uno: cambiaste algo y no lo guardaste.

Vamos a romper la plantilla base. Con un comando quitamos una línea de base punto html: la que pone el contenido de cada página.

Corre verificar punto sh. Se detiene en las pruebas: dos fallan.

Mira qué cambió con git status. Dice: M, de modificado.

Y con git diff ves la línea exacta. Lo quitado sale con un signo menos.

Para volver atrás, escribe git restore, y el nombre del archivo.

No dice nada, y el archivo vuelve a como estaba en tu último punto de guardado.

Corre verificar de nuevo: todo en orden.

Pero ojo. Git restore descarta lo que no guardaste, y eso no se puede deshacer. Por eso miras primero con git diff.


## Error dos: un archivo borrado

Error dos: borraste un archivo.

Escribe: rm paginas barra views punto py. Borramos el archivo de las vistas.

Git status dice: D, de borrado.

Corre verificar. Ahora se detiene en el paso dos, la revisión de Django, con un error: no se puede importar views.

Y se arregla igual: git restore, paginas barra views punto py. El archivo vuelve, y todo en orden.


## Error tres: un commit malo

Error tres: guardaste un error con commit.

Cambiamos la dirección de la página Acerca, de acerca a about, y esta vez sí guardamos.

Verificar: fallan ocho pruebas. Una dice: se esperaba doscientos, y salió cuatrocientos cuatro. La página ya no existe.

Con git log, de punto de guardado en punto de guardado, ves el commit malo arriba.

Ahora, git revert, guion guion no edit, y HEAD. HEAD es el último punto de guardado.

Git crea un commit nuevo que deshace el anterior. Lo llama: Revert.

Mira el log otra vez. Hay dos commits: el malo, y el que lo corrige.

El historial no se borró. Queda anotado el error, y también su arreglo. Por eso revert es lo más seguro. No reescribe la historia, y sirve aunque ya hayas compartido el commit.

Verificar: todo en orden.


## Error cuatro: un commit que parece perdido

Error cuatro: un commit que parece perdido.

Hacemos otro cambio malo, y lo guardamos con commit.

Ahora escribe: git reset, guion guion hard, HEAD tilde uno. Tilde uno quiere decir: uno antes.

Esto sí borra el commit. Desaparece del log, y los cambios con él.

¿Se perdió para siempre? No. Git anota todos tus movimientos en el reflog. Escribe: git reflog.

Ahí está, en la segunda línea: Otro cambio malo, con su letra de identificación, y a su lado, HEAD arroba uno entre llaves.

Para traerlo de vuelta: git reset, guion guion hard, HEAD arroba uno entre llaves. Y el commit regresa.

La documentación de Git dice que el reflog guarda por defecto noventa días.

Pero hay un límite importante. El reflog solo salva lo que guardaste con commit. Lo que nunca guardaste, no vuelve.

Y por eso: nunca uses reset hard sin mirar antes git status y git diff. La documentación de Git además avisa: no lo uses si ya diste esos commits a otra persona.

Ahora sí, lo descartamos de verdad, con git reset hard, HEAD tilde uno.


## Trabajo a medias: stash

Un último caso: un trabajo a medias, que no quieres guardar ni perder.

Cambiamos una línea de README punto md. Con git diff guion guion stat ves que hay un cambio.

Escribe: git stash. Los cambios se guardan en un cajón aparte, y la mesa de trabajo queda limpia.

Con git stash list ves lo que hay en el cajón.

Y con git stash pop, los cambios vuelven.

Sirve, por ejemplo, para cambiar de rama sin perder lo que llevas a medias.

Como era solo una prueba, lo descartamos con git restore.


## Cuál usar en cada caso

Resumen: cuál usar en cada caso.

No guardaste y te arrepientes: git restore.

Guardaste y te arrepientes: git revert, que es seguro y no borra la historia.

Quieres borrar un commit de verdad: git reset hard, solo si nadie más lo tiene.

Perdiste un commit: git reflog.

Y trabajo a medias: git stash.


## Claude Code: rewind y Git

Y ahora, Claude Code.

Tiene su propio botón de deshacer: barra rewind. También barra undo, o pulsar escape dos veces con el cuadro de texto vacío.

Cada vez que le escribes, Claude guarda un punto de control de los archivos que edita. Con rewind vuelves a uno de ellos: a los archivos, a la conversación, o a los dos.

Pero la documentación oficial es clara con sus límites. No deshace lo que hacen los comandos de la terminal, como borrar un archivo con rm. No deshace lo que cambies tú. Y tampoco lo de los subagentes.

Y recomienda seguir usando Git para el historial permanente.

Una nota honesta: en este video no probé rewind de forma interactiva. Cuento lo que dice la documentación.

Por eso, la regla: antes de pedirle a Claude un cambio grande, guarda con commit. Es tu punto de guardado.

Si sale mal, git restore, o git revert, y vuelves atrás en segundos.


## Guardar la regla

Guardamos esa regla en CLAUDE punto md, para que Claude la tenga presente.

Vuelve a main, y borra la rama de prueba con git branch guion D.

Verificar: todo en orden. Quedó como antes.

Abre CLAUDE punto md. En las reglas, agrega una línea: antes de pedirle un cambio de varios archivos, guardar con commit; y nunca reset hard ni restore punto, sin mirar antes git status y git diff.

Recuerda lo del video quince: CLAUDE punto md es contexto, no una orden. Ayuda, pero no lo garantiza.

Guarda con git add, git commit, y la etiqueta video veinticuatro.


## Si algo sale mal

Si algo sale mal, hay cinco errores típicos.

Uno: escribiste git restore y no pasa nada. El archivo no tenía cambios sin guardar. Mira git status.

Dos: git revert dice que tu árbol de trabajo tiene cambios. Guarda o descarta primero, y repite.

Tres: no recuerdas las letras de un commit. Usa git log, o git reflog.

Cuatro: hiciste reset hard por error. Mira el reflog, busca el punto anterior, y vuelve. Solo sirve para lo que habías guardado.

Y cinco: git stash pop tiene un conflicto. Git te lo dice, y no borra el cajón.

Si ninguno es el tuyo: copia el mensaje exacto, completo, y compártelo en los comentarios. Nunca pegues una contraseña.


## Tu práctica

Tu práctica, en seis pasos.

Uno: crea la rama de prueba. Rompe la plantilla base, mira git diff, y vuelve con git restore.

Dos: borra el archivo de las vistas, y recupéralo.

Tres: guarda un commit malo, y deshazlo con git revert. Anota qué pasó con el historial.

Cuatro: guarda otro commit malo, bórralo con reset hard, y recupéralo con el reflog.

Cinco: deja un cambio a medias con git stash, y tráelo de vuelta.

Y seis: pídele a Claude un cambio pequeño en una rama de prueba, y deshazlo con Git. Antes, haz un commit de punto de guardado.


## Lo que aprendiste

Git es tu red de seguridad. Cada commit es un punto de guardado.

Lo que no guardaste se descarta con git restore. Un commit se corrige con git revert, que no borra la historia.

Con reset hard borras un commit, y con el reflog lo puedes recuperar, si lo habías guardado.

Con stash dejas un trabajo a medias en un cajón.

Y antes de pedirle un cambio grande a Claude: commit.


## El siguiente video

En el siguiente video: formularios y validación. Vas a recibir datos de las personas, con seguridad.

Nos vemos en el video veinticinco.
