import json,glob,re
P=glob.glob("/home/osito/Vídeos/VIRAL-1-CLIC/CODE ART/proyectos/*curso-code-12-*")[0]+"/guion.json"
g=json.load(open(P)); F=[]
def f(t,c,**k): F.append((t,c,k))
# 1
f("Si nunca preparaste tu computadora para programar, este video es para ti.","preparaste",capitulo="Para quién es este video",hook=True,golpe="contraste")
f("Hoy dejas lista la base de nuestro proyecto: Python, un entorno virtual, y Django 6 instalado.","entorno",hook=True,golpe="dato")
f("Y cuando termines, tendrás una carpeta de proyecto guardada con Git, lista para empezar a construir.","carpeta",hook=True)
f("Los comandos están en un archivo de texto, debajo del video.","archivo")
# 2
f("Imagina que cada proyecto es un taller.","taller",capitulo="Qué vamos a ver",golpe="contraste")
f("Un entorno virtual es la caja de herramientas de ese taller: solo tiene lo que ese proyecto necesita.","caja",golpe="dato")
f("Así, las herramientas de un proyecto no se mezclan con las de otro, ni con las de tu computadora.","mezclan",golpe="opinion")
f("Es como tener un cajón de herramientas para cada trabajo, en vez de una sola mesa llena de cosas revueltas.","cajón",golpe="dato")
f("Pip es la tienda donde consigues esas herramientas: le pides un nombre, y las descarga.","tienda",golpe="dato")
f("Y requirements punto t x t es la lista de compras: dice exactamente qué herramientas lleva la caja.","lista",golpe="opinion")
f("Con esa lista, cualquier persona puede armar la misma caja en otra computadora.","cualquier",golpe="dato")
# 3
f("Necesitas cuatro cosas.","cuatro",capitulo="Lo que necesitas")
f("Uno: Python tres punto doce o más, como en el video once.","Python")
f("Dos: Git, como en el video ocho.","Git",golpe="opinion")
f("Tres: conexión a internet, porque vamos a descargar Django.","internet",golpe="dato")
f("Y cuatro: unos quince minutos.","quince")
f("Si te falta alguno, mira los videos anteriores: ahí los dejamos instalados.","anteriores")
# 4
f("Primer paso: la carpeta del proyecto.","carpeta",capitulo="Primer paso: la carpeta",golpe="contraste")
f("En la terminal, escribe: mkdir, un espacio, cursosia. Y luego: cd, un espacio, cursosia.","mkdir",golpe="dato")
f("Esa carpeta será la casa de todo lo que hagamos en el proyecto.","casa",golpe="opinion")
# 5
f("Segundo paso: por qué necesitamos un entorno virtual.","necesitamos",capitulo="Segundo paso: por qué un entorno virtual",golpe="contraste")
f("Si intentas instalar algo con pip directamente, en Debian te sale un error en inglés. Puedes probarlo: pip3, un espacio, install, un espacio, requests.","probarlo",golpe="dato")
f("Qué debes ver: externally managed environment, que significa: entorno administrado desde afuera.","administrado",golpe="opinion")
f("Debian está protegiendo los programas de tu sistema. Y te dice qué hacer: crear un entorno virtual.","protegiendo",golpe="dato")
f("No uses la opción que dice break system packages: puede romper tu computadora.","romper",golpe="opinion")
f("Por eso existe el entorno virtual: una zona segura donde instalas lo que quieras, sin tocar tu sistema.","zona",golpe="dato")
# 6
f("Tercer paso: crear el entorno virtual.","crear",capitulo="Tercer paso: crear y activar el entorno",golpe="contraste")
f("Escribe: python3, un espacio, guion m, un espacio, venv, un espacio, y punto venv.","venv",golpe="dato")
f("No aparece nada, y eso es normal. Pero ahora hay una carpeta nueva, escondida, llamada punto venv.","escondida",golpe="opinion")
f("Para verla, escribe: ls, un espacio, guion a.","ls")
f("Ahora hay que activarlo: source, un espacio, punto venv, barra, bin, barra, activate.","activarlo",golpe="dato")
f("Qué debes ver: al comienzo de la línea de la terminal, aparece punto venv entre paréntesis. Eso significa: la caja de herramientas está abierta.","paréntesis",golpe="opinion")
f("En Windows se activa con: punto venv, barra invertida, Scripts, barra invertida, activate. Está en el archivo de texto.","Windows")
f("Mientras el entorno esté activo, python y pip usan solo esa caja.","activo",golpe="dato")
f("Es como entrar al taller: mientras estés adentro, usas solo sus herramientas. Al salir, vuelves a tu computadora normal.","entrar",golpe="opinion")
f("Compruébalo: escribe which, un espacio, python. Verás que la ruta termina dentro de tu carpeta cursosia.","which",golpe="opinion")
# 7
f("Cuarto paso: instalar Django con pip.","instalar",capitulo="Cuarto paso: instalar Django",golpe="contraste")
f("Copia este comando del archivo de texto: pip install, y el nombre de Django, con la versión seis punto cero.","comando",golpe="dato")
f("Pip descarga Django y sus ayudantes, y los guarda solo en esta caja. Tarda unos segundos.","ayudantes",golpe="opinion")
f("Qué debes ver: la frase Successfully installed, que significa: instalado con éxito, y los nombres de las piezas.","Successfully",golpe="dato")
f("Para comprobarlo, escribe: python, un espacio, guion m, un espacio, django, un espacio, dos guiones seguidos, version.","comprobarlo")
f("Qué debes ver: seis punto cero, y un número más. Ese es Django, instalado.","seis",golpe="opinion")
f("Usamos esa versión seis punto cero para que todos veamos lo mismo en el curso, y no haya sorpresas.","sorpresas",golpe="dato")
# 8
f("Quinto paso: la lista de compras.","compras",capitulo="Quinto paso: la lista de compras",golpe="contraste")
f("Escribe: pip, un espacio, freeze, un espacio, el signo mayor que, un espacio, requirements punto t x t.","freeze",golpe="dato")
f("Eso guarda en un archivo la lista exacta de lo que instalaste, con sus versiones.","exacta",golpe="opinion")
f("Para verla, escribe: cat, un espacio, requirements punto t x t. Verás tres líneas: Django, y dos ayudantes.","cat",golpe="dato")
f("El doble signo igual significa: exactamente esta versión. Así, todos tendremos las mismas herramientas.","igual",golpe="opinion")
f("Cada vez que instales algo nuevo, repites este comando, y la lista se actualiza sola.","actualiza",golpe="dato")
# 9
f("Sexto paso: guardar el proyecto con Git.","guardar",capitulo="Sexto paso: guardar con Git",golpe="contraste")
f("Primero, la barrera: crea el archivo punto gitignore, con dos renglones: punto venv, y punto env.","barrera",golpe="dato")
f("El entorno virtual no se sube: pesa mucho, y cada computadora crea el suyo. Y el archivo punto env es donde irán los secretos.","pesa",golpe="opinion")
f("Ahora: git init, guion b, main. Después, git add, un punto. Y mira lo que hay con git status.","init",golpe="dato")
f("Qué debes ver: aparecen punto gitignore y requirements punto t x t, pero no la carpeta punto venv. Ahora sí: git commit, guion m, y un mensaje corto.","aparecen",golpe="opinion")
f("Si nunca usaste Git, repasa el video ocho: ahí explicamos qué es un commit y para qué sirve.","repasa")
# 10
f("Séptimo paso: la prueba de la lista de compras.","prueba",capitulo="Séptimo paso: armar el entorno otra vez",golpe="contraste")
f("Vamos a borrar el entorno, y a armarlo otra vez usando solo la lista. Para salir del entorno, escribe: deactivate.","deactivate",golpe="dato")
f("Ahora borra la carpeta: rm, un espacio, guion r f, un espacio, punto venv. Es un comando de borrar: úsalo solo con esta carpeta.","borrar",golpe="opinion")
f("Crea otro entorno, actívalo, y escribe: pip install, guion r, requirements punto t x t.","otro",golpe="dato")
f("Pip instala todo lo que dice la lista. Así, en cualquier computadora, tu proyecto se arma con unos pocos comandos.","pocos",golpe="opinion")
f("Si algo falla aquí, casi siempre es porque olvidaste activar el entorno nuevo.","olvidaste",golpe="dato")
f("Ahí está el secreto de trabajar en equipo, y de publicar un proyecto en un servidor.","secreto",golpe="dato")
# 11
f("Octavo paso: que Claude te lo explique.","Claude",capitulo="Octavo paso: leerlo con Claude",golpe="contraste")
f("Abre Claude en tu carpeta, y pídele: Explícame el archivo requirements punto t x t, con palabras muy sencillas. No cambies nada.","Explícame",golpe="dato")
f("Qué debes ver: Claude explica que es una lista de compras del proyecto, y qué hace cada pieza.","compras",golpe="opinion")
f("Un consejo: antes de abrir Claude en un proyecto, activa el entorno. Así, lo que Claude ejecute usará las herramientas correctas.","consejo",golpe="dato")
f("Y recuerda: Claude puede equivocarse. Compara lo que dice con lo que ves en la terminal.","equivocarse",golpe="opinion")
# 12
f("Una trampa muy común: el entorno se desactiva cuando cierras la terminal.","trampa",capitulo="La trampa más común",golpe="contraste")
f("Si abres una terminal nueva, el punto venv ya no aparece. Tienes que activarlo otra vez, dentro de la carpeta.","nueva",golpe="dato")
f("Si no lo activas, python no encuentra Django, y dice: No module named django.","module",golpe="opinion")
f("Es la causa número uno de errores en este tipo de proyectos. Antes de preocuparte, mira si ves el punto venv.","causa",golpe="dato")
# 13
f("Una cosa más: lo que hicimos hoy es el proyecto de verdad.","verdad",capitulo="Para qué sirve en el proyecto")
f("El proyecto del curso ya tiene esta misma base, guardada con una etiqueta de Git llamada video doce. Así puedes comparar con la tuya.","etiqueta",golpe="dato")
f("En el video dieciocho creamos el proyecto Django dentro de esta carpeta.","dieciocho",golpe="opinion")
f("Dentro de poco, esta carpeta tendrá un proyecto completo: páginas, cuentas, cursos y pagos.","completo",golpe="dato")
# 14
f("Si algo sale mal, respira. Nada de esto puede dañar tu computadora, porque todo vive dentro de la carpeta.","respira",capitulo="Si algo sale mal")
f("Si pip dice externally managed environment, te falta activar el entorno.","falta",golpe="dato")
f("Si dice que no encuentra pip o python, también: activa el entorno primero.","también",golpe="opinion")
f("Si el comando venv se queja, en Debian instala el paquete python3 venv, con apt y tu permiso de administrador.","queja",golpe="dato")
f("Si algo no se arregla, copia el mensaje exacto y compártelo en los comentarios.","comentarios")
# 15
f("Resumen: un entorno virtual es una caja de herramientas por proyecto, pip es la tienda, y requirements es la lista de compras.","Resumen",capitulo="Tu práctica",golpe="dato")
f("Tu práctica, paso uno: crea la carpeta cursosia y entra en ella.","uno",golpe="opinion")
f("Paso dos: crea el entorno virtual y actívalo.","dos")
f("Paso tres: instala Django con pip, y comprueba la versión.","tres",golpe="dato")
f("Paso cuatro: guarda la lista con pip freeze.","cuatro")
f("Paso cinco: crea el punto gitignore, y haz tu primer commit con Git.","cinco",golpe="opinion")
f("Y paso seis: borra el entorno, y vuelve a crearlo usando solo la lista.","seis",golpe="dato")
f("Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.","exacto")
f("Recuerda: no hace falta que te salga a la primera. Repetir el ejercicio es parte de aprender.","Recuerda",golpe="opinion")
f("En el siguiente video: instalar PostgreSQL, la despensa de nuestro proyecto.","siguiente",golpe="opinion")

