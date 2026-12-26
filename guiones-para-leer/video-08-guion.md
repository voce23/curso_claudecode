# Video 8: Guardar tu trabajo en GitHub (para principiante absoluto): guion para leer


## Para quién es este video

Si te da miedo perder tu trabajo, este video es para ti.

Hoy guardas tu carpeta en GitHub: una copia de seguridad, en internet, y gratis.

No necesitas saber programar. Solo necesitas escribir unos pocos comandos, y seguir los pasos.

Si viste los videos tres, cuatro y siete, ya tienes todo listo. Los comandos están en un archivo de texto, debajo del video.


## Qué vamos a ver

Primero, una idea sencilla. Git es la máquina del tiempo que instalamos en el video tres: guarda versiones de tu carpeta.

Cada versión guardada se llama commit. Es como una foto de tu carpeta, en ese momento.

Y GitHub es una bodega en internet, donde guardas una copia de esa máquina del tiempo.

Si tu computadora se daña o se pierde, tu trabajo sigue a salvo en la bodega.

Hoy haces tres cosas: preparar la carpeta, sacar la foto, y subirla a la bodega.


## Lo que necesitas

Necesitas cuatro cosas.

Uno: una cuenta gratis en github punto com. Si no la tienes, créala ahora, con tu correo.

Dos: Git instalado, como en el video tres. Compruébalo con git, un espacio, dos guiones seguidos, y la palabra version.

Tres: la carpeta proyecto, de los videos anteriores.

Y cuatro: unos quince minutos. Todo lo que hagamos hoy se puede repetir.

En Mac y en Windows, casi todo es igual. Las diferencias están en el archivo de texto.


## Primer paso: decirle a Git quién eres

Primer paso: decirle a Git quién eres.

Cada foto que guardas lleva tu nombre. Escribe: git, config, dos guiones seguidos, global, user punto name, y tu nombre, entre comillas.

Ahora tu correo, con la misma orden, pero con user punto email, y tu correo entre comillas.

Si no quieres mostrar tu correo, GitHub te da uno privado. Lo encuentras en tu cuenta, en Configuración, y luego Correos.

Qué debes ver: no sale nada. Cuando no hay un mensaje de error, es que funcionó.


## Segundo paso: instalar gh e iniciar sesión

Segundo paso: instalar la herramienta de GitHub para la terminal. Se llama gh.

Escribe: sudo, apt, install, gh. Escribe tu contraseña, que no se ve, y pulsa Enter.

Comprueba con gh, un espacio, dos guiones seguidos, y la palabra version.

Ahora une tu cuenta: escribe gh, auth, login.

gh te hace unas preguntas, en inglés. Elige GitHub punto com, el protocolo HTTPS, y entrar con el navegador.

Te muestra un código de ocho caracteres. Cópialo, y pégalo en la página que se abre. Luego autoriza.

Tu contraseña de GitHub se escribe solo en el navegador, nunca en la terminal.

Qué debes ver: la terminal dice que iniciaste sesión, con tu nombre de usuario.

Ojo: gh guarda una llave de acceso en tu computadora. Es un secreto: no la muestres ni la compartas.


## Tercer paso: preparar la carpeta

Tercer paso: preparar la carpeta.

Entra en proyecto con cd, y escribe git, init, guion b, main. Eso convierte la carpeta en un repositorio: una carpeta con memoria.

Qué debes ver: un mensaje que dice que se inicializó un repositorio vacío.

Ahora, lo más importante: qué no se debe subir. En el video siete creamos un archivo punto env, con una clave falsa.

Mira qué ve Git. Escribe git, status. Aparece punto env, entre los archivos sin seguimiento. Si no hacemos nada, se subiría.

Para evitarlo existe un archivo llamado punto gitignore. Es la lista de lo que Git debe ignorar.

Escribe: eco, entre comillas, punto env, el signo mayor que, y punto gitignore.

Vuelve a escribir git, status. Ahora punto env ya no aparece, pero aparece punto gitignore.

Esa es tu primera barrera: lo secreto se queda en tu computadora.


## Cuarto paso: la primera foto

Cuarto paso: sacar la primera foto de tu carpeta. Son dos comandos.

Primero: git, add, y un punto. Eso dice: prepara todo lo que hay aquí, menos lo que ignoramos.

Luego: git, commit, guion m, y entre comillas, un mensaje corto. Por ejemplo: mi primer guardado.

