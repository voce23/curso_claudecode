import json,glob,re
P=glob.glob("/home/osito/Vídeos/VIRAL-1-CLIC/CODE ART/proyectos/*curso-code-06-*")[0]+"/guion.json"
g=json.load(open(P)); F=[]
def f(t,c,**k): F.append((t,c,k))
# 1
f("Si ya usaste Claude en la terminal, este video es para ti.","terminal",capitulo="Para quién es este video",hook=True,golpe="contraste")
f("Hoy aprendes dos formas, más cómodas, de usar Claude Code dentro de VS Code. Las pruebas, y eliges la que más te guste.","dos",hook=True)
f("No necesitas saber programar. Solo necesitas hacer clic, escribir en español, y mirar la pantalla.","clic",hook=True,golpe="dato")
f("Si viste los videos tres, cuatro y cinco, ya tienes todo listo. Los comandos están en un archivo de texto, debajo del video.","archivo",golpe="opinion")
# 2
f("Primero, una idea sencilla. Piensa en VS Code como tu escritorio de trabajo, el que ya conoces del video cuatro.","escritorio",capitulo="Qué vamos a ver",golpe="contraste")
f("Claude Code se puede sentar en ese escritorio de dos maneras.","maneras")
f("La primera: como una ventanilla de chat, pegada a tus archivos. Se llama la extensión.","ventanilla",golpe="dato")
f("La segunda: con la terminal de siempre, que VS Code trae dentro. Es la que usamos en el video cinco.","terminal")
f("Es el mismo Claude, con dos puertas distintas. Y las dos comparten tu historial de conversaciones y tus ajustes.","puertas",golpe="opinion")
# 3
f("Necesitas cuatro cosas.","cuatro",capitulo="Lo que necesitas")
f("Uno: VS Code instalado, de la versión uno punto noventa y cuatro o más nueva. Para ver la tuya, escribe code, un espacio, dos guiones seguidos, y la palabra version.","versión",golpe="dato")
f("Dos: una cuenta de pago de Claude. Es la misma del video cinco.","cuenta")
f("Tres: Claude Code instalado en la terminal, como en el video tres.","instalado",golpe="opinion")
f("Y cuatro: la carpeta proyecto, con los archivos de los videos cuatro y cinco.","proyecto")
f("En Mac y en Windows, todo es igual. Cambian solo algunas teclas, y están en el archivo de texto.","Mac",golpe="dato")
# 4
f("Primer paso: abrir tu carpeta en VS Code. Ya sabes hacerlo.","abrir",capitulo="Primer paso: abrir la carpeta")
f("En la terminal, entra con cd proyecto, y escribe code, un espacio, y un punto.","entra",golpe="opinion")
f("Si VS Code pregunta si confías en los autores, responde que sí. Esto es importante: la extensión no funciona en modo restringido.","restringido",golpe="dato")
f("Qué debes ver: VS Code abierto, con tus archivos a la izquierda, en el Explorador.","Explorador")
# 5
f("Segundo paso: instalar la extensión de Claude Code. Es como instalar una aplicación en tu escritorio de trabajo.","instalar",capitulo="Segundo paso: instalar la extensión",golpe="contraste")
f("A la izquierda, pulsa el icono de las Extensiones, el de los cuadritos. O pulsa Control, Shift y X.","cuadritos")
f("En la caja de búsqueda, escribe Claude Code.","búsqueda",golpe="dato")
f("Elige la que dice Anthropic debajo del nombre. Esa es la oficial. Hay otras con nombres parecidos: no elijas esas.","Anthropic",golpe="opinion")
f("Pulsa Instalar, y espera unos segundos.","Instalar")
f("Qué debes ver: el botón cambia, y ya no dice Instalar.","botón",golpe="dato")
f("Hay otra manera, por comando, y está en el archivo de texto. Hoy usamos el camino del ratón, que es más fácil de ver.","comando")
# 6
f("Tercer paso: abrir el panel de Claude.","panel",capitulo="Tercer paso: abrir el panel",golpe="contraste")
f("Abre cualquier archivo de tu carpeta. Por ejemplo, saludo punto txt, con un clic en el Explorador.","saludo")
f("Arriba a la derecha del editor aparece un icono naranja, como una estrella. Púlsalo.","naranja",golpe="dato")
f("Si no lo ves, abre un archivo primero. También puedes pulsar Claude Code, abajo, en la barra de estado.","estado",golpe="opinion")
f("La primera vez te pide iniciar sesión. Elige la opción de la suscripción de Claude, y termina en el navegador.","suscripción")
f("Como en el video tres, tu contraseña se escribe solo en el navegador.","contraseña",golpe="dato")
f("Qué debes ver: el panel de Claude, con una caja de texto abajo.","caja")
# 7
f("Conozcamos el panel. Arriba, la conversación. Abajo, la caja donde escribes.","Conozcamos",capitulo="Conociendo el panel",golpe="contraste")
f("En la caja hay botones. El más sirve para adjuntar un archivo. La barra abre el menú de comandos, los que empiezan con barra, como en el video cinco.","adjuntar")
f("Hay más: el nombre del modelo, el nombre del modo de permisos, y la flecha para enviar.","modelo",golpe="dato")
f("Mientras Claude trabaja, la flecha se convierte en un botón de parar. Sirve para lo mismo que la tecla Escape en la terminal.","parar",golpe="opinion")
f("Y algo muy útil: Claude ve el archivo que tienes abierto, y el texto que selecciones. No tienes que pegarlo.","selecciones",golpe="dato")
# 8
f("Cuarto paso: tu primera pregunta en el panel.","pregunta",capitulo="Cuarto paso: tu primera pregunta")
f("Escribe, en español: ¿Qué hay en esta carpeta? Y pulsa Enter.","Enter",golpe="opinion")
f("Claude lee tu carpeta y te responde, igual que en la terminal. Leer no pide permiso.","terminal")
f("Ahora prueba algo nuevo. En el editor, selecciona con el ratón una frase de tu archivo.","selecciona",golpe="contraste")
f("Escribe en el panel: explícame esto. Claude sabe a qué te refieres, porque ve lo que seleccionaste.","seleccionaste",golpe="dato")
f("Eso es lo bonito de la extensión: Claude mira lo mismo que tú.","mismo",golpe="opinion")
# 9
f("Quinto paso: los permisos. Esto es importante.","permisos",capitulo="Quinto paso: los permisos",golpe="contraste")
f("Debajo de la caja aparece el nombre del modo. En versiones nuevas dice algo como Auto, igual que el modo automático del video cinco.","Auto")
f("En Auto, Claude puede crear o cambiar archivos sin preguntarte. Para aprender, es mejor que te pregunte.","aprender",golpe="dato")
f("Haz clic en el nombre del modo, y elige Manual.","Manual",golpe="opinion")
f("Ahora escribe: Crea un archivo llamado vscode punto txt, con una frase corta sobre VS Code.","vscode")
f("Claude se detiene y te pregunta. Lee qué archivo va a crear, y elige la opción que dice Yes, que quiere decir sí.","Yes",golpe="dato")
f("A veces se abre, en el editor, una comparación de cambios. No la cierres ni la guardes hasta decidir: primero responde en el panel.","comparación",golpe="opinion")
f("Qué debes ver: el archivo vscode punto txt aparece en el Explorador, a la izquierda, sin que tú lo hayas creado.","aparece",golpe="dato")
f("Y si no quieres el cambio, elige la opción No. Igual que en la terminal, tú mandas.","mandas")
# 10
f("Ahora, la segunda forma: la terminal de VS Code.","segunda",capitulo="La segunda forma: la terminal integrada",golpe="contraste")
f("Ábrela con el menú Terminal, y Nuevo terminal. O pulsa Control y la tecla de la comilla invertida, como en el video cuatro.","comilla")
f("Está parada en tu carpeta. Escribe claude, y pulsa Enter. Es la misma pantalla del video cinco.","claude",golpe="opinion")
f("Hay una ventaja: como tienes la extensión instalada, Claude se conecta solo con VS Code.","conecta",golpe="dato")
f("Los cambios que propone se abren en el editor, y Claude puede leer los errores y los avisos que VS Code marca.","errores")
f("Pregúntale lo mismo: ¿Qué hay en esta carpeta? Verás que responde igual.","igual",golpe="opinion")
f("Para salir, escribe barra, exit, como siempre.","exit")
f("Un detalle importante: la extensión trae su propia copia de Claude, solo para el panel. El comando claude de la terminal es el que instalamos en el video tres.","copia",golpe="contraste")
f("Por eso necesitas las dos cosas. Si solo instalas la extensión, el panel funciona, pero la terminal no encuentra claude.","encuentra",golpe="dato")
# 11
f("Entonces, ¿cuál es mejor? La respuesta honesta: depende de ti.","honesta",capitulo="¿Cuál elegir?",golpe="contraste")
f("La extensión es más visual: haces clic, ves botones, y Claude mira el archivo que tú miras.","visual",golpe="opinion")
f("La terminal es más completa: tiene todos los comandos con barra, y funciona igual en todos los sistemas.","completa",golpe="dato")
f("Si empiezas en una y quieres seguir en la otra, no pasa nada: comparten el historial.","comparten")
f("En la terminal, escribe claude, un espacio, dos guiones seguidos, y la palabra resume, y elige la conversación.","resume",golpe="dato")
f("Prueba las dos, y quédate con la que te dé más confianza. Puedes cambiar cuando quieras.","confianza",golpe="opinion")
# 12
f("Si algo sale mal, respira. Casi siempre es un detalle.","respira",capitulo="Si algo sale mal")
f("Si no ves el icono naranja: abre un archivo primero, porque el icono aparece cuando hay uno abierto.","icono",golpe="dato")
f("Revisa que confíes en la carpeta: la extensión no funciona en modo restringido.","confíes")
f("Revisa tu versión de VS Code: debe ser uno punto noventa y cuatro o más nueva.","versión",golpe="opinion")
f("Si el panel te pide iniciar sesión otra vez, hazlo desde el navegador, como la primera vez.","otra")
f("Si la terminal de VS Code no encuentra claude, vuelve al video tres: ahí está el arreglo.","vuelve",golpe="dato")
f("Y dos reglas de siempre: nunca le escribas contraseñas ni claves, y lee antes de aprobar un permiso.","reglas",golpe="opinion")
f("Si algo no se arregla, copia el mensaje exacto del error y compártelo en los comentarios.","comentarios")
# 13
f("Resumen: hoy instalaste la extensión de Claude Code, la probaste en el panel, y la comparaste con la terminal de VS Code.","Resumen",capitulo="Tu práctica",golpe="dato")
f("Tu práctica, paso uno: abre la carpeta proyecto en VS Code con code y un punto.","uno")
f("Paso dos: instala la extensión de Claude Code, la que dice Anthropic.","dos",golpe="dato")
f("Paso tres: abre el panel, y pregúntale qué hay en la carpeta.","tres")
f("Paso cuatro: cambia al modo Manual, pídele un archivo, y apruébalo.","cuatro",golpe="opinion")
f("Paso cinco: abre la terminal de VS Code, escribe claude, y hazle la misma pregunta.","cinco")
f("Y elige cuál te gusta más. Anota por qué.","elige",golpe="dato")
f("Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.","exacto")
f("En el siguiente video: seguridad desde el día uno. Qué puede hacer Claude, y qué no debes darle nunca.","siguiente",golpe="opinion")

