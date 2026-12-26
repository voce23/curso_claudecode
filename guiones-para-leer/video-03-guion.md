# Video 3 (versión para principiante absoluto): guion para leer


## Para quién es este video

Si nunca usaste una terminal, este video es para ti.

Instalamos Claude Code en tu Debian, desde cero, paso a paso, sin saltarnos nada.

No necesitas saber programar. Solo necesitas copiar, pegar y mirar la pantalla.

Tendrás instalados Claude Code, Git y Visual Studio Code: tres programas que vamos a usar en todo el curso.

Puedes ir a tu ritmo: pausa el video cuando quieras, y repite cada paso las veces que haga falta.

Todos los comandos que escribimos están en un archivo de texto que puedes descargar, debajo del video. Así no tienes que copiarlos a mano.


## Qué vamos a instalar

Claude Code es un ayudante. Le dices en español lo que quieres, y él trabaja dentro de tu computadora.

La terminal es como mandarle mensajes de texto a tu computadora: tú escribes una orden, y ella responde.

Visual Studio Code es tu escritorio de trabajo: ahí abres tus carpetas y tus archivos.

Git es como una máquina del tiempo: guarda versiones de tu proyecto, para que puedas volver atrás si algo sale mal.

Y Debian es el sistema operativo de tu computadora: el programa principal que hace funcionar todo lo demás. Es como Windows, pero libre y gratuito.

Hoy dejamos listos tres programas: Git, Visual Studio Code y Claude Code. La terminal ya viene con tu Debian.


## Lo que necesitas

Necesitas solo cuatro cosas.

Uno: una computadora con el sistema operativo Debian, o con Ubuntu. Si no sabes cuál tienes, abre Configuración y busca la opción Acerca de.

Debian diez o más nuevo sirve. Yo uso Debian trece.

Dos: conexión a internet, porque Claude Code necesita internet para funcionar.

Tres: cuatro gigas de memoria como mínimo. En la misma pantalla de Acerca de aparece cuánta tienes.

Cuatro: una cuenta de pago de Claude: Pro, Max o Ultra. La cuenta gratis no sirve para Claude Code.

Si todavía no tienes la cuenta, puedes ver este video igual, y pagar después.

Una última cosa: Claude debe estar disponible en tu país. Si dudas, la lista oficial está en la guía.


## La terminal, sin miedo

Ahora, lo más importante del video: perderle el miedo a la terminal.

Mucha gente cree que la terminal es peligrosa, o solo para expertos. No es así.

La terminal solo hace lo que tú le escribes, y no hace nada hasta que pulsas la tecla Enter.

Con los comandos de este video, si escribes algo mal, lo único que pasa es que la computadora te dice que no entendió.

Para abrirla, pulsa a la vez las teclas Control, Alt y T.

Si no se abre, busca la palabra Terminal en el menú de aplicaciones, y haz clic en ella.

Se abre una ventana con letras. No te asustes: esa es la terminal.

Fíjate en la última línea. Termina con un signo de dólar y un cursor que parpadea.

Esa línea se llama prompt, y significa: estoy lista, dime qué hacer.

Probemos. Escribe la palabra echo, un espacio, y la palabra Hola. Luego pulsa Enter.

La computadora repitió la palabra: Hola. Diste tu primera orden.

Una orden se llama comando. Un comando es una palabra, y a veces unos datos después, que le dicen a la computadora qué hacer.

Otro ejemplo: escribe date, y pulsa Enter. Te muestra la fecha y la hora.

Tres cosas que debes saber. Primera: los espacios importan. Segunda: las mayúsculas y las minúsculas importan. Tercera: siempre se termina con Enter.

Si te equivocas, no pasa nada: pulsa la flecha hacia arriba para traer el comando anterior, corrígelo, y pulsa Enter otra vez.

Y si algo se queda trabajado y no termina, pulsa Control y C para cancelarlo.

Para pegar un comando en la terminal, usa Control, Shift y V, o haz clic derecho y elige Pegar.

Atención: en la terminal, Control V no pega.


## El permiso de administrador

Para instalar programas, la computadora pide permiso de administrador.

Eso se escribe con la palabra sudo al principio del comando. Significa: hazlo con permiso de administrador.

