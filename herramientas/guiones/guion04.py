import json,glob,re
P=glob.glob("/home/osito/Vídeos/VIRAL-1-CLIC/CODE ART/proyectos/*curso-code-04-*")[0]+"/guion.json"
g=json.load(open(P)); F=[]
def f(t,c,**k): F.append((t,c,k))
# 1 Para quién es este video
f("Si la terminal todavía te da miedo, este video es para ti.","miedo",capitulo="Para quién es este video",hook=True,golpe="contraste")
f("Hoy aprendes a moverte por las carpetas de tu computadora, y a abrir tu primera carpeta en VS Code.","carpetas",hook=True)
f("No necesitas saber programar. Solo necesitas escribir unos pocos comandos, y mirar la pantalla.","comandos",hook=True,golpe="dato")
f("Si viste el video tres, ya tienes todo instalado. Hoy aprendes a usarlo.","instalado")
f("Los comandos están en un archivo de texto, debajo del video. Puedes copiarlos y pegarlos.","archivo",golpe="opinion")
# 2 Qué vamos a aprender
f("Tu computadora guarda todo en carpetas, y la terminal siempre está parada en una de ellas.","carpetas",capitulo="Qué vamos a aprender",golpe="dato")
f("Una carpeta es como una habitación de una casa. Dentro tiene cosas: otras carpetas, y archivos.","habitación")
f("La ruta es la dirección de esa habitación: te dice en qué parte de la casa está.","ruta",golpe="opinion")
f("Es como una persona que está dentro de una habitación: desde ahí ve lo que hay, y puede ir a otra.","habitación",golpe="contraste")
f("Con unos pocos comandos puedes preguntar dónde estás, mirar qué hay, entrar a otra habitación, y crear cosas nuevas.","preguntar")
f("¿Por qué importa? Porque Claude Code trabaja en la carpeta donde lo abres.","importa",golpe="dato")
f("Si lo abres en la carpeta correcta, ve tu proyecto. Si no, no ve nada de lo que quieres mostrarle.","correcta")
# 3 Lo que necesitas
f("Necesitas solo tres cosas.","tres",capitulo="Lo que necesitas")
f("Uno: tener lista la terminal. Ábrela con Control, Alt y T, como en el video tres.","Ábrela")
f("Dos: tener instalado Visual Studio Code, que abreviamos VS Code.","Dos")
f("Tres: la carpeta de pruebas que creamos, o cualquier carpeta nueva. Si no la tienes, hoy la creamos.","pruebas")
f("En Mac, los comandos de hoy son iguales. En Windows, con PowerShell, casi todos funcionan igual. En el archivo de texto están las diferencias.","Mac",golpe="dato")
# 4 ¿Dónde estoy?
f("Para saber dónde estás, escribe pe, doble ve, de: la palabra pwd. Y pulsa Enter.","pwd",capitulo="Primer comando: dónde estoy",golpe="opinion")
f("Pwd significa: dime en qué carpeta estoy.","carpeta")
f("La terminal responde con una línea que empieza con una barra, y tiene nombres separados por barras.","barras",golpe="dato")
f("Esa línea es la ruta, la dirección de la habitación donde estás. Por ejemplo: barra home, barra tu nombre, barra pruebas.","dirección")
f("En tu computadora los nombres serán distintos, y no importa. Lo importante es saber leerla: cada nombre es una carpeta dentro de la anterior.","leerla")
f("Cuando abres la terminal, empieza en tu carpeta personal, que es tu casa. El prompt la muestra con una raya ondulada.","personal",golpe="dato")
# 5 ¿Qué hay aquí?
f("Segundo comando: mirar qué hay en esa habitación.","mirar",capitulo="Segundo comando: qué hay aquí")
f("Escribe ele, ese: la palabra ls. Y pulsa Enter.","ls")
f("Ls muestra los nombres de las carpetas y los archivos que hay dentro de la carpeta donde estás.","nombres",golpe="dato")
f("Si la carpeta está vacía, no escribe nada. Eso no es un error: significa que no hay nada dentro.","vacía",golpe="contraste")
f("Pregunta primero dónde estás con pwd, y luego mira qué hay con ls. Son tus dos ojos en la terminal.","ojos",golpe="opinion")
# 6 Crear una carpeta
f("Tercer comando: crear una habitación nueva.","crear",capitulo="Tercer comando: crear una carpeta")
f("Escribe mkdir, un espacio, y la palabra proyecto. Pulsa Enter.","mkdir")
f("Mkdir significa: crear carpeta. No responde nada, pero la carpeta ya existe.","responde",golpe="dato")
f("Compruébalo con ls: ahora aparece la palabra proyecto.","Compruébalo")
f("Un consejo: para nombrar carpetas, usa minúsculas y no uses espacios. Así evitas errores.","consejo",golpe="opinion")
# 7 Entrar y salir
f("Cuarto comando: entrar y salir de las carpetas.","entrar",capitulo="Cuarto comando: entrar y salir")
f("Para entrar, escribe cd, un espacio, y el nombre de la carpeta: cd proyecto.","cd")
f("Cd significa: cambiar de carpeta. Es como abrir la puerta de una habitación y pasar.","puerta",golpe="dato")
f("Fíjate en el prompt: ahora termina con la palabra proyecto. Eso te dice dónde estás.","termina")
f("Para volver, escribe cd, un espacio, y dos puntos seguidos.","volver")
f("Los dos puntos seguidos significan: una carpeta hacia arriba, como subir un piso.","piso",golpe="dato")
f("Y hay un atajo: si escribes solo cd, sin nada más, vuelves directo a tu carpeta personal, a tu casa.","atajo",golpe="opinion")
f("Prueba: entra con cd proyecto, comprueba con pwd, sal con cd dos puntos, y vuelve a comprobar.","Prueba")
# 8 Crear un archivo
f("Quinto paso: crear un archivo dentro de una carpeta. Entra primero en proyecto.","archivo",capitulo="Quinto paso: crear un archivo")
f("Escribe touch, un espacio, y notas punto txt. Pulsa Enter.","touch")
f("Touch crea un archivo vacío. El punto txt al final significa que es un archivo de texto.","vacío",golpe="dato")
f("Mira con ls: aparece notas punto txt.","Mira")
f("Guardemos una frase. Escribe: eco, un espacio, hola desde la terminal entre comillas, un signo mayor que, y saludo punto txt.","frase")
f("El signo mayor que significa: guarda esto dentro de este archivo. No muestra nada, pero crea el archivo con la frase.","guarda",golpe="dato")
f("Para ver el contenido, escribe cat, un espacio, y saludo punto txt.","cat")
f("Cat muestra lo que hay dentro de un archivo. Aparece la frase: Hola desde la terminal.","muestra",golpe="opinion")
f("Acabas de crear un archivo y de leerlo, sin abrir ningún programa.","Acabas")
# 9 Trucos
f("Ahora, tres trucos que ahorran mucho tiempo.","trucos",capitulo="Tres trucos que ahorran tiempo")
f("Primer truco: la tecla Tab. Escribe cd pro, y pulsa Tab. La terminal completa la palabra por ti.","Tab",golpe="dato")
f("Si hay varias opciones, pulsa Tab dos veces y te las muestra. Escribir menos significa equivocarse menos.","opciones")
f("Segundo truco: la flecha hacia arriba. Trae los comandos que ya escribiste, uno por uno.","flecha",golpe="opinion")
f("Tercer truco: la palabra clear, que limpia la pantalla cuando está llena. No borra nada, solo la limpia.","clear")
# 10 Si algo sale mal
f("Si algo sale mal, respira. Casi siempre es una letra.","respira",capitulo="Si algo sale mal")
f("El error más común es este: no existe el fichero o el directorio.","común",golpe="dato")
f("Significa: esa carpeta o ese archivo no existe donde estás ahora.","existe")
f("Revisa tres cosas: que escribiste bien el nombre, que las mayúsculas y las minúsculas son iguales, y que estás en la carpeta correcta. Para eso están pwd y ls.","tres",golpe="opinion")
f("Si el nombre tiene espacios, la terminal se confunde. Por eso conviene no usarlos.","espacios")
f("Un aviso: existe un comando, rm, que borra para siempre. Hoy no lo usamos, y no lo escribas si no sabes qué borra.","borra",golpe="contraste")
# 11 Abrir la carpeta en VS Code
f("Ahora, la segunda parte: abrir tu carpeta en VS Code.","segunda",capitulo="Abrir la carpeta en VS Code")
f("Hay dos formas. La primera, desde la terminal. Entra en tu carpeta, por ejemplo, proyecto.","forma")
f("Escribe code, un espacio, y un punto. Pulsa Enter.","code")
f("El punto significa: esta carpeta, la carpeta donde estoy. Se abre VS Code con esa carpeta.","punto",golpe="dato")
f("La segunda forma: abre VS Code desde el menú de aplicaciones, y en el menú de arriba elige Archivo, y luego Abrir carpeta.","Archivo",golpe="dato")
f("Elige tu carpeta y pulsa Abrir.","Abrir",golpe="opinion")
f("La primera vez, VS Code te pregunta si confías en los autores de la carpeta. Es una medida de seguridad.","confías",golpe="dato")
f("Para tus propias carpetas, responde: sí, confío en los autores.","propias",golpe="opinion")
f("Para carpetas que bajas de internet y no conoces, es mejor abrirlas sin confiar, en modo restringido, hasta revisarlas.","restringido",golpe="contraste")
# 12 Conociendo VS Code
f("Conozcamos las partes de VS Code.","partes",capitulo="Conociendo VS Code")
f("A la izquierda está el Explorador: muestra las carpetas y los archivos de tu proyecto, igual que ls, pero con dibujos.","Explorador",golpe="dato")
f("En el centro está el editor: ahí se abren y se escriben los archivos.","editor")
f("Abajo puede aparecer el panel de la terminal. Y abajo del todo, una barra con información.","panel",golpe="dato")
f("Para crear un archivo desde el Explorador, pasa el ratón sobre el nombre de tu carpeta y pulsa el icono de Nuevo archivo.","Nuevo",golpe="opinion")
f("Escribe un nombre, por ejemplo hola punto txt, y pulsa Enter. Se abre en el editor.","hola")
f("Escribe algo, y guarda con Control y S.","guarda",golpe="dato")
f("Ahora abre la terminal de VS Code: en el menú de arriba, Terminal, y Nuevo terminal. O pulsa Control y la tecla de la comilla invertida.","Terminal",golpe="dato")
f("Esa tecla, la comilla invertida, está cerca de la tecla Enter o de la tecla Escape, según tu teclado. Con el menú no hay duda.","comilla")
f("Esa terminal ya está parada en la carpeta que abriste. Compruébalo con pwd.","parada",golpe="opinion")
f("Y con ls verás el archivo hola punto txt que acabas de crear con el Explorador.","verás",golpe="dato")
f("El Explorador y la terminal ven la misma carpeta, con dos formas distintas de mirarla.","misma")
# 13 Claude Code y la carpeta
f("Ahora la pieza clave: Claude Code y la carpeta.","pieza",capitulo="Claude Code y la carpeta",golpe="contraste")
f("Claude Code trabaja en la carpeta donde lo abres. Esa es toda la regla.","regla",golpe="dato")
f("Por eso la rutina de siempre tiene dos pasos: primero, entra en la carpeta de tu proyecto con cd. Segundo, escribe claude.","rutina")
f("Pruébalo en la terminal de VS Code: escribe claude, y pulsa Enter.","Pruébalo")
f("Verás la pantalla de Claude Code, con el nombre de tu carpeta. Esa conversación queda ligada a esa carpeta.","ligada",golpe="dato")
f("Todavía no vamos a pedirle nada: eso lo hacemos en el video cinco.","cinco")
f("Para salir, escribe barra, exit, y pulsa Enter. Volverás a tu terminal.","exit")
f("En el terminal no se hace clic: se usan el teclado y las flechas. Con Escape interrumpes a Claude si está trabajando.","clic",golpe="opinion")
# 14 Resumen y práctica
f("Resumen: hoy aprendiste a moverte por las carpetas con la terminal, y a abrir una carpeta en VS Code.","Resumen",capitulo="Tu práctica",golpe="dato")
f("Los comandos de hoy: pwd, ls, cd, mkdir, touch y cat.","Los")
f("Tu práctica, paso uno: crea una carpeta con mkdir, y entra en ella con cd.","uno")
f("Paso dos: crea un archivo con touch, y otro con eco y el signo mayor que. Mira con ls, y lee con cat.","dos")
f("Paso tres: abre la carpeta en VS Code con code y un punto.","tres",golpe="dato")
f("Paso cuatro: crea un archivo desde el Explorador, y compruébalo con ls en la terminal de VS Code.","cuatro")
f("Paso cinco: abre Claude Code en esa carpeta, mira que muestra su nombre, y sal con barra exit.","cinco",golpe="opinion")
f("Anota qué respondió cada comando. Si algo no funcionó, copia el mensaje de error y compártelo en los comentarios.","Anota")
f("En el siguiente video: tu primera sesión con Claude Code, hablando con él por primera vez.","siguiente",golpe="opinion")

