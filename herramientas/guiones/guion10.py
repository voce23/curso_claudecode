import json,glob,re
P=glob.glob("/home/osito/Vídeos/VIRAL-1-CLIC/CODE ART/proyectos/*curso-code-10-*")[0]+"/guion.json"
g=json.load(open(P)); F=[]
def f(t,c,**k): F.append((t,c,k))
# 1
f("Si el código web te parece otro idioma, este video es para ti.","idioma",capitulo="Para quién es este video",hook=True,golpe="contraste")
f("Hoy aprendes a leer ese código sin saber programar, con un ayudante que te lo explica línea por línea: Claude.","ayudante",hook=True)
f("Y hoy mismo cambias tú una página de verdad: el color de un título y un botón nuevo.","botón",hook=True,golpe="dato")
f("Puedes pausar y repetir cuando quieras. El código que vamos a usar está en un archivo de texto, debajo del video.","pausar")
# 2
f("Una página web es como una casa: esa es la idea.","casa",capitulo="Qué vamos a ver",golpe="contraste")
f("El HTML son las paredes y las habitaciones: la estructura. Dice qué hay: un título, un párrafo, un botón.","paredes",golpe="dato")
f("El CSS es la pintura y la decoración: el color de las paredes, el tamaño de las letras, dónde va cada cosa.","pintura",golpe="opinion")
f("Y JavaScript son las luces y las puertas que se mueven: las acciones.","luces")
f("Y Claude es como un traductor que te explica lo que dice cada línea, y que además puede hacer los cambios por ti.","traductor",golpe="dato")
# 3
f("Necesitas tres cosas.","tres",capitulo="Lo que necesitas")
f("Uno: Claude Code funcionando, como en el video cinco.","funcionando")
f("Dos: VS Code, el editor de los videos anteriores, para escribir y guardar el archivo.","editor",golpe="opinion")
f("Y tres: tu navegador, y unos quince minutos.","quince",golpe="dato")
f("Nada de esto cambia tu computadora: solo vamos a trabajar dentro de una carpeta nueva.","carpeta")
# 4
f("Primer paso: preparar tu carpeta y tu primera página.","preparar",capitulo="Primer paso: tu primera página",golpe="contraste")
f("En la terminal, escribe: mkdir, un espacio, mi guion pagina. Pulsa Enter. Así creas una carpeta.","carpeta",golpe="dato")
f("Ahora entra a ella: cd, un espacio, mi guion pagina. Y abre el editor ahí: code, un espacio, y un punto.","entra",golpe="opinion")
f("Qué debes ver: el editor, con la carpeta vacía a la izquierda.","vacía")
f("Crea un archivo nuevo y llámalo index punto html. Copia el código del archivo de texto, pégalo, y guarda con Control S.","index",golpe="dato")
f("Ese archivo es tu página. Es solo texto, igual que una nota.","texto",golpe="opinion")
# 5
f("Segundo paso: abrirla en el navegador.","abrirla",capitulo="Segundo paso: verla en el navegador",golpe="contraste")
f("Busca el archivo en tu carpeta de archivos y ábrelo con doble clic. Se abre con tu navegador, igual en Linux, Mac y Windows.","doble",golpe="dato")
f("Qué debes ver: una página con fondo color crema, un título grande color naranja que dice Hola, mundo, y un párrafo debajo.","crema",golpe="opinion")
f("Fíjate: arriba no dice una dirección de internet. Tu navegador está leyendo un archivo que está en tu propia computadora.","propia",golpe="dato")
# 6
f("Tercer paso: leer el HTML.","leer",capitulo="Tercer paso: el HTML, la estructura",golpe="contraste")
f("Mira el archivo. Verás cosas entre signos menor que y mayor que. Se llaman etiquetas.","etiquetas",golpe="dato")
f("Casi todas vienen en pareja: una que abre, y otra que cierra, con una barra. Como unos paréntesis.","pareja",golpe="opinion")
f("Algunas llevan un dato extra dentro, como lang igual a es, que avisa que la página está en español.","dato")
f("Por ejemplo, la etiqueta h uno es el título grande. Lo que está entre las dos etiquetas, Hola, mundo, es lo que se ve.","título",golpe="dato")
f("Y la etiqueta p es un párrafo, un bloque de texto normal.","párrafo")
f("Todo el archivo tiene dos partes. La cabeza, que en inglés es head, guarda cosas que no se ven, como el título de la pestaña.","cabeza",golpe="opinion")
f("Y el cuerpo, que en inglés es bodi, guarda lo que sí se ve en la página.","cuerpo",golpe="dato")
# 7
f("Cuarto paso: leer el CSS.","CSS",capitulo="Cuarto paso: el CSS, la pintura",golpe="contraste")
f("Arriba del archivo, dentro de la etiqueta estail, están las reglas de decoración.","reglas",golpe="dato")
f("Cada regla tiene tres partes. A quién se aplica, qué cosa cambia, y cómo.","tres",golpe="opinion")
f("Por ejemplo: h uno, y entre llaves, color, dos puntos, darkorange, punto y coma. Significa: a los títulos, ponles color naranja oscuro.","llaves",golpe="dato")
f("Los colores tienen nombre en inglés, como blue, que es azul, o green, que es verde. También hay códigos con numeral, que son colores más exactos.","azul")
f("Eso es todo: quién, qué cambia, y cómo. Casi todo el CSS se lee así.","Eso",golpe="opinion")
f("No tienes que entender todo a la vez. Lee de arriba hacia abajo, una regla a la vez, y deja que Claude te ayude con el resto.","arriba")
# 8
f("Quinto paso: que Claude te lo explique.","explique",capitulo="Quinto paso: leerlo con Claude",golpe="contraste")
f("En la terminal, dentro de tu carpeta, escribe: claude, un espacio, dos guiones seguidos, permission, guion, mode, un espacio, manual. Pulsa Enter.","manual",golpe="dato")
f("Claude puede leer tus archivos porque abriste la sesión dentro de esa carpeta, como te mostré en el video siete.","abriste")
f("Escribe esta petición: Explícame este archivo index punto html línea por línea, con palabras muy sencillas, como si no supiera programar. No cambies nada.","petición",golpe="opinion")
f("Qué debes ver: Claude lee el archivo, y te explica cada línea. Por ejemplo, que la primera línea le avisa al navegador que es una página web moderna.","línea",golpe="dato")
f("Y que la regla del título le pone color naranja oscuro. Es justo lo que acabas de aprender.","regla")
f("Si algo no se entiende, pregúntale de nuevo: ¿qué hace la línea siete? Puedes pedirle ejemplos o que lo explique más fácil.","pregúntale",golpe="opinion")
f("Un consejo: Claude puede equivocarse. Compara lo que dice con lo que ves en el navegador. Si coincide, vas bien.","equivocarse",golpe="dato")
# 9
f("Sexto paso: pedirle que cambie algo.","cambie",capitulo="Sexto paso: pedirle un cambio",golpe="contraste")
f("Ahora sí queremos cambiar la página. Escribe: Cambia el color del título a azul, y agrega un botón que diga Ver cursos debajo del párrafo. Después dime qué cambiaste.","azul",golpe="dato")
f("Claude te va a pedir permiso para modificar el archivo. Como en el video siete: lee el camino y el verbo, y si estás de acuerdo, elige sí.","permiso",golpe="opinion")
f("Qué debes ver: Claude te cuenta que cambió el color del título, y que agregó un botón con su propio estilo.","botón",golpe="dato")
f("Vuelve al navegador y pulsa F5 para recargar.","recargar")
f("Qué debes ver: el título ahora es azul, y debajo del párrafo hay un botón que dice Ver cursos.","azul")
f("Aún no hace nada al pulsarlo: para eso hacen falta las acciones. Más adelante lo veremos.","acciones",golpe="opinion")
# 10
f("Séptimo paso: cambiar algo tú.","tú",capitulo="Séptimo paso: cambiar algo tú mismo",golpe="contraste")
f("No necesitas a Claude para todo. En el editor, busca la palabra blue en la regla del título, y escribe green en su lugar.","green",golpe="dato")
f("Guarda con Control S, vuelve al navegador, y pulsa F5. Qué debes ver: el título ahora es verde.","verde",golpe="opinion")
f("Ya lo viste: es solo texto. Lo puedes cambiar tú, o pedírselo a Claude. Y si no te gusta, lo cambias otra vez.","otra",golpe="dato")
# 11
f("Una cosa más: para qué sirve todo esto en nuestro proyecto.","sirve",capitulo="Para qué sirve en el proyecto")
f("Las páginas de nuestra plataforma de cursos están hechas de HTML y CSS. Cuando Django las prepare, esas son las plantillas.","plantillas",golpe="dato")
f("No tienes que memorizar nada: puedes abrir cualquier plantilla, pedirle a Claude que la explique, y cambiarla con su ayuda.","memorizar",golpe="opinion")
f("Más adelante, el CSS irá en su propio archivo, para que todas las páginas compartan el mismo diseño.","propio")
# 12
f("Si algo sale mal, respira. Es solo un archivo de texto, y siempre puedes volver a pegar el código del archivo de texto.","respira",capitulo="Si algo sale mal")
f("Si no ves el cambio en el navegador, revisa dos cosas: que guardaste el archivo con Control S, y que pulsaste F5.","guardaste",golpe="dato")
f("Si la página se ve rara, o sin colores, probablemente falta cerrar una etiqueta, o una llave. Pídele a Claude: revisa este archivo y dime qué está mal.","rara",golpe="opinion")
f("Si no entiendes lo que Claude te pide permiso para hacer, no lo apruebes: pídele que te lo explique primero.","apruebes")
f("Si algo no se arregla, copia el mensaje exacto y compártelo en los comentarios del video.","comentarios")
# 13
f("Resumen: HTML es la estructura, CSS es el diseño, y Claude te explica y cambia el código con palabras sencillas.","Resumen",capitulo="Tu práctica",golpe="dato")
f("Tu práctica, paso uno: crea la carpeta, y el archivo index punto html, con el código del archivo de texto.","uno",golpe="opinion")
f("Paso dos: ábrelo en el navegador.","dos")
f("Paso tres: abre Claude, y pídele que te explique el archivo línea por línea.","tres",golpe="dato")
f("Paso cuatro: pídele que cambie el color del título, y que agregue un botón. Recarga con F5.","cuatro")
f("Y paso cinco: cambia tú un texto, guarda, y recarga.","cinco",golpe="opinion")
f("Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.","exacto")
f("En el siguiente video: Python sin miedo, el lenguaje de nuestra cocina.","siguiente",golpe="opinion")

