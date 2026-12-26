# Video 12: Preparar tu computadora: Python, entornos virtuales y pip (para principiante absoluto): guion para leer


## Para quién es este video

Si nunca preparaste tu computadora para programar, este video es para ti.

Hoy dejas lista la base de nuestro proyecto: Python, un entorno virtual, y Django 6 instalado.

Y cuando termines, tendrás una carpeta de proyecto guardada con Git, lista para empezar a construir.

Los comandos están en un archivo de texto, debajo del video.


## Qué vamos a ver

Imagina que cada proyecto es un taller.

Un entorno virtual es la caja de herramientas de ese taller: solo tiene lo que ese proyecto necesita.

Así, las herramientas de un proyecto no se mezclan con las de otro, ni con las de tu computadora.

Es como tener un cajón de herramientas para cada trabajo, en vez de una sola mesa llena de cosas revueltas.

Pip es la tienda donde consigues esas herramientas: le pides un nombre, y las descarga.

Y requirements punto t x t es la lista de compras: dice exactamente qué herramientas lleva la caja.

Con esa lista, cualquier persona puede armar la misma caja en otra computadora.


## Lo que necesitas

Necesitas cuatro cosas.

Uno: Python tres punto doce o más, como en el video once.

Dos: Git, como en el video ocho.

Tres: conexión a internet, porque vamos a descargar Django.

Y cuatro: unos quince minutos.

Si te falta alguno, mira los videos anteriores: ahí los dejamos instalados.


## Primer paso: la carpeta

Primer paso: la carpeta del proyecto.

En la terminal, escribe: mkdir, un espacio, cursosia. Y luego: cd, un espacio, cursosia.

Esa carpeta será la casa de todo lo que hagamos en el proyecto.


## Segundo paso: por qué un entorno virtual

Segundo paso: por qué necesitamos un entorno virtual.

Si intentas instalar algo con pip directamente, en Debian te sale un error en inglés. Puedes probarlo: pip3, un espacio, install, un espacio, requests.

Qué debes ver: externally managed environment, que significa: entorno administrado desde afuera.

Debian está protegiendo los programas de tu sistema. Y te dice qué hacer: crear un entorno virtual.

No uses la opción que dice break system packages: puede romper tu computadora.

Por eso existe el entorno virtual: una zona segura donde instalas lo que quieras, sin tocar tu sistema.


## Tercer paso: crear y activar el entorno

Tercer paso: crear el entorno virtual.

Escribe: python3, un espacio, guion m, un espacio, venv, un espacio, y punto venv.

No aparece nada, y eso es normal. Pero ahora hay una carpeta nueva, escondida, llamada punto venv.

Para verla, escribe: ls, un espacio, guion a.

Ahora hay que activarlo: source, un espacio, punto venv, barra, bin, barra, activate.

Qué debes ver: al comienzo de la línea de la terminal, aparece punto venv entre paréntesis. Eso significa: la caja de herramientas está abierta.

En Windows se activa con: punto venv, barra invertida, Scripts, barra invertida, activate. Está en el archivo de texto.

Mientras el entorno esté activo, python y pip usan solo esa caja.

Es como entrar al taller: mientras estés adentro, usas solo sus herramientas. Al salir, vuelves a tu computadora normal.

Compruébalo: escribe which, un espacio, python. Verás que la ruta termina dentro de tu carpeta cursosia.


## Cuarto paso: instalar Django

Cuarto paso: instalar Django con pip.

Copia este comando del archivo de texto: pip install, y el nombre de Django, con la versión seis punto cero.

Pip descarga Django y sus ayudantes, y los guarda solo en esta caja. Tarda unos segundos.

Qué debes ver: la frase Successfully installed, que significa: instalado con éxito, y los nombres de las piezas.

Para comprobarlo, escribe: python, un espacio, guion m, un espacio, django, un espacio, dos guiones seguidos, version.

Qué debes ver: seis punto cero, y un número más. Ese es Django, instalado.

Usamos esa versión seis punto cero para que todos veamos lo mismo en el curso, y no haya sorpresas.


## Quinto paso: la lista de compras

Quinto paso: la lista de compras.

Escribe: pip, un espacio, freeze, un espacio, el signo mayor que, un espacio, requirements punto t x t.

Eso guarda en un archivo la lista exacta de lo que instalaste, con sus versiones.

