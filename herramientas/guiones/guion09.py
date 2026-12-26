import json,glob,re
P=glob.glob("/home/osito/Vídeos/VIRAL-1-CLIC/CODE ART/proyectos/*curso-code-09-*")[0]+"/guion.json"
g=json.load(open(P)); F=[]
def f(t,c,**k): F.append((t,c,k))
# 1
f("Si nunca entendiste qué pasa cuando abres una página web, este video es para ti.","entendiste",capitulo="Para quién es este video",hook=True,golpe="contraste")
f("Hoy sigues el recorrido completo: desde tu clic en el navegador, hasta la información guardada en una base de datos.","recorrido",hook=True)
f("No necesitas saber programar. Solo necesitas imaginar un restaurante, y escribir unos comandos muy simples.","restaurante",hook=True,golpe="dato")
f("Este es el primer video del proyecto: construir una plataforma de cursos en línea con Django 6. Todo lo que hagamos parte de lo de hoy.","proyecto",golpe="opinion")
f("Los comandos están en un archivo de texto, debajo del video.","archivo")
# 2
f("Primero, una idea sencilla: una página web es como pedir comida en un restaurante.","restaurante",capitulo="Qué vamos a ver",golpe="contraste")
f("Tú eres el cliente. Tu navegador es el que hace el pedido.","cliente",golpe="dato")
f("El servidor web es el mesero: recibe tu pedido, y lo lleva a la cocina.","mesero")
f("La cocina es Django, el programa que prepara la página.","cocina",golpe="opinion")
f("Y la base de datos es la despensa: ahí se guardan los ingredientes, es decir, la información.","despensa",golpe="dato")
f("Cuando la comida está lista, el mesero la trae a tu mesa. Esa es la página que ves.","mesa",golpe="opinion")
# 3
f("Necesitas tres cosas.","tres",capitulo="Lo que necesitas")
f("Uno: tu navegador, el que ya usas todos los días.","navegador")
f("Dos: la terminal, como en los videos anteriores, y conexión a internet.","terminal",golpe="opinion")
f("Y tres: unos diez minutos. Hoy solo miramos y preguntamos: no cambiamos nada de tu computadora.","miramos",golpe="dato")
f("En Mac y en Windows, casi todo es igual. Las diferencias están en el archivo de texto.","Mac")
# 4
f("Primer paso: la dirección. Todo empieza cuando escribes una dirección en el navegador.","dirección",capitulo="Primer paso: la dirección",golpe="opinion")
f("Se llama URL. Por ejemplo: https, dos puntos, dos barras, example punto com.","URL",golpe="dato")
f("Tiene partes, como la dirección de una casa. La primera, https, dice cómo te comunicas, y la ese significa que va protegido.","partes")
f("La segunda, example punto com, es el dominio: el nombre del lugar, como el nombre de la ciudad.","dominio",golpe="opinion")
f("Y la tercera es la ruta: lo que pides dentro del lugar, como el número de la casa. Si no hay ruta, pides la entrada principal.","ruta",golpe="dato")
f("En nuestra plataforma, la dirección de la lista de cursos será algo como cursosia punto test, barra, cursos.","cursos",golpe="opinion")
# 5
f("Segundo paso: encontrar dónde vive el servidor.","encontrar",capitulo="Segundo paso: encontrar el servidor",golpe="contraste")
f("Tu navegador no entiende nombres, solo números. Ese número se llama dirección IP.","números",golpe="dato")
f("Para saber el número de un nombre, pregunta al DNS, que es como una agenda de direcciones de sitios web.","agenda",golpe="opinion")
f("Compruébalo tú: escribe ping, un espacio, guion c, un espacio, uno, un espacio, y example punto com. Pulsa Enter.","ping")
f("Qué debes ver: una línea con el nombre, y entre paréntesis, un número: la dirección IP del servidor.","paréntesis",golpe="dato")
f("Ese número puede cambiar de un día a otro, y de un sitio a otro. No importa: lo importante es que apareció.","importa")
# 6
f("Tercer paso: el pedido y la respuesta. Ya sabes dónde está el mesero: ahora le haces el pedido.","pedido",capitulo="Tercer paso: el pedido y la respuesta",golpe="contraste")
f("Tu navegador envía un pedido con una ruta y un método. Si solo quieres mirar una página, el método se llama GET, que significa: dame.","método",golpe="dato")
f("Para verlo sin navegador, escribe: curl, un espacio, guion i mayúscula, un espacio, y la dirección: https, dos puntos, dos barras, example punto com.","curl",golpe="opinion")
f("Qué debes ver: arriba, una línea con la palabra HTTP, y el número 200.","número",golpe="dato")
f("El 200 significa: todo salió bien, aquí está tu comida.","comida")
f("Debajo hay más datos de la respuesta: el tipo de contenido, la fecha, y qué programa respondió. Se llaman encabezados.","encabezados",golpe="opinion")
f("Ahora pide algo que no existe: la misma orden, pero con barra, no guion existe, al final.","existe",golpe="contraste")
f("Qué debes ver: el número 404. Significa: no encontré eso. Es como pedir un plato que no está en el menú.","menú",golpe="dato")
f("Y hay un tercer número famoso: el 500. Significa que hubo un problema en la cocina del servidor.","problema",golpe="opinion")
f("Para recordarlo: los que empiezan con 2 son éxito, con 4 son errores tuyos, y con 5, errores del servidor.","errores",golpe="dato")
# 7
f("Cuarto paso: la comida de verdad, que se llama el cuerpo de la respuesta.","cuerpo",capitulo="Cuarto paso: el cuerpo de la respuesta",golpe="contraste")
f("Escribe curl, sin el guion i, y la misma dirección. Ahora sí aparece la respuesta completa.","completa",golpe="dato")
f("Qué debes ver: muchas líneas de texto, con signos menor que y mayor que. Es el código de la página, y se llama HTML.","HTML",golpe="opinion")
f("El HTML es la estructura: dice qué hay en la página, como los platos que hay en la mesa.","estructura")
f("El navegador lee ese HTML, y lo convierte en lo que ves: títulos, textos y botones.","convierte",golpe="dato")
f("Después, el CSS pone el color y el diseño, y JavaScript le da acciones. De eso hablamos en los siguientes videos.","diseño",golpe="opinion")
f("Hay otra forma de ver todo esto, dentro del navegador: pulsa la tecla F12. Se abren las herramientas para desarrolladores.","F12",golpe="dato")
f("Busca la pestaña Red, o Network, y recarga la página con F5. Verás la lista de pedidos que hizo tu navegador, cada uno con su número.","Network")
f("Una sola página hace muchos pedidos: uno para el HTML, y otros para las imágenes y el diseño. Cada uno es un viaje del mesero.","imágenes",golpe="opinion")
# 8
f("Quinto paso: dos tipos de páginas.","tipos",capitulo="Quinto paso: páginas estáticas y dinámicas",golpe="contraste")
f("Una página estática es comida que ya estaba hecha: el servidor solo la entrega, igual para todos.","estática",golpe="dato")
f("Una página dinámica se prepara en el momento, con información que cambia, como tu nombre o tus cursos.","dinámica",golpe="opinion")
f("Esas páginas necesitan una cocina: un programa que piense. En nuestro proyecto, ese programa es Django.","piense",golpe="dato")
f("Y necesitan una despensa para guardar la información: la base de datos.","despensa")
# 9
f("Una base de datos es como una hoja de cálculo, con tablas.","hoja",capitulo="La base de datos",golpe="opinion")
f("Por ejemplo, una tabla de cursos: cada columna es un dato, como el título o el precio, y cada fila es un curso.","columna",golpe="dato")
f("Y una tabla de usuarios, con nombre y correo. Las tablas se pueden relacionar: un usuario compra un curso.","relacionar")
f("El programa de base de datos que usaremos se llama PostgreSQL. Lo instalamos en el video trece.","PostgreSQL",golpe="opinion")
# 10
f("Ahora, todo junto: el recorrido de una página de nuestra plataforma.","junto",capitulo="El recorrido completo",golpe="contraste")
f("Una persona abre la lista de cursos. Son seis pasos, y suceden en una fracción de segundo.","seis",golpe="dato")
f("Uno: el navegador pide la dirección. Dos: el servidor web le pasa el pedido a Django.","servidor")
f("Tres: Django mira su lista de direcciones, y encuentra cuál coincide.","lista",golpe="opinion")
f("Cuatro: la función que atiende esa dirección, que se llama vista, hace el trabajo.","vista",golpe="dato")
f("Cinco: la vista le pide los cursos a la base de datos.","pide")
f("Y seis: una plantilla arma el HTML con esos cursos, y Django lo devuelve como respuesta. El navegador lo muestra.","plantilla",golpe="opinion")
f("Direcciones, vista, datos y plantilla. Esas cuatro piezas son las que aprenderás en el proyecto.","cuatro",golpe="dato")
# 11
f("Una cosa más: dónde ocurre todo esto.","dónde",capitulo="En tu computadora y en internet")
f("Durante el curso, el navegador y el servidor estarán en tu propia computadora. Por eso se llama trabajar en local.","local",golpe="dato")
f("La dirección será cursosia punto test, un nombre que apunta a tu propia máquina. Nadie más puede verla.","máquina",golpe="opinion")
f("Cuando terminemos, publicamos la plataforma en un servidor en internet. El recorrido será el mismo: solo cambia dónde vive la cocina.","publicamos",golpe="dato")
# 12
f("Si algo sale mal, respira. Estos comandos solo preguntan: no pueden romper nada.","respira",capitulo="Si algo sale mal")
f("Si dice que no reconoce el comando ping o curl, revisa cómo lo escribiste.","reconoce",golpe="dato")
f("Si dice Could not resolve host, no encontró el servidor: revisa tu internet, y cómo escribiste la dirección.","resolve",golpe="opinion")
f("Si el ping no responde, no te preocupes: algunos servidores no contestan al ping, pero el curl sí funciona.","contestan")
f("Si algo no se arregla, copia el mensaje exacto del error y compártelo en los comentarios.","comentarios")
# 13
f("Resumen: hoy viste el recorrido de una página, del navegador a la base de datos, y de vuelta.","Resumen",capitulo="Tu práctica",golpe="dato")
f("Los comandos de hoy: ping y curl.","Los")
f("Tu práctica, paso uno: abre cualquier página, y señala su protocolo, su dominio y su ruta.","uno",golpe="opinion")
f("Paso dos: con ping, encuentra la dirección IP de un sitio.","dos")
f("Paso tres: con curl guion i, mira el número 200 de una página que existe.","tres",golpe="dato")
f("Paso cuatro: pide una ruta que no existe, y mira el 404.","cuatro")
f("Y paso cinco: dibuja en una hoja el recorrido, con el restaurante: cliente, mesero, cocina y despensa.","cinco",golpe="opinion")
f("Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.","exacto")
f("En el siguiente video: HTML y CSS, leídos con ayuda de Claude.","siguiente",golpe="opinion")

