import json,glob,re
P=glob.glob("/home/osito/Vídeos/VIRAL-1-CLIC/CODE ART/proyectos/*curso-code-11-*")[0]+"/guion.json"
g=json.load(open(P)); F=[]
def f(t,c,**k): F.append((t,c,k))
# 1
f("Si Python te da miedo, este video es para ti.","miedo",capitulo="Para quién es este video",hook=True,golpe="contraste")
f("Hoy vas a escribir y ejecutar un programa de verdad, de siete líneas, sin haber programado nunca.","programa",hook=True,golpe="dato")
f("Vas a entender tres ideas: variable, función y archivo. Y cuando te trabes, Claude te lo explica.","variable",hook=True)
f("Los comandos y el código están en un archivo de texto, debajo del video.","archivo")
# 2
f("Python es el lenguaje en el que está hecha nuestra cocina, Django. Por eso conviene conocerlo un poco.","cocina",capitulo="Qué vamos a ver",golpe="contraste")
f("Una variable es una caja con una etiqueta: en la etiqueta va el nombre, y dentro, un dato.","caja",golpe="dato")
f("Una función es una receta: le das ingredientes, sigue unos pasos, y te devuelve un resultado.","receta",golpe="opinion")
f("Y un archivo es la hoja donde escribes la receta. Los de Python terminan en punto p y.","hoja",golpe="dato")
f("Y un programa es una lista de instrucciones que la computadora sigue de arriba hacia abajo, una línea a la vez.","instrucciones",golpe="opinion")
f("No te preocupes por memorizar las palabras: las vas a ver muchas veces en los próximos videos, hasta que te resulten familiares.","preocupes")
# 3
f("Necesitas tres cosas.","tres",capitulo="Lo que necesitas")
f("Uno: Python. Casi todas las computadoras con Linux ya lo traen. Lo comprobamos ahora mismo.","traen")
f("Dos: VS Code y la terminal, como en los videos anteriores.","terminal",golpe="opinion")
f("Y tres: unos veinte minutos. Y puedes pedirle ayuda a Claude cuando quieras.","veinte",golpe="dato")
f("Django seis necesita Python tres punto doce o más: por eso miramos el número de la versión.","necesita",golpe="dato")
# 4
f("Primer paso: comprobar que Python está instalado.","comprobar",capitulo="Primer paso: comprobar Python",golpe="contraste")
f("Escribe: python3, un espacio, dos guiones seguidos, y la palabra version. Pulsa Enter.","guiones",golpe="dato")
f("Qué debes ver: la palabra Python y un número, como tres punto trece. Si empieza por tres punto doce o más, vas bien.","número",golpe="opinion")
f("En Linux y en Mac se escribe python3. En Windows, se escribe py. Si no aparece nada, lo preparamos en el video doce.","Windows")
f("Una trampa de novato: si escribes solo python, sin el tres, Debian dice que no encuentra la orden. Es normal: usa python3.","trampa",golpe="dato")
# 5
f("Segundo paso: tu primer programa.","primer",capitulo="Segundo paso: tu primer programa",golpe="contraste")
f("En la terminal, escribe: mkdir, un espacio, mi guion python. Entra con cd, y abre el editor con code, un espacio, y un punto.","mkdir",golpe="dato")
f("Crea un archivo nuevo, llámalo hola punto p y, y escribe una sola línea: print, paréntesis, comillas, Hola, mundo, comillas, paréntesis.","línea",golpe="opinion")
f("print significa mostrar en pantalla. Lo que va entre comillas es texto. Guarda con Control S.","mostrar",golpe="dato")
f("Ahora ejecútalo: en la terminal, python3, un espacio, hola punto p y.","ejecútalo")
f("Qué debes ver: Hola, mundo. Acabas de ejecutar tu primer programa.","Acabas",golpe="opinion")
f("Python leyó tu archivo de arriba hacia abajo, y hizo lo que decía cada línea. Así funcionan todos los programas.","arriba",golpe="dato")
# 6
f("Tercer paso: las variables.","variables",capitulo="Tercer paso: las variables",golpe="contraste")
f("Crea otro archivo, cursos punto p y. Escribe: nombre, igual, comillas, Ana, comillas.","cursos",golpe="dato")
f("Eso crea una caja llamada nombre, y guarda dentro la palabra Ana. Las comillas dicen que es texto.","comillas",golpe="opinion")
f("En la línea siguiente escribe: cursos, igual, tres. Sin comillas, porque es un número.","siguiente",golpe="dato")
f("Los textos llevan comillas. Los números, no. Esa es la diferencia más importante.","diferencia",golpe="opinion")
f("Puedes cambiar lo que hay en la caja: si escribes nombre igual Luis, ahora la caja guarda Luis.","Luis",golpe="dato")
f("Y para ver lo que hay dentro, usas print con el nombre de la caja entre paréntesis. Pruébalo.","dentro",golpe="opinion")
f("Los nombres de las cajas van sin espacios y sin tildes. Por ejemplo: nombre, o cursos.","espacios")
# 7
f("Cuarto paso: la función.","función",capitulo="Cuarto paso: la función",golpe="contraste")
f("Escribe: def, un espacio, saludar, y entre paréntesis: persona, coma, cantidad. Y dos puntos al final.","def",golpe="dato")
f("Esa línea crea la receta y le pone nombre: saludar. Persona y cantidad son los ingredientes que necesita.","ingredientes",golpe="opinion")
f("Para no equivocarte al teclear, copia el código completo del archivo de texto, y pégalo.","copia")
f("Fíjate en la línea de abajo: empieza con cuatro espacios. En Python, esos espacios dicen: esta línea pertenece a la receta. Se llama sangría.","sangría",golpe="dato")
f("Y return significa devuelve: es lo que la receta te entrega al final.","return",golpe="opinion")
f("La última línea pone todo en marcha: print, y dentro, saludar, con el nombre y los cursos.","marcha")
f("Ejecútalo: python3, un espacio, cursos punto p y. Qué debes ver: Hola, Ana. Tienes 3 cursos.","Tienes",golpe="dato")
f("Cambia Ana por tu nombre, guarda, y ejecútalo otra vez. La receta es la misma, pero el resultado cambia.","nombre",golpe="opinion")
f("Y lo mejor de una receta es que la puedes usar muchas veces, con otros ingredientes, sin escribirla otra vez.","muchas",golpe="dato")
f("Una cosa útil más: las líneas que empiezan con el signo numeral son comentarios. Python las ignora: sirven para dejarte notas.","numeral",golpe="opinion")
# 8
f("Quinto paso: leer un archivo.","leer",capitulo="Quinto paso: leer un archivo",golpe="contraste")
f("Un programa también puede leer otro archivo. Crea uno de texto, llamado lista punto t x t, con tres líneas: tres nombres de cursos.","lista",golpe="dato")
f("Y un programa nuevo, leer punto p y, que abre ese archivo, lo muestra, y lo cierra. Copia su código del archivo de texto.","cierra",golpe="opinion")
f("Ejecútalo. Qué debes ver: las tres líneas de tu lista, tal como las escribiste.","tal",golpe="dato")
f("Importante: el archivo de texto y el programa tienen que estar en la misma carpeta, para que Python lo encuentre.","misma",golpe="opinion")
f("Esto es lo que hace Django todo el tiempo: leer archivos, como las plantillas del video diez, y mostrarlos.","plantillas",golpe="opinion")
# 9
f("Sexto paso: leerlo con Claude.","Claude",capitulo="Sexto paso: leerlo con Claude",golpe="contraste")
f("Abre Claude en tu carpeta: claude, un espacio, dos guiones seguidos, permission, guion, mode, un espacio, manual.","manual",golpe="dato")
f("Escribe: Explícame el archivo cursos punto p y línea por línea, con palabras muy sencillas. No cambies nada.","Explícame",golpe="opinion")
f("Qué debes ver: Claude explica cada línea con comparaciones, como una cajita para la variable, y una receta para la función.","comparaciones",golpe="dato")
f("Y si no entiendes un error, pégaselo a Claude y pregúntale qué significa. Es el mejor momento para usarlo.","pégaselo",golpe="opinion")
f("También puedes pedirle a Claude que escriba una función nueva. Pero léela primero, y entiéndela, antes de ejecutarla.","escriba",golpe="dato")
# 10
f("Los errores no son fracasos: son mensajes. Python te dice qué pasó, y en qué línea.","mensajes",capitulo="Leer los errores",golpe="contraste")
f("Un error puede dar miedo la primera vez, porque sale en inglés y largo. Pero casi siempre es algo muy pequeño: una comilla, un espacio.","pequeño",golpe="opinion")
f("Lee siempre la última línea del mensaje: ahí está el nombre del error y lo que falló.","última",golpe="dato")
f("Si olvidas la sangría, dice IndentationError: esperaba un bloque con sangría. Deja cuatro espacios, y listo.","IndentationError",golpe="opinion")
f("Si escribes un nombre que no existe, dice NameError: ese nombre no está definido. Revisa cómo lo escribiste.","NameError",golpe="dato")
f("Si olvidas cerrar las comillas, dice SyntaxError: texto sin cerrar. Cierra las comillas.","SyntaxError",golpe="opinion")
f("Y si pides un archivo que no existe, dice FileNotFoundError: no encuentra el archivo. Revisa el nombre y la carpeta.","FileNotFoundError",golpe="dato")
# 11
f("Una cosa más: para qué sirve esto en nuestro proyecto.","sirve",capitulo="Para qué sirve en el proyecto")
f("Django está escrito en Python. La vista del video nueve, la que prepara la lista de cursos, es una función, como saludar.","vista",golpe="dato")
f("No tienes que memorizar nada: con leer una función y preguntarle a Claude, ya puedes seguir el proyecto.","memorizar",golpe="opinion")
# 12
f("Si algo sale mal, respira. Un error solo es un mensaje: no rompe tu computadora.","respira",capitulo="Si algo sale mal")
f("Si dice que no encuentra la orden python, escribe python3, con el tres.","encuentra",golpe="dato")
f("Si cambiaste algo y ya no funciona, vuelve a copiar el código del archivo de texto: siempre está ahí.","vuelve",golpe="opinion")
f("Si dice IndentationError, revisa que la línea de la función empiece con cuatro espacios.","cuatro",golpe="opinion")
f("Si algo no se arregla, copia el mensaje exacto y compártelo en los comentarios.","comentarios")
# 13
f("Resumen: una variable es una caja, una función es una receta, un archivo es una hoja, y Claude te explica lo que no entiendas.","Resumen",capitulo="Tu práctica",golpe="dato")
f("Tu práctica, paso uno: comprueba tu versión de Python.","uno",golpe="opinion")
f("Paso dos: crea hola punto p y, y ejecútalo.","dos")
f("Paso tres: crea cursos punto p y, con la variable y la función, y cámbiale el nombre.","tres",golpe="dato")
f("Paso cuatro: pídele a Claude que te lo explique línea por línea.","cuatro")
f("Y paso cinco: provoca un error a propósito, como olvidar la sangría, y léelo.","cinco",golpe="opinion")
f("Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.","exacto")
f("Recuerda: no hace falta que te salga a la primera. Repetir el ejercicio es parte de aprender.","Recuerda",golpe="dato")
f("En el siguiente video: preparar tu computadora para el proyecto, con entornos virtuales.","siguiente",golpe="opinion")