Cuando uses sudo, te pedirá tu contraseña.

Y aquí viene lo que asusta a todos: mientras escribes la contraseña, no se ve nada. Ni puntos, ni asteriscos.

Es normal. Escríbela aunque no se vea, y pulsa Enter.

Si te equivocas, te lo dice, y puedes intentarlo otra vez.

Usa sudo solo con los comandos de esta guía, y nunca con comandos que no sepas de dónde vienen.


## Paso 1: Git

Paso uno: instalar Git.

Git guarda las versiones de tu trabajo. Lo vamos a usar más adelante, y conviene tenerlo desde ahora.

Primero, actualizamos la lista de programas disponibles. Escribe: sudo apt update.

apt es como la tienda de aplicaciones de Debian, pero por texto. Con update, le pides que actualice su catálogo.

Pulsa Enter, escribe tu contraseña, y espera. Verás pasar muchas líneas de texto: es normal.

Cuando vuelva a aparecer el prompt, terminó.

Ahora instalamos: sudo apt install git.

Si pregunta si quieres continuar, escribe la letra S y pulsa Enter. Si tu sistema está en inglés, es la letra Y.

Cuando el prompt vuelva, comprobamos: escribe git, un espacio, dos guiones seguidos, y la palabra version.

En mi computadora responde: git version dos punto cuarenta y siete punto tres.

Si ves las palabras git version y un número, vas bien. El número puede ser distinto, y no importa.

Si ves un mensaje que dice orden no encontrada, revisa que escribiste bien las letras y los guiones.


## Paso 2: VS Code

Paso dos: Visual Studio Code, que abreviamos VS Code.

Es el programa donde vamos a abrir y ordenar nuestros proyectos. Es gratis y lo hace Microsoft.

Abre tu navegador y entra a la página code punto visualstudio punto com.

Busca el botón de descargar para Linux, y elige el paquete punto deb, de sesenta y cuatro bits.

Se descarga un archivo en tu carpeta de Descargas.

Ábrelo con doble clic. Si se abre el instalador de programas, pulsa Instalar y escribe tu contraseña. Si no, el comando alternativo está en el archivo de texto.

Durante la instalación puede preguntarte si agregas el repositorio de Microsoft. Un repositorio es la tienda de donde Debian descarga programas.

Responde que sí: así VS Code se actualizará solo.

Cuando termine, búscalo en el menú de aplicaciones escribiendo Code, y ábrelo.

Verás una ventana con un editor. Por ahora no hace falta tocar nada.

Mira el menú de arriba: busca Terminal, y elige Nuevo terminal.

Se abre una terminal dentro de VS Code. Es la misma de antes, pero dentro de tu escritorio de trabajo.

Para comprobar, escribe code, un espacio, dos guiones seguidos, y la palabra version.

En mi computadora responde: uno punto ciento cuarenta y cinco punto dos.


## Paso 3: Claude Code

Paso tres: Claude Code, el protagonista.

Vamos a usar el instalador oficial de Claude, que es la forma recomendada, y es un solo comando.

Copia el comando del archivo de texto. Empieza con la palabra curl.

Lo explico con palabras sencillas: curl descarga el instalador desde la página oficial de Claude, y la barra vertical con la palabra bash lo pone a funcionar.

No necesitas entenderlo letra por letra. Basta con copiarlo completo, sin cambiar nada.

Importante: no escribas sudo delante de este comando. Claude Code se instala solo para ti, y no necesita permiso de administrador.

Pega el comando con Control, Shift y V, y pulsa Enter.

Ahora viene la parte que confunde: no verás ninguna barra de progreso.

La pantalla parece quieta, pero está descargando. Espera sin cerrar la ventana, hasta que aparezca el mensaje: Claude Code successfully installed.

Si el mensaje está en inglés, no importa: significa que se instaló con éxito.

Ahora cierra esa terminal y abre una nueva. Así la computadora se entera de que hay un programa nuevo.

Escribe claude, un espacio, dos guiones seguidos, y la palabra version.

En mi computadora responde: dos punto uno punto trescientos dieciséis, y entre paréntesis, Claude Code.

Si ves un número de versión, ya tienes Claude Code instalado. Felicidades.


## Si no lo encuentra

El error más común es este: claude, orden no encontrada.

