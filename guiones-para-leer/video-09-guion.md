# Video 9: Cómo funciona una página web (para principiante absoluto): guion para leer


## Para quién es este video

Si nunca entendiste qué pasa cuando abres una página web, este video es para ti.

Hoy sigues el recorrido completo: desde tu clic en el navegador, hasta la información guardada en una base de datos.

No necesitas saber programar. Solo necesitas imaginar un restaurante, y escribir unos comandos muy simples.

Este es el primer video del proyecto: construir una plataforma de cursos en línea con Django 6. Todo lo que hagamos parte de lo de hoy.

Los comandos están en un archivo de texto, debajo del video.


## Qué vamos a ver

Primero, una idea sencilla: una página web es como pedir comida en un restaurante.

Tú eres el cliente. Tu navegador es el que hace el pedido.

El servidor web es el mesero: recibe tu pedido, y lo lleva a la cocina.

La cocina es Django, el programa que prepara la página.

Y la base de datos es la despensa: ahí se guardan los ingredientes, es decir, la información.

Cuando la comida está lista, el mesero la trae a tu mesa. Esa es la página que ves.


## Lo que necesitas

Necesitas tres cosas.

Uno: tu navegador, el que ya usas todos los días.

Dos: la terminal, como en los videos anteriores, y conexión a internet.

Y tres: unos diez minutos. Hoy solo miramos y preguntamos: no cambiamos nada de tu computadora.

En Mac y en Windows, casi todo es igual. Las diferencias están en el archivo de texto.


## Primer paso: la dirección

Primer paso: la dirección. Todo empieza cuando escribes una dirección en el navegador.

Se llama URL. Por ejemplo: https, dos puntos, dos barras, example punto com.

Tiene partes, como la dirección de una casa. La primera, https, dice cómo te comunicas, y la ese significa que va protegido.

La segunda, example punto com, es el dominio: el nombre del lugar, como el nombre de la ciudad.

Y la tercera es la ruta: lo que pides dentro del lugar, como el número de la casa. Si no hay ruta, pides la entrada principal.

En nuestra plataforma, la dirección de la lista de cursos será algo como cursosia punto test, barra, cursos.


## Segundo paso: encontrar el servidor

Segundo paso: encontrar dónde vive el servidor.

Tu navegador no entiende nombres, solo números. Ese número se llama dirección IP.

Para saber el número de un nombre, pregunta al DNS, que es como una agenda de direcciones de sitios web.

Compruébalo tú: escribe ping, un espacio, guion c, un espacio, uno, un espacio, y example punto com. Pulsa Enter.

Qué debes ver: una línea con el nombre, y entre paréntesis, un número: la dirección IP del servidor.

Ese número puede cambiar de un día a otro, y de un sitio a otro. No importa: lo importante es que apareció.


## Tercer paso: el pedido y la respuesta

Tercer paso: el pedido y la respuesta. Ya sabes dónde está el mesero: ahora le haces el pedido.

Tu navegador envía un pedido con una ruta y un método. Si solo quieres mirar una página, el método se llama GET, que significa: dame.

Para verlo sin navegador, escribe: curl, un espacio, guion i mayúscula, un espacio, y la dirección: https, dos puntos, dos barras, example punto com.

Qué debes ver: arriba, una línea con la palabra HTTP, y el número 200.

El 200 significa: todo salió bien, aquí está tu comida.

Debajo hay más datos de la respuesta: el tipo de contenido, la fecha, y qué programa respondió. Se llaman encabezados.

Ahora pide algo que no existe: la misma orden, pero con barra, no guion existe, al final.

Qué debes ver: el número 404. Significa: no encontré eso. Es como pedir un plato que no está en el menú.

Y hay un tercer número famoso: el 500. Significa que hubo un problema en la cocina del servidor.

Para recordarlo: los que empiezan con 2 son éxito, con 4 son errores tuyos, y con 5, errores del servidor.


## Cuarto paso: el cuerpo de la respuesta

Cuarto paso: la comida de verdad, que se llama el cuerpo de la respuesta.

