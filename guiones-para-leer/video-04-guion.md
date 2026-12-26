# Video 4: VS Code y la terminal a fondo (para principiante absoluto): guion para leer


## Para quién es este video

Si la terminal todavía te da miedo, este video es para ti.

Hoy aprendes a moverte por las carpetas de tu computadora, y a abrir tu primera carpeta en VS Code.

No necesitas saber programar. Solo necesitas escribir unos pocos comandos, y mirar la pantalla.

Si viste el video tres, ya tienes todo instalado. Hoy aprendes a usarlo.

Los comandos están en un archivo de texto, debajo del video. Puedes copiarlos y pegarlos.


## Qué vamos a aprender

Tu computadora guarda todo en carpetas, y la terminal siempre está parada en una de ellas.

Una carpeta es como una habitación de una casa. Dentro tiene cosas: otras carpetas, y archivos.

La ruta es la dirección de esa habitación: te dice en qué parte de la casa está.

Es como una persona que está dentro de una habitación: desde ahí ve lo que hay, y puede ir a otra.

Con unos pocos comandos puedes preguntar dónde estás, mirar qué hay, entrar a otra habitación, y crear cosas nuevas.

¿Por qué importa? Porque Claude Code trabaja en la carpeta donde lo abres.

Si lo abres en la carpeta correcta, ve tu proyecto. Si no, no ve nada de lo que quieres mostrarle.


## Lo que necesitas

Necesitas solo tres cosas.

Uno: tener lista la terminal. Ábrela con Control, Alt y T, como en el video tres.

Dos: tener instalado Visual Studio Code, que abreviamos VS Code.

Tres: la carpeta de pruebas que creamos, o cualquier carpeta nueva. Si no la tienes, hoy la creamos.

En Mac, los comandos de hoy son iguales. En Windows, con PowerShell, casi todos funcionan igual. En el archivo de texto están las diferencias.


## Primer comando: dónde estoy

Para saber dónde estás, escribe pe, doble ve, de: la palabra pwd. Y pulsa Enter.

Pwd significa: dime en qué carpeta estoy.

La terminal responde con una línea que empieza con una barra, y tiene nombres separados por barras.

Esa línea es la ruta, la dirección de la habitación donde estás. Por ejemplo: barra home, barra tu nombre, barra pruebas.

En tu computadora los nombres serán distintos, y no importa. Lo importante es saber leerla: cada nombre es una carpeta dentro de la anterior.

Cuando abres la terminal, empieza en tu carpeta personal, que es tu casa. El prompt la muestra con una raya ondulada.


## Segundo comando: qué hay aquí

Segundo comando: mirar qué hay en esa habitación.

Escribe ele, ese: la palabra ls. Y pulsa Enter.

Ls muestra los nombres de las carpetas y los archivos que hay dentro de la carpeta donde estás.

Si la carpeta está vacía, no escribe nada. Eso no es un error: significa que no hay nada dentro.

Pregunta primero dónde estás con pwd, y luego mira qué hay con ls. Son tus dos ojos en la terminal.


## Tercer comando: crear una carpeta

Tercer comando: crear una habitación nueva.

Escribe mkdir, un espacio, y la palabra proyecto. Pulsa Enter.

Mkdir significa: crear carpeta. No responde nada, pero la carpeta ya existe.

Compruébalo con ls: ahora aparece la palabra proyecto.

Un consejo: para nombrar carpetas, usa minúsculas y no uses espacios. Así evitas errores.


## Cuarto comando: entrar y salir

Cuarto comando: entrar y salir de las carpetas.

Para entrar, escribe cd, un espacio, y el nombre de la carpeta: cd proyecto.

Cd significa: cambiar de carpeta. Es como abrir la puerta de una habitación y pasar.

Fíjate en el prompt: ahora termina con la palabra proyecto. Eso te dice dónde estás.

Para volver, escribe cd, un espacio, y dos puntos seguidos.

Los dos puntos seguidos significan: una carpeta hacia arriba, como subir un piso.

Y hay un atajo: si escribes solo cd, sin nada más, vuelves directo a tu carpeta personal, a tu casa.

Prueba: entra con cd proyecto, comprueba con pwd, sal con cd dos puntos, y vuelve a comprobar.


## Quinto paso: crear un archivo

Quinto paso: crear un archivo dentro de una carpeta. Entra primero en proyecto.

Escribe touch, un espacio, y notas punto txt. Pulsa Enter.

Touch crea un archivo vacío. El punto txt al final significa que es un archivo de texto.

Mira con ls: aparece notas punto txt.

Guardemos una frase. Escribe: eco, un espacio, hola desde la terminal entre comillas, un signo mayor que, y saludo punto txt.

El signo mayor que significa: guarda esto dentro de este archivo. No muestra nada, pero crea el archivo con la frase.

Para ver el contenido, escribe cat, un espacio, y saludo punto txt.

Cat muestra lo que hay dentro de un archivo. Aparece la frase: Hola desde la terminal.

