import json,glob,re
P=glob.glob("/home/osito/Vídeos/VIRAL-1-CLIC/CODE ART/proyectos/*curso-code-05-*")[0]+"/guion.json"
g=json.load(open(P)); F=[]
def f(t,c,**k): F.append((t,c,k))
# 1 Para quién es este video
f("Si nunca le hablaste a Claude Code, este video es para ti.","nunca",capitulo="Para quién es este video",hook=True,golpe="contraste")
f("Hoy abres tu primera sesión: una conversación de verdad, en una carpeta de verdad.","sesión",hook=True)
f("Le vas a preguntar qué hay en tu carpeta. Le vas a pedir que cree un archivo. Y vas a ver cómo te pide permiso antes de tocar nada.","permiso",hook=True,golpe="dato")
f("No necesitas saber programar. Solo necesitas escribir en español, como si le hablaras a una persona.","español",golpe="opinion")
f("Si viste los videos tres y cuatro, ya tienes todo listo. Los comandos están en un archivo de texto, debajo del video.","archivo")
# 2 Qué vamos a hacer
f("Primero, una idea sencilla. Imagina que contratas a un ayudante nuevo, y lo sientas en una oficina.","ayudante",capitulo="Qué vamos a hacer",golpe="contraste")
f("Esa oficina es una carpeta de tu computadora. Tu ayudante ve lo que hay dentro, y te entiende en español.","oficina")
f("Pero es un ayudante prudente: antes de crear o cambiar algo, te pide permiso.","prudente",golpe="dato")
f("A esa conversación se le llama sesión. Cada sesión queda ligada a la carpeta donde la abres.","ligada")
f("Lo que tú le escribes es una petición. En inglés se le llama prompt, y lo vas a ver mucho en internet.","petición",golpe="opinion")
f("Eso es todo. Una carpeta, un ayudante, tus peticiones, y tu permiso.","todo",golpe="dato")
# 3 Lo que necesitas
f("Necesitas cuatro cosas.","cuatro",capitulo="Lo que necesitas")
f("Uno: Claude Code instalado, como en el video tres. Compruébalo con claude, un espacio, dos guiones seguidos, y la palabra version.","instalado")
f("Dos: una cuenta de pago de Claude, con la sesión iniciada. Si todavía no la tienes, puedes mirar este video y pagar después.","cuenta",golpe="opinion")
f("Tres: la terminal lista, como en el video cuatro.","terminal")
f("Y cuatro: la carpeta proyecto, que creamos en ese video. Si no la tienes, créala con mkdir, y escribe su nombre.","proyecto")
f("En Mac y en Windows, los comandos de hoy son iguales. Si hay diferencias, están en el archivo de texto.","Mac",golpe="dato")
# 4 Abrir la sesion
f("Primer paso: abrir la sesión en la carpeta correcta.","abrir",capitulo="Primer paso: abrir la sesión",golpe="opinion")
f("Abre la terminal. Entra en la carpeta con cd, un espacio, y la palabra proyecto.","Entra")
f("Mira el prompt de la terminal: ahora termina con la palabra proyecto. Ya estás dentro de la oficina.","oficina",golpe="dato")
f("Ahora escribe claude, un espacio, dos guiones seguidos, la palabra permission, un guion, la palabra mode, un espacio, y la palabra manual. Pulsa Enter.","permission",golpe="opinion")
f("¿Qué es eso del modo manual? Es una forma de trabajo en la que Claude te pregunta antes de crear o cambiar archivos.","manual")
f("En versiones nuevas, Claude puede arrancar en modo automático: ahí un revisor automático vigila cada acción, en vez de preguntarte a ti.","automático",golpe="contraste")
f("Para aprender, es mejor ver cada permiso. Por eso hoy lo abrimos en modo manual.","aprender",golpe="dato")
f("Qué debes ver: la versión, el modelo y la carpeta donde estás, y debajo, una caja de texto donde escribes.","caja")
f("La primera vez en una carpeta, Claude pregunta si confías en ella. Para tus propias carpetas, elige que sí, con las flechas y Enter.","confías",golpe="opinion")
f("Y si te pide iniciar sesión, se abre el navegador, como en el video tres. Tu contraseña se escribe solo ahí, nunca en la terminal.","navegador")
f("En esta pantalla no se hace clic. Escribes, y pulsas Enter para enviar.","clic",golpe="dato")
# 5 Primera pregunta
f("Segundo paso: tu primera pregunta.","pregunta",capitulo="Segundo paso: tu primera pregunta")
f("Escribe, en español: ¿Qué hay en esta carpeta? Explícamelo con palabras sencillas. Y pulsa Enter.","sencillas",golpe="opinion")
f("Mira cómo trabaja. Claude lee los archivos de la carpeta, y luego te responde.","lee",golpe="dato")
f("Fíjate: leer no necesita permiso. Mirar dentro de la carpeta donde estás no cambia nada, así que Claude no te pregunta.","leer",golpe="contraste")
f("Qué debes ver: una respuesta en español que nombra tus archivos, por ejemplo notas punto txt y saludo punto txt.","respuesta")
f("Si la carpeta está vacía, te lo dirá. No es un error.","vacía",golpe="dato")
f("Ojo: Claude responde distinto cada vez, como una persona. Tu respuesta no tiene que ser igual a la del video.","distinto",golpe="opinion")
f("Un consejo para pedir bien: sé concreto. Pedir ayúdame es muy vago. Pedir explícame esta carpeta en tres frases, es claro.","concreto")
# 6 Pedirle que haga algo
f("Tercer paso: pídele que haga algo.","haga",capitulo="Tercer paso: pídele que cree un archivo",golpe="contraste")
f("Escribe: Crea un archivo llamado bienvenida punto txt, con una frase corta de bienvenida. Y pulsa Enter.","bienvenida")
f("Aquí aparece lo importante: Claude se detiene y te pide permiso. No lo hará hasta que tú digas que sí.","detiene",golpe="dato")
f("Lee con calma lo que propone. Fíjate en dos cosas: qué archivo va a crear, y en qué carpeta.","dos")
f("Las palabras cambian un poco según tu versión. Pero siempre hay una opción para el sí, y otra para el no.","opción",golpe="opinion")
f("Una opción dice algo así como: sí, y permitir las ediciones de esta sesión. Por ahora no la elijas.","ediciones",golpe="dato")
f("Queremos que te siga preguntando.","preguntando")
f("Elige la opción que dice sí, con las flechas, y pulsa Enter.","sí")
f("Qué debes ver: Claude te cuenta que creó bienvenida punto txt, y qué frase escribió dentro.","creó",golpe="dato")
f("Compruébalo con Claude. Escribe: lee bienvenida punto txt y dime qué dice.","Compruébalo")
f("Eso fue una sesión completa: preguntaste, pediste algo, aprobaste, y comprobaste.","completa",golpe="opinion")
# 7 Decir que no
f("Cuarto paso: practica decir que no.","no",capitulo="Cuarto paso: practica decir que no",golpe="contraste")
f("Mucha gente cree que tiene que aprobar todo. No es así. Tú mandas.","mandas",golpe="opinion")
f("Escribe: Crea otro archivo llamado despedida punto txt. Cuando te pida permiso, elige la opción que dice que no.","despedida")
f("Qué debes ver: Claude no crea el archivo, y te lo dice con claridad.","claridad",golpe="dato")
f("Así de simple es tener el control: en modo manual, nada cambia en tu computadora sin que tú lo apruebes.","control",golpe="opinion")
# 8 Cuatro cosas
f("Ahora, cuatro cosas que te van a salvar en tu primera sesión.","salvar",capitulo="Cuatro cosas que te salvan")
f("Uno: la tecla Escape. Si Claude está trabajando y quieres que pare, pulsa Escape. Se detiene, y conserva lo que ya hizo.","Escape",golpe="dato")
f("Dos: barra, help. Escribe barra help, y te muestra los comandos que puedes usar. Todos los comandos de Claude empiezan con una barra.","help",golpe="dato")
f("Tres: barra, clear. Empieza una conversación nueva, vacía. Úsalo cuando cambies de tema, para que Claude no mezcle cosas.","clear",golpe="opinion")
f("Y cuatro: la arroba. Escribe una arroba y el nombre de un archivo, y Claude lo lee. Por ejemplo: arroba saludo punto txt.","arroba",golpe="dato")
# 9 Salir y comprobar
f("Quinto paso: salir, y comprobar con tus propios ojos.","salir",capitulo="Quinto paso: salir y comprobar",golpe="contraste")
f("Para salir, escribe barra, exit, y pulsa Enter. Vuelves a tu terminal.","exit")
f("También sirve pulsar Control y D dos veces seguidas, con la caja vacía.","Control",golpe="dato")
f("Ahora comprueba, ya sin Claude, con lo que aprendiste en el video cuatro. Escribe ls, y pulsa Enter.","ls")
f("Aparece bienvenida punto txt, junto a los demás archivos. Y no aparece despedida punto txt, porque dijiste que no.","despedida",golpe="dato")
f("Para ver su contenido, escribe cat, un espacio, y bienvenida punto txt.","cat")
f("Claude trabajó dentro de tu computadora, y tú lo comprobaste con tus propios ojos. Eso es confiar, verificando.","verificando",golpe="opinion")
# 10 Si algo sale mal
f("Si algo sale mal, respira. Casi siempre tiene un arreglo sencillo.","respira",capitulo="Si algo sale mal")
f("Si la terminal dice que no encuentra claude, vuelve al video tres: la computadora no sabe dónde buscarlo, y ahí está el arreglo.","encuentra",golpe="dato")
f("Si Claude no te pidió permiso para crear el archivo, no te asustes: puede que tu sesión esté en modo automático.","automático",golpe="contraste")
f("Debajo de la caja de texto aparece el modo en el que estás.","Debajo")
f("Para cambiar de modo, pulsa Shift y Tab. Cada vez que las pulsas, pasa al siguiente modo. Repítelo hasta que diga Manual.","Shift",golpe="opinion")
f("Si Claude entendió otra cosa, no pasa nada. Escríbele: no, quería otra cosa, y dile cómo. Es una conversación.","conversación")
f("Si tarda mucho o va por mal camino, pulsa Escape, y dile qué necesitas.","tarda",golpe="dato")
f("Si algo de tu cuenta falla, escribe barra, status: te muestra tu versión, tu cuenta, y si hay conexión.","status")
f("Una regla que no cambia: nunca le escribas a Claude tus contraseñas ni tus claves. No las necesita.","contraseñas",golpe="opinion")
f("Y recuerda: Claude también puede equivocarse. Por eso lees antes de aprobar.","equivocarse",golpe="dato")
f("Si algo no se arregla, copia el mensaje exacto del error y compártelo en los comentarios.","comentarios")
# 11 Practica
f("Resumen: hoy abriste tu primera sesión con Claude Code, preguntaste, pediste un archivo, y dijiste que no.","Resumen",capitulo="Tu práctica",golpe="dato")
f("Los comandos de hoy: claude, barra help, barra clear, barra status y barra exit.","Los")
f("Tu práctica, paso uno: entra en la carpeta proyecto, y abre Claude en modo manual.","uno")
f("Paso dos: pregúntale qué hay en la carpeta.","dos")
f("Paso tres: pídele que cree un archivo, y apruébalo.","tres",golpe="dato")
f("Paso cuatro: pídele otro archivo, y di que no.","cuatro")
f("Paso cinco: sal con barra exit, y comprueba con ls y con cat.","cinco",golpe="opinion")
f("Anota qué respondió cada paso. Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.","Anota")
f("En el siguiente video: Claude Code dentro de VS Code, con su extensión.","siguiente",golpe="opinion")