Escribe curl, sin el guion i, y la misma dirección. Ahora sí aparece la respuesta completa.

Qué debes ver: muchas líneas de texto, con signos menor que y mayor que. Es el código de la página, y se llama HTML.

El HTML es la estructura: dice qué hay en la página, como los platos que hay en la mesa.

El navegador lee ese HTML, y lo convierte en lo que ves: títulos, textos y botones.

Después, el CSS pone el color y el diseño, y JavaScript le da acciones. De eso hablamos en los siguientes videos.

Hay otra forma de ver todo esto, dentro del navegador: pulsa la tecla F12. Se abren las herramientas para desarrolladores.

Busca la pestaña Red, o Network, y recarga la página con F5. Verás la lista de pedidos que hizo tu navegador, cada uno con su número.

Una sola página hace muchos pedidos: uno para el HTML, y otros para las imágenes y el diseño. Cada uno es un viaje del mesero.


## Quinto paso: páginas estáticas y dinámicas

Quinto paso: dos tipos de páginas.

Una página estática es comida que ya estaba hecha: el servidor solo la entrega, igual para todos.

Una página dinámica se prepara en el momento, con información que cambia, como tu nombre o tus cursos.

Esas páginas necesitan una cocina: un programa que piense. En nuestro proyecto, ese programa es Django.

Y necesitan una despensa para guardar la información: la base de datos.


## La base de datos

Una base de datos es como una hoja de cálculo, con tablas.

Por ejemplo, una tabla de cursos: cada columna es un dato, como el título o el precio, y cada fila es un curso.

Y una tabla de usuarios, con nombre y correo. Las tablas se pueden relacionar: un usuario compra un curso.

El programa de base de datos que usaremos se llama PostgreSQL. Lo instalamos en el video trece.


## El recorrido completo

Ahora, todo junto: el recorrido de una página de nuestra plataforma.

Una persona abre la lista de cursos. Son seis pasos, y suceden en una fracción de segundo.

Uno: el navegador pide la dirección. Dos: el servidor web le pasa el pedido a Django.

Tres: Django mira su lista de direcciones, y encuentra cuál coincide.

Cuatro: la función que atiende esa dirección, que se llama vista, hace el trabajo.

Cinco: la vista le pide los cursos a la base de datos.

Y seis: una plantilla arma el HTML con esos cursos, y Django lo devuelve como respuesta. El navegador lo muestra.

Direcciones, vista, datos y plantilla. Esas cuatro piezas son las que aprenderás en el proyecto.


## En tu computadora y en internet

Una cosa más: dónde ocurre todo esto.

Durante el curso, el navegador y el servidor estarán en tu propia computadora. Por eso se llama trabajar en local.

La dirección será cursosia punto test, un nombre que apunta a tu propia máquina. Nadie más puede verla.

Cuando terminemos, publicamos la plataforma en un servidor en internet. El recorrido será el mismo: solo cambia dónde vive la cocina.


## Si algo sale mal

Si algo sale mal, respira. Estos comandos solo preguntan: no pueden romper nada.

Si dice que no reconoce el comando ping o curl, revisa cómo lo escribiste.

Si dice Could not resolve host, no encontró el servidor: revisa tu internet, y cómo escribiste la dirección.

Si el ping no responde, no te preocupes: algunos servidores no contestan al ping, pero el curl sí funciona.

Si algo no se arregla, copia el mensaje exacto del error y compártelo en los comentarios.


## Tu práctica

Resumen: hoy viste el recorrido de una página, del navegador a la base de datos, y de vuelta.

Los comandos de hoy: ping y curl.

Tu práctica, paso uno: abre cualquier página, y señala su protocolo, su dominio y su ruta.

Paso dos: con ping, encuentra la dirección IP de un sitio.

Paso tres: con curl guion i, mira el número 200 de una página que existe.

Paso cuatro: pide una ruta que no existe, y mira el 404.

Y paso cinco: dibuja en una hoja el recorrido, con el restaurante: cliente, mesero, cocina y despensa.

Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.

En el siguiente video: HTML y CSS, leídos con ayuda de Claude.