Significa que la computadora no sabe dónde buscar el programa que acabamos de instalar.

La solución son dos líneas, que están en el archivo de texto. Cópialas y pégalas, una por una, y pulsa Enter después de cada una.

La primera le dice a la computadora dónde buscar. La segunda recarga su memoria.

Después, cierra la terminal, abre una nueva, y prueba otra vez: claude, dos guiones, version.

Si el instalador te mostró al final un mensaje con otra solución, sigue la suya: el instalador sabe cómo quedó tu computadora.


## El primer arranque

Ahora, la primera vez que usamos Claude Code.

Primero crearemos una carpeta de pruebas. En la terminal escribe: mkdir, un espacio, y la palabra pruebas.

mkdir significa: crear carpeta. Ahora entra en ella con: cd, un espacio, y la palabra pruebas.

cd significa: ir a una carpeta. Fíjate que el prompt cambia: ahora aparece la palabra pruebas.

Ya estás dentro de tu carpeta de pruebas. Ahora escribe claude, y pulsa Enter.

La primera vez, Claude Code te pide iniciar sesión. Se abre tu navegador, y ahí entras con tu cuenta de Claude.

Sigue las instrucciones del navegador. Tu contraseña se escribe solo ahí, en la página de Claude, nunca en la terminal.

Cuando termine, vuelve a la terminal. Verás la pantalla de Claude Code, con su versión y el nombre de la carpeta donde estás.

Todavía no vamos a pedirle nada: eso lo hacemos en el video cinco.

Para salir, escribe barra, exit, y pulsa Enter. Volverás a tu terminal de siempre.


## Revisión con claude doctor

Ahora, una revisión completa de lo que instalamos.

Escribe claude, un espacio, y la palabra doctor.

Doctor significa médico: revisa tu instalación y te dice si todo está bien. No cambia nada, solo mira.

En mi computadora dice: instalación nativa, actualizaciones automáticas activas, y ningún problema encontrado.

Si ves un aviso, léelo con calma: suele traer la solución sugerida.


## La trampa de la variable

Ahora cumplimos la promesa del video anterior: comprobar una trampa que puede cobrarte de más.

Una variable es como una etiqueta pegada en tu computadora: tiene un nombre y un dato guardado.

Si existe una variable llamada ANTHROPIC API KEY, Claude Code puede usar esa clave en lugar de tu suscripción, y cobrarte por uso.

Quien nunca usó la API probablemente no la tiene, pero conviene comprobarlo, y toma diez segundos.

Copia del archivo de texto el comando de la variable y pégalo en la terminal.

Este comando pregunta si la variable existe, pero no muestra su valor, para que tu clave no aparezca en pantalla.

Si responde: no existe, perfecto. No tienes que hacer nada más. A mí me responde: no existe.

Si responde: sí existe, no te asustes. Puede que la hayas puesto tú a propósito, o que venga de una guía que copiaste.

Para esa ventana, el comando unset la borra hasta que la cierres. En la guía están los pasos para quitarla para siempre.

Y recuerda: nunca muestres ni pegues tu clave en videos, chats o comentarios.


## Si algo sale mal

Si algo sale mal, respira. Muchas veces es una letra de más, o un espacio que falta.

Primero, lee el mensaje de error completo. Aunque esté en inglés, suele decir qué falló.

Segundo, compara con el comando del archivo de texto: copia y pega, en vez de escribir.

Tercero, copia el mensaje exacto del error, y compártelo en los comentarios del video.

Y nunca pegues comandos que te mande un desconocido: pueden dañar tu computadora.


## Tu práctica

Resumen: hoy aprendiste a abrir la terminal, a escribir comandos, y a instalar tres programas.

Tu práctica, paso uno: instala Git y comprueba su versión.

Paso dos: instala Visual Studio Code y comprueba su versión.

Paso tres: instala Claude Code y revisa con claude doctor.

Paso cuatro: comprueba la variable.

Paso cinco: crea la carpeta de pruebas, entra en ella, y abre Claude Code una vez para iniciar sesión.

Anota lo que respondió cada comando. Si algo no funcionó, copia el mensaje de error.

En el siguiente video: VS Code y la terminal a fondo, para que te muevas con confianza.