sub=[("successfully installed","sakcesfuli instolt"),("Visual Studio Code","Visual Estudio Code"),("VS Code","ve ese cod"),("pwd","pe doble ve de"),("Pwd","Pe doble ve de"),("ls","ele ese"),("Ls","Ele ese"),("mkdir","em ka dir"),("Mkdir","Em ka dir"),("touch","tach"),("Touch","Tach"),("cat","cat"),("Cat","Cat"),("cd","ce de"),("Cd","Ce de"),("clear","clíar"),("code","cod"),("Code","Cod"),("rm","erre eme"),("exit","éxit"),("Tab","Tab"),("txt","te equis te"),("Claude","Clod"),("Debian","Débian"),("PowerShell","Pauer Shel"),("Mac","Mac"),("Windows","Güindous"),("home","jom")]
out=[]
for t,c,k in F:
    assert c.lower() in t.lower(),(c,t)
    d=t
    for a,b in sub: d=re.sub(r'(?<![A-Za-zÁÉÍÓÚáéíóúñÑ])'+re.escape(a)+r'(?![A-Za-zÁÉÍÓÚáéíóúñÑ])',b,d)
    x={"texto":t,"clave":c}
    if d!=t: x["dicho"]=d
    x.update(k); out.append(x)
g["frases"]=out; g["titulo"]="VS Code y la terminal a fondo: moverte por las carpetas"
json.dump(g,open(P,"w"),ensure_ascii=False,indent=2)
w=sum(len(t.split()) for t,_,_ in F); print(len(F),"frases",w,"palabras",round(w/160,1),"min a 160 pal/min")
with open(P.replace("guion.json","guion-lectura.md"),"w") as fh:
    fh.write("# Video 4: VS Code y la terminal a fondo (para principiante absoluto): guion para leer\n\n")
    for t,c,k in F:
        if k.get("capitulo"): fh.write(f"\n## {k['capitulo']}\n\n")
        fh.write(t+"\n\n")