sub=[("HTTPS","a che te te pe ese"),("https","a che te te pe ese"),("HTTP","a che te te pe"),("DNS","de ene ese"),("URL","u erre ele"),("IP","i pe"),("HTML","a che te eme ele"),("CSS","ce ese ese"),("JavaScript","Yava escript"),("curl","cerl"),("Curl","Cerl"),("Django","Yango"),("PostgreSQL","Postgres ese cu ele"),("GET","guet"),("example","ejámpol"),("cursosia","cursos i a"),("ping","ping"),("Mac","Mac"),("Windows","Güindous"),("Claude","Clod"),("txt","te equis te"),("Could not resolve host","cud not risolv jost"),("404","cuatrocientos cuatro"),("500","quinientos"),("200","doscientos")]
out=[]
for t,c,k in F:
    assert c.lower() in t.lower(),(c,t)
    d=t
    for a,b in sub: d=re.sub(r'(?<![A-Za-zÁÉÍÓÚáéíóúñÑ])'+re.escape(a)+r'(?![A-Za-zÁÉÍÓÚáéíóúñÑ])',b,d)
    x={"texto":t,"clave":c}
    if d!=t: x["dicho"]=d
    x.update(k); out.append(x)
g["frases"]=out; g["titulo"]="Cómo funciona una página web: navegador, servidor y base de datos"
json.dump(g,open(P,"w"),ensure_ascii=False,indent=2)
w=sum(len(t.split()) for t,_,_ in F); print(len(F),"frases",w,"palabras",round(w/160,1),"min a 160 pal/min")
with open(P.replace("guion.json","guion-lectura.md"),"w") as fh:
    fh.write("# Video 9: Cómo funciona una página web (para principiante absoluto): guion para leer\n\n")
    for t,c,k in F:
        if k.get("capitulo"): fh.write(f"\n## {k['capitulo']}\n\n")
        fh.write(t+"\n\n")
