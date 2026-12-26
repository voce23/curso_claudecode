import json,glob,re
P=glob.glob("/home/osito/Vídeos/VIRAL-1-CLIC/CODE ART/proyectos/*curso-code-13-*")[0]+"/guion.json"
g=json.load(open(P)); F=[]
def f(t,c,**k): F.append((t,c,k))
# 1
f("Si base de datos te suena a algo muy técnico, este video es para ti.","técnico",capitulo="Para quién es este video",hook=True,golpe="contraste")
f("Hoy instalas PostgreSQL, lo enciendes, y creas la base de datos de nuestro proyecto.","enciendes",hook=True,golpe="dato")
f("Y para terminar, haces que Python hable con ella, y te conteste.","conteste",hook=True)
f("Los comandos y el código están en un archivo de texto, debajo del video.","archivo")
# 2
f("Te acuerdas de la despensa del video nueve, donde se guardan los ingredientes de la página.","despensa",capitulo="Qué vamos a ver",golpe="contraste")
f("PostgreSQL es el encargado de esa despensa: guarda la información, y la entrega cuando se la piden.","encargado",golpe="dato")
f("Es un programa que tiene que estar encendido, como una tienda que tiene que estar abierta.","abierta",golpe="opinion")
f("Dentro de PostgreSQL crearemos nuestro propio estante: una base de datos llamada cursosia.","estante",golpe="dato")
f("Y una llave para abrirlo: un usuario, con su contraseña.","llave",golpe="opinion")
f("Piénsalo así: PostgreSQL es el edificio, tu base de datos es un departamento, y tu usuario tiene la llave de ese departamento.","edificio",golpe="opinion")
f("Esa contraseña es un secreto, así que no se escribe en cualquier archivo. Ya verás dónde va.","secreto",golpe="dato")
# 3
f("Necesitas cuatro cosas.","cuatro",capitulo="Lo que necesitas")
f("Uno: Debian, y tu contraseña de administrador, como en el video tres.","administrador")
f("Dos: la carpeta cursosia con su entorno virtual, del video doce.","entorno",golpe="opinion")
f("Tres: conexión a internet para descargar.","descargar",golpe="dato")
f("Y cuatro: unos veinte minutos.","veinte")
f("Si te falta algo de esto, mira los videos anteriores: ahí lo dejamos listo.","anteriores")
# 4
f("Primer paso: instalar PostgreSQL.","instalar",capitulo="Primer paso: instalar PostgreSQL",golpe="contraste")
f("Escribe: sudo, un espacio, apt, un espacio, install, un espacio, postgresql. Pulsa Enter.","apt",golpe="dato")
f("Te pide tu contraseña de administrador, y no se ve al escribirla. Es normal.","contraseña",golpe="opinion")
f("Apt te muestra lo que va a instalar, y te pregunta si quieres continuar. Escribe la letra s, y Enter.","continuar",golpe="dato")
f("Si PostgreSQL ya estaba instalado, apt te lo dirá, y no pasa nada. Pasa al siguiente paso.","estaba")
f("En Mac y en Windows se instala distinto. Los pasos están en el archivo de texto.","Mac")
# 5
f("Segundo paso: encender PostgreSQL.","encender",capitulo="Segundo paso: encenderlo",golpe="contraste")
f("Escribe: sudo, un espacio, systemctl, un espacio, start, un espacio, postgresql.","systemctl",golpe="dato")
f("Para comprobar que está encendido, escribe: pg guion lsclusters.","lsclusters",golpe="opinion")
f("Qué debes ver: una línea que dice main, el puerto cinco cuatro tres dos, y la palabra online. Online significa: encendido.","online",golpe="dato")
f("El puerto es como la puerta por donde se entra a PostgreSQL. El de siempre es el cinco cuatro tres dos.","puerto",golpe="opinion")
f("Una cosa importante: si apagas la computadora, PostgreSQL se apaga. Mientras trabajes en el proyecto, comprueba que esté encendido.","apagas",golpe="dato")
f("En Mac y en Windows, encenderlo es distinto. Cómo hacerlo también está en el archivo de texto.","distinto")
# 6
f("Tercer paso: entrar como administrador de la base.","entrar",capitulo="Tercer paso: entrar a PostgreSQL",golpe="contraste")
f("Escribe: sudo, un espacio, guion u, un espacio, postgres, un espacio, psql.","psql",golpe="dato")
f("Ese es el usuario administrador de PostgreSQL: puede hacer todo. Por eso lo usamos solo para crear tu usuario y tu base.","todo",golpe="opinion")
f("Qué debes ver: un nuevo prompt que dice postgres, signo de número. Estás dentro de PostgreSQL.","prompt",golpe="opinion")
f("Aquí se habla en SQL, el idioma de las bases de datos. Escribe: select, un espacio, version, paréntesis, punto y coma.","SQL",golpe="dato")
f("Verás la versión de PostgreSQL, por ejemplo, diecisiete. Para salir, escribe: barra invertida, q.","salir",golpe="opinion")
# 7
f("Cuarto paso: crear tu usuario y tu base de datos.","usuario",capitulo="Cuarto paso: tu usuario y tu base",golpe="contraste")
f("Escribe: sudo, un espacio, guion u, un espacio, postgres, un espacio, createuser, un espacio, guion guion pwprompt, un espacio, cursosia.","createuser",golpe="dato")
f("Te pide inventar una contraseña, dos veces. Escribe una tuya, y guárdala bien: no se verá al escribirla.","inventar",golpe="opinion")
f("Ahora la base: sudo, guion u, postgres, createdb, un espacio, guion guion owner igual cursosia, un espacio, cursosia.","createdb",golpe="dato")
f("Eso crea una base de datos llamada cursosia, y le dice que el dueño es tu usuario.","dueño",golpe="opinion")
f("Usamos el mismo nombre, cursosia, para el usuario y para la base: así es fácil recordarlos.","recordarlos",golpe="dato")
# 8
f("Quinto paso: probar tu llave.","probar",capitulo="Quinto paso: probar tu llave",golpe="contraste")
f("Escribe: psql, un espacio, guion h, un espacio, localhost, un espacio, guion U, un espacio, cursosia, un espacio, guion d, un espacio, cursosia.","localhost",golpe="dato")
f("Localhost es la dirección de tu propia computadora: la misma idea que cursosia punto test, del video nueve.","dirección",golpe="opinion")
f("Te pide la contraseña que inventaste. Escríbela, y Enter.","inventaste")
f("Qué debes ver: un prompt que dice cursosia, signo de mayor. Entraste con tu propio usuario, a tu propia base.","propio",golpe="opinion")
f("Para jugar un poco, crea una tabla de prueba. Está en el archivo de texto: copia, pega, y mira.","jugar",golpe="dato")
f("Una tabla es como una hoja de cálculo, ¿te acuerdas? Cada fila es un dato. Cuando termines, la borramos.","hoja",golpe="opinion")
f("Para salir, otra vez barra invertida, q.","otra")
# 9
f("Sexto paso: guardar los datos de conexión.","guardar",capitulo="Sexto paso: el archivo punto env",golpe="contraste")
f("En tu carpeta cursosia, crea el archivo punto env. Copia el modelo del archivo de texto, y pon tu contraseña.","modelo",golpe="dato")
f("Los nombres que pones ahí son los que Django leerá después: la base, el usuario, la contraseña, la dirección y el puerto.","nombres",golpe="opinion")
f("Este es el archivo de los secretos. Por eso lo pusimos en el punto gitignore, en el video doce: nunca se sube a Git.","pusimos",golpe="opinion")
f("Y fíjate en una trampa: Claude puede leer ese archivo sin pedirte permiso. Por eso, nunca le pegues tu contraseña, ni le pidas que lo abra.","leer",golpe="dato")
f("Acuérdate de la regla de denegar del video siete: ahí puedes prohibirle que lea el punto env.","denegar")
# 10
f("Séptimo paso: que Python hable con la base.","hable",capitulo="Séptimo paso: conectar desde Python",golpe="contraste")
f("Activa tu entorno virtual. Y escribe: pip install, y entre comillas: psycopg, corchete, binary, corchete.","psycopg",golpe="dato")
f("Si el comando pip no se encuentra, acuérdate de activar el entorno, como en el video doce.","acuérdate",golpe="dato")
f("Psycopg es el intérprete: el traductor entre Python y PostgreSQL.","intérprete",golpe="opinion")
f("Guarda la lista otra vez: pip freeze, mayor que, requirements punto t x t. Ahora incluye psycopg.","lista",golpe="dato")
f("Crea el archivo comprobar guion bd punto p y. Copia su código del archivo de texto: lee tu punto env, y se conecta.","comprobar",golpe="opinion")
f("Ejecútalo: python, un espacio, comprobar guion bd punto p y.","Ejecútalo")
f("Qué debes ver: tu usuario, el nombre de la base, y la versión de PostgreSQL. Si lo ves, tu proyecto ya tiene base de datos.","versión",golpe="dato")
# 11
f("Octavo paso: que Claude te lo explique.","Claude",capitulo="Octavo paso: leerlo con Claude",golpe="contraste")
f("Abre Claude en tu carpeta, y pídele: Explícame el archivo comprobar guion bd punto p y, con palabras muy sencillas. No cambies nada.","Explícame",golpe="dato")
f("Qué debes ver: Claude explica cómo el programa lee los datos del punto env, se conecta, y muestra tres cosas.","tres",golpe="opinion")
# 12
f("Los errores más comunes, y qué significan.","comunes",capitulo="Los errores más comunes",golpe="contraste")
f("Si dice conexión rehusada, PostgreSQL está apagado. Enciéndelo con el comando del segundo paso.","rehusada",golpe="dato")
f("Si dice la autentificación password falló, la contraseña no es la que inventaste. Revisa tu punto env.","falló",golpe="opinion")
f("Si dice no existe la base de datos, el nombre está mal escrito, o no creaste la base.","existe",golpe="dato")
f("Y si dice autentificación peer falló, o no existe el rol, entraste sin usar tu usuario. Usa el comando con guion h localhost.","peer",golpe="opinion")
f("Y un consejo: antes de preocuparte, mira primero si PostgreSQL está encendido. Casi siempre es eso.","primero",golpe="dato")
# 13
f("Una cosa más: para qué sirve todo esto en el proyecto.","sirve",capitulo="Para qué sirve en el proyecto")
f("Django usará exactamente estos datos para guardar usuarios, cursos y pagos. Lo conectamos en el video dieciocho.","Django",golpe="dato")
f("El proyecto del curso ya tiene esta base, con una etiqueta de Git llamada video trece. Sin contraseñas: solo el modelo.","trece",golpe="opinion")
# 14
f("Si algo sale mal, respira. Nada de esto puede dañar tu computadora, y puedes borrar la base y crearla de nuevo.","respira",capitulo="Si algo sale mal")
f("Si no te acuerdas de la contraseña, no pasa nada: se cambia con un comando, desde el usuario administrador.","acuerdas",golpe="dato")
f("Y si algo se pone muy raro, puedes borrar la base y crearla otra vez: por eso lo practicamos con datos de prueba.","raro",golpe="opinion")
f("Si algo no se arregla, copia el mensaje exacto, pero sin tu contraseña, y compártelo en los comentarios.","exacto",golpe="opinion")
# 15
f("Resumen: PostgreSQL es la despensa, la base cursosia es tu estante, el usuario es la llave, y el punto env guarda el secreto.","Resumen",capitulo="Tu práctica",golpe="dato")
f("Tu práctica, paso uno: instala y enciende PostgreSQL, y comprueba que diga online.","uno",golpe="opinion")
f("Paso dos: crea el usuario y la base cursosia.","dos")
f("Paso tres: entra con tu usuario, y crea una tabla de prueba.","tres",golpe="dato")
f("Paso cuatro: guarda los datos en el punto env.","cuatro")
f("Paso cinco: instala psycopg, y ejecuta comprobar guion bd.","cinco",golpe="opinion")
f("Y paso seis: pídele a Claude que te explique el programa.","seis",golpe="dato")
f("Si algo no funcionó, copia el mensaje exacto, sin tu contraseña, y compártelo en los comentarios.","exacto")
f("Recuerda: no hace falta que te salga a la primera. Repetir el ejercicio es parte de aprender.","Recuerda",golpe="opinion")
f("En el siguiente video: cómo funciona una sesión de Claude Code, y qué recuerda.","siguiente",golpe="dato")