Qué debes ver: una línea con la rama, main, y cuántos archivos se guardaron.

El mensaje es como la etiqueta de la foto. Escribe algo que tu yo del futuro entienda.

Para ver tus fotos, escribe git, log, dos guiones seguidos, oneline.


## Quinto paso: subir tu carpeta

Quinto paso: subir tu carpeta a la bodega.

Escribe: gh, repo, create, proyecto, dos guiones private, dos guiones source, igual, punto, y dos guiones push.

Private significa privado: solo tú puedes ver tu bodega. Hoy empezamos siempre en privado.

Source igual punto, significa: usa esta carpeta. Y push significa: súbela ahora.

Qué debes ver: gh te dice que creó el repositorio, que le puso su dirección web, y que subió tus fotos.

Abre esa dirección en tu navegador. Verás tus archivos: notas punto txt, saludo punto txt, y punto gitignore. Y no está punto env.

Esa es tu copia de seguridad. Tu trabajo ya vive en dos lugares.

Ya que estás en GitHub, mira un momento la página. Arriba verás tu nombre de usuario, y el de tu repositorio, proyecto.

Verás también la palabra Private. Te recuerda que nadie más puede ver esta carpeta.

Busca el número de commits, junto a un reloj. Haz clic ahí para ver todas tus fotos, con su mensaje y su fecha.

Cada foto se puede abrir, y muestra exactamente qué líneas cambiaron. Esa es la máquina del tiempo funcionando.


## Sexto paso: guardar cambios nuevos

Sexto paso: lo que harás todos los días. Cambia un archivo, por ejemplo agrega una línea a notas punto txt.

Luego repite tres comandos: git add, git commit, y git push.

Add prepara. Commit saca la foto. Push la sube. Prepara, foto, sube.

Qué debes ver: en GitHub, el archivo con tu cambio, y tu mensaje en la lista.

También puedes pedirle a Claude que lo haga. Escribe: haz un commit con un mensaje claro.

Claude te pedirá permiso para cada comando. Lee el camino, y el verbo, como en el video siete.


## Recuperar tu trabajo

Ahora, la mejor parte de una copia de seguridad: recuperar tu trabajo.

Imagina que cambiaste de computadora, o que la tuya se dañó. Instala Git y gh, como hoy, e inicia sesión con gh, auth, login.

Luego escribe: gh, repo, clone, y el nombre de tu repositorio: proyecto.

Qué debes ver: gh baja tu carpeta, con todo lo que subiste y todas tus fotos.

Una cosa no baja: el archivo punto env, porque nunca lo subimos. Tus secretos los guardas aparte, en un lugar seguro.

Por eso esta copia es un respaldo de tu trabajo, no de tus claves.


## La regla de oro: sin secretos

Una regla de oro: antes de subir, mira qué se va a subir. Escribe git status, y revisa la lista.

Busca secretos: contraseñas, claves, archivos punto env. Si ves uno, no lo subas.

Si ya subiste una clave por error, borrarla del archivo no basta: Git guarda todo el historial.

Si pasa, haz lo mismo que en el video siete: borra la clave del servicio, y crea una nueva.

Y deja tu repositorio en privado hasta estar seguro. Hacerlo público es otra decisión.


## Si algo sale mal

Si algo sale mal, respira. Git casi siempre dice qué pasó.

Si dice que no reconoce el comando git, vuelve al video tres.

Si dice que no encuentra gh, repite el segundo paso.

Si dice que no tienes permiso para subir, entra otra vez con gh, auth, login.

Si dice que el repositorio ya existe, elige otro nombre para tu proyecto.

Si dice que no hay nada para guardar, es que no cambiaste ningún archivo.

Si algo no se arregla, copia el mensaje exacto del error y compártelo en los comentarios.


## Tu práctica

Resumen: hoy guardaste tu trabajo en GitHub, sin subir ni un secreto.

Los comandos de hoy: git init, git status, git add, git commit, git push, y gh repo create.

Tu práctica, paso uno: configura tu nombre y tu correo en Git.

Paso dos: instala gh, e inicia sesión con tu navegador.

Paso tres: en proyecto, escribe git init, y crea el punto gitignore con punto env.

Paso cuatro: sácale la primera foto, con git add y git commit.

Paso cinco: sube tu carpeta, en privado, con gh repo create.

Y paso seis: cambia un archivo, y súbelo con add, commit, y push.

Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.

En el siguiente video: cómo funciona una sesión de Claude Code, y qué recuerda.