Para verla, escribe: cat, un espacio, requirements punto t x t. Verás tres líneas: Django, y dos ayudantes.

El doble signo igual significa: exactamente esta versión. Así, todos tendremos las mismas herramientas.

Cada vez que instales algo nuevo, repites este comando, y la lista se actualiza sola.


## Sexto paso: guardar con Git

Sexto paso: guardar el proyecto con Git.

Primero, la barrera: crea el archivo punto gitignore, con dos renglones: punto venv, y punto env.

El entorno virtual no se sube: pesa mucho, y cada computadora crea el suyo. Y el archivo punto env es donde irán los secretos.

Ahora: git init, guion b, main. Después, git add, un punto. Y mira lo que hay con git status.

Qué debes ver: aparecen punto gitignore y requirements punto t x t, pero no la carpeta punto venv. Ahora sí: git commit, guion m, y un mensaje corto.

Si nunca usaste Git, repasa el video ocho: ahí explicamos qué es un commit y para qué sirve.


## Séptimo paso: armar el entorno otra vez

Séptimo paso: la prueba de la lista de compras.

Vamos a borrar el entorno, y a armarlo otra vez usando solo la lista. Para salir del entorno, escribe: deactivate.

Ahora borra la carpeta: rm, un espacio, guion r f, un espacio, punto venv. Es un comando de borrar: úsalo solo con esta carpeta.

Crea otro entorno, actívalo, y escribe: pip install, guion r, requirements punto t x t.

Pip instala todo lo que dice la lista. Así, en cualquier computadora, tu proyecto se arma con unos pocos comandos.

Si algo falla aquí, casi siempre es porque olvidaste activar el entorno nuevo.

Ahí está el secreto de trabajar en equipo, y de publicar un proyecto en un servidor.


## Octavo paso: leerlo con Claude

Octavo paso: que Claude te lo explique.

Abre Claude en tu carpeta, y pídele: Explícame el archivo requirements punto t x t, con palabras muy sencillas. No cambies nada.

Qué debes ver: Claude explica que es una lista de compras del proyecto, y qué hace cada pieza.

Un consejo: antes de abrir Claude en un proyecto, activa el entorno. Así, lo que Claude ejecute usará las herramientas correctas.

Y recuerda: Claude puede equivocarse. Compara lo que dice con lo que ves en la terminal.


## La trampa más común

Una trampa muy común: el entorno se desactiva cuando cierras la terminal.

Si abres una terminal nueva, el punto venv ya no aparece. Tienes que activarlo otra vez, dentro de la carpeta.

Si no lo activas, python no encuentra Django, y dice: No module named django.

Es la causa número uno de errores en este tipo de proyectos. Antes de preocuparte, mira si ves el punto venv.


## Para qué sirve en el proyecto

Una cosa más: lo que hicimos hoy es el proyecto de verdad.

El proyecto del curso ya tiene esta misma base, guardada con una etiqueta de Git llamada video doce. Así puedes comparar con la tuya.

En el video dieciocho creamos el proyecto Django dentro de esta carpeta.

Dentro de poco, esta carpeta tendrá un proyecto completo: páginas, cuentas, cursos y pagos.


## Si algo sale mal

Si algo sale mal, respira. Nada de esto puede dañar tu computadora, porque todo vive dentro de la carpeta.

Si pip dice externally managed environment, te falta activar el entorno.

Si dice que no encuentra pip o python, también: activa el entorno primero.

Si el comando venv se queja, en Debian instala el paquete python3 venv, con apt y tu permiso de administrador.

Si algo no se arregla, copia el mensaje exacto y compártelo en los comentarios.


## Tu práctica

Resumen: un entorno virtual es una caja de herramientas por proyecto, pip es la tienda, y requirements es la lista de compras.

Tu práctica, paso uno: crea la carpeta cursosia y entra en ella.

Paso dos: crea el entorno virtual y actívalo.

Paso tres: instala Django con pip, y comprueba la versión.

Paso cuatro: guarda la lista con pip freeze.

Paso cinco: crea el punto gitignore, y haz tu primer commit con Git.

Y paso seis: borra el entorno, y vuelve a crearlo usando solo la lista.

Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.

Recuerda: no hace falta que te salga a la primera. Repetir el ejercicio es parte de aprender.

En el siguiente video: instalar PostgreSQL, la despensa de nuestro proyecto.