sub=[("PostgreSQL","Postgres ese cu ele"),("Postgres","Postgres"),("postgres","postgres"),("psycopg","psicopg"),("Psycopg","Psicopg"),("psql","pe ese cu ele"),("SQL","ese cu ele"),("createuser","crit iúser"),("createdb","crit de be"),("pwprompt","pe dobleu pronpt"),("owner","óuner"),("systemctl","sistem ce te ele"),("lsclusters","ele ese clásters"),("pg","pe ge"),("apt","apt"),("sudo","sudo"),("install","instol"),("start","start"),("localhost","lócal jost"),("binary","bainari"),("pip","pip"),("freeze","frís"),("Python","Páiton"),("python","páiton"),("Debian","Débian"),("Django","Yango"),("Claude","Clod"),("claude","clod"),("Git","Guit"),("gitignore","guit ignor"),("select","sélect"),("version","versión"),("online","onlain"),("prompt","pronpt"),("txt","te equis te"),("Mac","Mac"),("Windows","Güindous"),("main","méin"),("env","env"),("bd","be de"),("py","pe i"),("code","cod")]
out=[]
for t,c,k in F:
    assert c.lower() in t.lower(),(c,t)
    d=t
    for a,b in sub: d=re.sub(r'(?<![A-Za-zÁÉÍÓÚáéíóúñÑ0-9])'+re.escape(a)+r'(?![A-Za-zÁÉÍÓÚáéíóúñÑ0-9])',b,d)
    x={"texto":t,"clave":c}
    if d!=t: x["dicho"]=d
    x.update(k); out.append(x)
g["frases"]=out; g["titulo"]="PostgreSQL en tu computadora: instalarlo, activarlo y crear tu primera base de datos"
json.dump(g,open(P,"w"),ensure_ascii=False,indent=2)
w=sum(len(t.split()) for t,_,_ in F); print(len(F),"frases",w,"palabras",round(w/160,1),"min a 160 pal/min")
with open(P.replace("guion.json","guion-lectura.md"),"w") as fh:
    fh.write("# Video 13: PostgreSQL en tu computadora (para principiante absoluto): guion para leer\n\n")
    for t,c,k in F:
        if k.get("capitulo"): fh.write(f"\n## {k['capitulo']}\n\n")
        fh.write(t+"\n\n")