sub=[("HTTPS","a che te te pe ese"),("https","a che te te pe ese"),("HTTP","a che te te pe"),("HTML","a che te eme ele"),("html","a che te eme ele"),("CSS","ce ese ese"),("JavaScript","Yava escript"),("Django","Yango"),("PostgreSQL","Postgres ese cu ele"),("Claude","Clod"),("clod","clod"),("Mac","Mac"),("Windows","Güindous"),("index","índex"),("txt","te equis te"),("Python","Páiton"),("VS Code","ve ese cod"),("mkdir","em ka dir"),("cd","ce de"),("code","cod"),("claude","clod"),("permission","pérmishon"),("mode","mod"),("lang","lang"),("pagina","página"),("blue","blu"),("green","grin"),("darkorange","dark orange"),("head","jed"),("bodi","bodi"),("estail","estail"),("F5","efe cinco"),("Control S","Control ese"),("Debian","Débian")]
out=[]
for t,c,k in F:
    assert c.lower() in t.lower(),(c,t)
    d=t
    for a,b in sub: d=re.sub(r'(?<![A-Za-zÁÉÍÓÚáéíóúñÑ])'+re.escape(a)+r'(?![A-Za-zÁÉÍÓÚáéíóúñÑ])',b,d)
    x={"texto":t,"clave":c}
    if d!=t: x["dicho"]=d
    x.update(k); out.append(x)
g["frases"]=out; g["titulo"]="HTML y CSS leídos con Claude"
json.dump(g,open(P,"w"),ensure_ascii=False,indent=2)
w=sum(len(t.split()) for t,_,_ in F); print(len(F),"frases",w,"palabras",round(w/160,1),"min a 160 pal/min")
with open(P.replace("guion.json","guion-lectura.md"),"w") as fh:
    fh.write("# Video 10: HTML y CSS leídos con Claude (para principiante absoluto): guion para leer\n\n")
    for t,c,k in F:
        if k.get("capitulo"): fh.write(f"\n## {k['capitulo']}\n\n")
        fh.write(t+"\n\n")