sub=[("requirements","requáirments"),("Python","Páiton"),("python3","páiton tres"),("python","páiton"),("pip3","pip tres"),("pip","pip"),("venv","ve en ve"),("externally managed environment","extérnali mánayd enváironment"),("break system packages","brek sístem pákages"),("Successfully installed","sakcesfuli instolt"),("No module named django","no módiul néimd yango"),("freeze","frís"),("install","instol"),("source","sors"),("activate","áctivéit"),("deactivate","diáctivéit"),("which","güich"),("gitignore","guit ignor"),("Git","Guit"),("git","guit"),("commit","comit"),("init","ínit"),("add","ad"),("status","estatus"),("main","méin"),("rm","erre eme"),("ls","ele ese"),("cat","cat"),("mkdir","em ka dir"),("cd","ce de"),("claude","clod"),("Claude","Clod"),("Django","Yango"),("Debian","Débian"),("Windows","Güindous"),("Scripts","Escripts"),("apt","apt"),("txt","te equis te"),("version","versión"),("bin","bin"),("requests","requests"),("python3 venv","páiton tres ve en ve")]
out=[]
for t,c,k in F:
    assert c.lower() in t.lower(),(c,t)
    d=t
    for a,b in sub: d=re.sub(r'(?<![A-Za-zÁÉÍÓÚáéíóúñÑ0-9])'+re.escape(a)+r'(?![A-Za-zÁÉÍÓÚáéíóúñÑ0-9])',b,d)
    x={"texto":t,"clave":c}
    if d!=t: x["dicho"]=d
    x.update(k); out.append(x)
g["frases"]=out; g["titulo"]="Preparar tu computadora: Python, entornos virtuales y pip"
json.dump(g,open(P,"w"),ensure_ascii=False,indent=2)
w=sum(len(t.split()) for t,_,_ in F); print(len(F),"frases",w,"palabras",round(w/160,1),"min a 160 pal/min")
with open(P.replace("guion.json","guion-lectura.md"),"w") as fh:
    fh.write("# Video 12: Preparar tu computadora: Python, entornos virtuales y pip (para principiante absoluto): guion para leer\n\n")
    for t,c,k in F:
        if k.get("capitulo"): fh.write(f"\n## {k['capitulo']}\n\n")
        fh.write(t+"\n\n")