Acabas de crear un archivo y de leerlo, sin abrir ningún programa.


## Tres trucos que ahorran tiempo

Ahora, tres trucos que ahorran mucho tiempo.

Primer truco: la tecla Tab. Escribe cd pro, y pulsa Tab. La terminal completa la palabra por ti.

Si hay varias opciones, pulsa Tab dos veces y te las muestra. Escribir menos significa equivocarse menos.

Segundo truco: la flecha hacia arriba. Trae los comandos que ya escribiste, uno por uno.

Tercer truco: la palabra clear, que limpia la pantalla cuando está llena. No borra nada, solo la limpia.


## Si algo sale mal

Si algo sale mal, respira. Casi siempre es una letra.

El error más común es este: no existe el fichero o el directorio.

Significa: esa carpeta o ese archivo no existe donde estás ahora.

Revisa tres cosas: que escribiste bien el nombre, que las mayúsculas y las minúsculas son iguales, y que estás en la carpeta correcta. Para eso están pwd y ls.

Si el nombre tiene espacios, la terminal se confunde. Por eso conviene no usarlos.

Un aviso: existe un comando, rm, que borra para siempre. Hoy no lo usamos, y no lo escribas si no sabes qué borra.


## Abrir la carpeta en VS Code

Ahora, la segunda parte: abrir tu carpeta en VS Code.

Hay dos formas. La primera, desde la terminal. Entra en tu carpeta, por ejemplo, proyecto.

Escribe code, un espacio, y un punto. Pulsa Enter.

El punto significa: esta carpeta, la carpeta donde estoy. Se abre VS Code con esa carpeta.

La segunda forma: abre VS Code desde el menú de aplicaciones, y en el menú de arriba elige Archivo, y luego Abrir carpeta.

Elige tu carpeta y pulsa Abrir.

La primera vez, VS Code te pregunta si confías en los autores de la carpeta. Es una medida de seguridad.

Para tus propias carpetas, responde: sí, confío en los autores.

Para carpetas que bajas de internet y no conoces, es mejor abrirlas sin confiar, en modo restringido, hasta revisarlas.


## Conociendo VS Code

Conozcamos las partes de VS Code.

A la izquierda está el Explorador: muestra las carpetas y los archivos de tu proyecto, igual que ls, pero con dibujos.

En el centro está el editor: ahí se abren y se escriben los archivos.

Abajo puede aparecer el panel de la terminal. Y abajo del todo, una barra con información.

Para crear un archivo desde el Explorador, pasa el ratón sobre el nombre de tu carpeta y pulsa el icono de Nuevo archivo.

Escribe un nombre, por ejemplo hola punto txt, y pulsa Enter. Se abre en el editor.

Escribe algo, y guarda con Control y S.

Ahora abre la terminal de VS Code: en el menú de arriba, Terminal, y Nuevo terminal. O pulsa Control y la tecla de la comilla invertida.

Esa tecla, la comilla invertida, está cerca de la tecla Enter o de la tecla Escape, según tu teclado. Con el menú no hay duda.

Esa terminal ya está parada en la carpeta que abriste. Compruébalo con pwd.

Y con ls verás el archivo hola punto txt que acabas de crear con el Explorador.

El Explorador y la terminal ven la misma carpeta, con dos formas distintas de mirarla.


## Claude Code y la carpeta

Ahora la pieza clave: Claude Code y la carpeta.

Claude Code trabaja en la carpeta donde lo abres. Esa es toda la regla.

Por eso la rutina de siempre tiene dos pasos: primero, entra en la carpeta de tu proyecto con cd. Segundo, escribe claude.

Pruébalo en la terminal de VS Code: escribe claude, y pulsa Enter.

Verás la pantalla de Claude Code, con el nombre de tu carpeta. Esa conversación queda ligada a esa carpeta.

Todavía no vamos a pedirle nada: eso lo hacemos en el video cinco.

Para salir, escribe barra, exit, y pulsa Enter. Volverás a tu terminal.

En el terminal no se hace clic: se usan el teclado y las flechas. Con Escape interrumpes a Claude si está trabajando.


## Tu práctica

Resumen: hoy aprendiste a moverte por las carpetas con la terminal, y a abrir una carpeta en VS Code.

Los comandos de hoy: pwd, ls, cd, mkdir, touch y cat.

Tu práctica, paso uno: crea una carpeta con mkdir, y entra en ella con cd.

Paso dos: crea un archivo con touch, y otro con eco y el signo mayor que. Mira con ls, y lee con cat.

Paso tres: abre la carpeta en VS Code con code y un punto.

Paso cuatro: crea un archivo desde el Explorador, y compruébalo con ls en la terminal de VS Code.

Paso cinco: abre Claude Code en esa carpeta, mira que muestra su nombre, y sal con barra exit.

Anota qué respondió cada comando. Si algo no funcionó, copia el mensaje de error y compártelo en los comentarios.

En el siguiente video: tu primera sesión con Claude Code, hablando con él por primera vez.