sub=[("Python","Páiton"),("python3","páiton tres"),("python","páiton"),("print","print"),("return","ritérn"),("def","def"),("py","pe i"),("VS Code","ve ese cod"),("mkdir","em ka dir"),("cd","ce de"),("code","cod"),("claude","clod"),("Claude","Clod"),("permission","pérmishon"),("mode","mod"),("IndentationError","indentéishon érror"),("NameError","néim érror"),("SyntaxError","síntax érror"),("FileNotFoundError","fáil not fáund érror"),("txt","te equis te"),("Django","Yango"),("HTML","a che te eme ele"),("Debian","Débian"),("Windows","Güindous"),("Linux","Línux"),("Mac","Mac"),("version","versión")]
out=[]
for t,c,k in F:
    assert c.lower() in t.lower(),(c,t)
    d=t
    for a,b in sub: d=re.sub(r'(?<![A-Za-zÁÉÍÓÚáéíóúñÑ0-9])'+re.escape(a)+r'(?![A-Za-zÁÉÍÓÚáéíóúñÑ0-9])',b,d)
    x={"texto":t,"clave":c}
    if d!=t: x["dicho"]=d
    x.update(k); out.append(x)
g["frases"]=out; g["titulo"]="Python sin miedo: variables, funciones y archivos"
json.dump(g,open(P,"w"),ensure_ascii=False,indent=2)
w=sum(len(t.split()) for t,_,_ in F); print(len(F),"frases",w,"palabras",round(w/160,1),"min a 160 pal/min")
with open(P.replace("guion.json","guion-lectura.md"),"w") as fh:
    fh.write("# Video 11: Python sin miedo: variables, funciones y archivos (para principiante absoluto): guion para leer\n\n")
    for t,c,k in F:
        if k.get("capitulo"): fh.write(f"\n## {k['capitulo']}\n\n")
        fh.write(t+"\n\n")