sub=[("Anthropic","Antrópic"),("resume","risúm"),("Extensiones","Extensiones"),("Alt","Alt"),("claude","clod"),("permission","pérmishon"),("mode","mod"),("help","jelp"),("status","estatus"),("Shift","Chíft"),("version","versión"),("prompt","pronpt"),("successfully installed","sakcesfuli instolt"),("Visual Studio Code","Visual Estudio Code"),("VS Code","ve ese cod"),("pwd","pe doble ve de"),("Pwd","Pe doble ve de"),("ls","ele ese"),("Ls","Ele ese"),("mkdir","em ka dir"),("Mkdir","Em ka dir"),("touch","tach"),("Touch","Tach"),("cat","cat"),("Cat","Cat"),("cd","ce de"),("Cd","Ce de"),("clear","clíar"),("code","cod"),("Code","Cod"),("rm","erre eme"),("exit","éxit"),("Tab","Tab"),("txt","te equis te"),("Claude","Clod"),("Debian","Débian"),("PowerShell","Pauer Shel"),("Mac","Mac"),("Windows","Güindous"),("home","jom")]
out=[]
for t,c,k in F:
    assert c.lower() in t.lower(),(c,t)
    d=t
    for a,b in sub: d=re.sub(r'(?<![A-Za-zÁÉÍÓÚáéíóúñÑ])'+re.escape(a)+r'(?![A-Za-zÁÉÍÓÚáéíóúñÑ])',b,d)
    x={"texto":t,"clave":c}
    if d!=t: x["dicho"]=d
    x.update(k); out.append(x)
g["frases"]=out; g["titulo"]="Claude Code dentro de VS Code: la extensión y la terminal integrada"
json.dump(g,open(P,"w"),ensure_ascii=False,indent=2)
w=sum(len(t.split()) for t,_,_ in F); print(len(F),"frases",w,"palabras",round(w/160,1),"min a 160 pal/min")
with open(P.replace("guion.json","guion-lectura.md"),"w") as fh:
    fh.write("# Video 6: Claude Code dentro de VS Code (para principiante absoluto): guion para leer\n\n")
    for t,c,k in F:
        if k.get("capitulo"): fh.write(f"\n## {k['capitulo']}\n\n")
        fh.write(t+"\n\n")