sub=[("claude","clod"),("permission","pérmishon"),("mode","mod"),("help","jelp"),("status","estatus"),("Shift","Chíft"),("version","versión"),("prompt","pronpt"),("successfully installed","sakcesfuli instolt"),("Visual Studio Code","Visual Estudio Code"),("VS Code","ve ese cod"),("pwd","pe doble ve de"),("Pwd","Pe doble ve de"),("ls","ele ese"),("Ls","Ele ese"),("mkdir","em ka dir"),("Mkdir","Em ka dir"),("touch","tach"),("Touch","Tach"),("cat","cat"),("Cat","Cat"),("cd","ce de"),("Cd","Ce de"),("clear","clíar"),("code","cod"),("Code","Cod"),("rm","erre eme"),("exit","éxit"),("Tab","Tab"),("txt","te equis te"),("Claude","Clod"),("Debian","Débian"),("PowerShell","Pauer Shel"),("Mac","Mac"),("Windows","Güindous"),("home","jom")]
out=[]
for t,c,k in F:
    assert c.lower() in t.lower(),(c,t)
    d=t
    for a,b in sub: d=re.sub(r'(?<![A-Za-zÁÉÍÓÚáéíóúñÑ])'+re.escape(a)+r'(?![A-Za-zÁÉÍÓÚáéíóúñÑ])',b,d)
    x={"texto":t,"clave":c}
    if d!=t: x["dicho"]=d
    x.update(k); out.append(x)
g["frases"]=out; g["titulo"]="Tu primera sesión con Claude Code: hablar con Claude en una carpeta"
json.dump(g,open(P,"w"),ensure_ascii=False,indent=2)
w=sum(len(t.split()) for t,_,_ in F); print(len(F),"frases",w,"palabras",round(w/160,1),"min a 160 pal/min")
with open(P.replace("guion.json","guion-lectura.md"),"w") as fh:
    fh.write("# Video 5: Tu primera sesión con Claude Code (para principiante absoluto): guion para leer\n\n")
    for t,c,k in F:
        if k.get("capitulo"): fh.write(f"\n## {k['capitulo']}\n\n")
        fh.write(t+"\n\n")
