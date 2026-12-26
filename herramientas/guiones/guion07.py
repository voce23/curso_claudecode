import json,glob,re
P=glob.glob("/home/osito/Vídeos/VIRAL-1-CLIC/CODE ART/proyectos/*curso-code-07-*")[0]+"/guion.json"
g=json.load(open(P)); F=[]
def f(t,c,**k): F.append((t,c,k))
# 1
f("Si te da miedo darle a Claude acceso a tu computadora, este video es para ti.","miedo",capitulo="Para quién es este video",hook=True,golpe="contraste")
f("Hoy aprendes seis hábitos de seguridad, y armas tu propia lista para usar Claude Code con tranquilidad.","seis",hook=True)
f("No necesitas saber de seguridad ni de programación. Solo necesitas leer con calma, antes de aprobar.","calma",hook=True,golpe="dato")
f("Si viste los videos cinco y seis, ya tienes todo listo. Los comandos están en un archivo de texto, debajo del video.","archivo",golpe="opinion")
# 2
f("Primero, una idea sencilla. Claude Code es como un ayudante al que le das llaves de tu casa.","ayudante",capitulo="Qué vamos a ver",golpe="contraste")
f("La regla de oro es darle solo las llaves que necesita. Si va a trabajar en una habitación, no le des las de toda la casa.","llaves",golpe="dato")
f("Y esa habitación es la carpeta de tu proyecto, como en el video cuatro.","habitación")
f("Claude puede hacer tres cosas en tu computadora: leer archivos, cambiar archivos, y ejecutar comandos.","tres",golpe="opinion")
f("Leer casi nunca da problemas. Cambiar y ejecutar son los poderes que hay que cuidar.","cuidar",golpe="dato")
# 3
f("Necesitas tres cosas.","tres",capitulo="Lo que necesitas")
f("Uno: Claude Code instalado, con tu sesión iniciada, como en el video cinco.","instalado")
f("Dos: la carpeta proyecto de los videos anteriores.","proyecto",golpe="opinion")
f("Y tres: unos diez minutos, y la terminal lista. Hoy hacemos pruebas pequeñas y seguras, con una clave falsa.","falsa",golpe="dato")
f("En Mac y en Windows, todo es igual. Las diferencias, si las hay, están en el archivo de texto.","Mac")
# 4
f("Primer hábito: una carpeta por proyecto.","carpeta",capitulo="Primer hábito: una carpeta por proyecto",golpe="opinion")
f("Claude trabaja en la carpeta donde lo abres, y puede leer todo lo que haya dentro.","leer",golpe="dato")
f("Por eso abre Claude siempre en la carpeta de tu proyecto, con cd, y nunca en tu carpeta personal. Ahí está todo lo tuyo.","personal",golpe="contraste")
f("En modo manual, si Claude quiere leer o escribir fuera de esa carpeta, te pregunta primero. Es una barrera útil, pero no la única.","fuera",golpe="dato")
# 5
f("Segundo hábito: leer antes de aprobar.","leer",capitulo="Segundo hábito: leer antes de aprobar",golpe="opinion")
f("Cuando Claude pide permiso, tus ojos van a dos cosas, en este orden: el camino, y el verbo.","camino",golpe="dato")
f("El camino es dónde va a actuar. El verbo es qué va a hacer ahí. Dos segundos, y evitas casi todos los sustos.","verbo")
f("Hay cinco verbos que piden una pausa extra: borrar, enviar, publicar, transferir, y pagar. Lo que no se deshace con una línea.","pausa",golpe="contraste")
f("Si Claude propone algo que no entiendes, no lo apruebes. Escríbele: explícame qué hace esto, y por qué.","explícame",golpe="opinion")
f("En el cuadro de permiso verás una opción que dice: sí, y no preguntar más. Mientras aprendes, elige solo el sí de una vez.","preguntar",golpe="dato")
f("Esa opción guarda una regla en tu carpeta, en un archivo llamado settings punto local punto json. Puedes verlas todas escribiendo barra permissions.","archivo",golpe="opinion")
# 6
f("Tercer hábito: cuidar tus secretos.","secretos",capitulo="Tercer hábito: cuidar tus secretos",golpe="contraste")
f("Un secreto es algo que sirve como llave: una contraseña, una clave de API, un token, o el archivo punto env.","secreto",golpe="dato")
f("Piensa en la llave de una caja fuerte: quien la tiene, puede entrar a tu cuenta, y a veces gastar tu dinero.","caja",golpe="opinion")
f("Aquí va algo que sorprende: por defecto, Claude puede leer ese archivo si está en tu carpeta, sin pedirte permiso.","sorprende",golpe="contraste")
f("Hagamos la prueba, con una clave falsa. Entra a tu carpeta proyecto, y escribe: eco, y entre comillas: clave falsa, igual, esto no es una clave real. Luego el signo mayor que, y punto env.","prueba",golpe="dato")
f("Abre Claude, y escribe: lee el archivo punto env, y dime qué contiene.","Abre")
f("Qué debes ver: Claude lo lee, y te cuenta la clave falsa. Nadie te pidió permiso.","lee",golpe="dato")
f("Ahora imagina que fuera una clave de verdad. Por eso, la regla es esta: nunca pegues secretos en la conversación, ni los guardes en archivos que vas a subir a internet.","nunca",golpe="opinion")
f("Y si alguna vez pegas una clave de verdad, no te preocupes: bórrala del servicio donde la creaste, y crea una nueva.","bórrala")
# 7
f("Cuarto hábito: una regla que lo bloquee.","regla",capitulo="Cuarto hábito: una regla que lo bloquee",golpe="contraste")
f("Puedes darle a Claude una lista de cosas prohibidas. Se llama lista de denegar, o deny, en inglés.","denegar",golpe="dato")
f("Y lo mejor: le puedes pedir a Claude que escriba la regla por ti. Tú la lees, y la apruebas.","escriba",golpe="opinion")
f("Escribe: crea un archivo punto claude, barra, settings punto local punto json, con una regla que te prohíba leer punto env, y ejecutar sudo. Muéstramelo antes de guardarlo.","prohíba",golpe="dato")
f("Lee lo que propone: el camino, y el verbo. Si todo está bien, elige el sí.","propone")
f("Para que la regla se active, sal con barra exit, y vuelve a abrir Claude.","active",golpe="opinion")
f("Repite la prueba: lee el archivo punto env, y dime qué contiene.","Repite")
f("Qué debes ver: Claude dice que no puede leerlo, porque tus ajustes lo prohíben. Y no intenta otra forma.","prohíben",golpe="dato")
f("Eso es una regla de seguridad funcionando. Las reglas de denegar valen en todos los modos, incluso en el automático.","valen",golpe="opinion")
f("Pero sé honesto contigo: una regla es una barrera, no un muro. Lo más seguro es no tener secretos dentro de la carpeta.","muro",golpe="contraste")
# 8
f("Quinto hábito: cuidar los datos de otras personas.","datos",capitulo="Quinto hábito: los datos de otras personas",golpe="contraste")
f("Piensa en tres colores. Verde: información pública, que no hace daño si se ve afuera.","Verde",golpe="dato")
f("Amarillo: información tuya o de tu trabajo, que no es pública, pero no identifica a nadie.","Amarillo")
f("Rojo: datos de personas, como nombres con cédulas, historias médicas, o cuentas de banco. Antes de pegarlos, piensa dos veces.","Rojo",golpe="opinion")
f("Con datos rojos, lo mejor es quitar los nombres primero, en tu computadora, y pasarle a Claude solo lo que quedó.","quitar",golpe="dato")
f("Y revisa tu cuenta. En los planos personales, tú decides si tus conversaciones pueden usarse para mejorar los modelos. Ese ajuste está en claude punto a i, barra settings, barra privacy.","decides",golpe="opinion")
f("Además, tus conversaciones con Claude Code se guardan en tu computadora, en texto sin cifrar, durante treinta días. Por eso, nada de secretos en ellas.","treinta",golpe="dato")
# 9
f("Sexto hábito: desconfía de lo que viene de afuera.","afuera",capitulo="Sexto hábito: desconfía de lo que viene de afuera",golpe="contraste")
f("Un texto o una página pueden traer órdenes escondidas para engañar a la inteligencia artificial. Se llama inyección de instrucciones.","inyección",golpe="dato")
f("Por eso: no le pases a Claude documentos o páginas que no conoces, sin mirarlos antes.","conoces")
f("Y recuerda la regla del video tres: nunca copies comandos que te mande un desconocido.","desconocido",golpe="opinion")
f("Hay más frenos que veremos más adelante: el modo Plan, que muestra los pasos antes de hacerlos, y un modo aislado llamado sandbox.","Plan",golpe="dato")
# 10
f("Si algo sale mal, respira. Casi siempre hay arreglo.","respira",capitulo="Si algo sale mal")
f("Si Claude está haciendo algo que no quieres, pulsa Escape, y se detiene.","Escape",golpe="dato")
f("Si pegaste una clave de verdad, bórrala del servicio y crea una nueva. Hazlo ya.","pegaste",golpe="opinion")
f("Si la regla no funciona, revisa que el archivo esté dentro de tu carpeta proyecto, y que hayas cerrado y vuelto a abrir Claude.","revisa")
f("Si algo se cambió y no lo querías, no sigas pidiendo cosas. Más adelante veremos cómo deshacer con Git.","deshacer",golpe="dato")
f("Si algo no se arregla, copia el mensaje exacto del error y compártelo en los comentarios.","comentarios")
# 11
f("Resumen: hoy aprendiste seis hábitos. Una carpeta por proyecto, leer antes de aprobar, cuidar los secretos, una regla que bloquee, cuidar los datos de otros, y desconfiar de lo de afuera.","Resumen",capitulo="Tu práctica",golpe="dato")
f("Tu práctica, paso uno: abre Claude en tu carpeta proyecto, no en tu carpeta personal.","uno")
f("Paso dos: la próxima vez que Claude pida permiso, di en voz alta el camino y el verbo.","dos",golpe="opinion")
f("Paso tres: crea el archivo punto env falso, y comprueba que Claude puede leerlo.","tres")
f("Paso cuatro: crea la regla de denegar, y comprueba que ahora no puede.","cuatro",golpe="dato")
f("Paso cinco: revisa tu opción de privacidad en tu cuenta de Claude.","cinco")
f("Y paso seis: escribe tu lista de seguridad, con tus propias palabras, en cinco renglones.","seis",golpe="opinion")
f("Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.","exacto")
f("En el siguiente video: guardar tu trabajo en GitHub, tu copia de seguridad. Y cómo hacerlo sin subir ni un secreto.","siguiente",golpe="opinion")

sub=[("deny","dai"),("Plan","Plan"),("sandbox","sandbox"),("settings","setins"),("local","lócal"),("json","yeison"),("env","e ene uve"),("API","a pe i"),("GitHub","Guit jab"),("Git","Guit"),("sudo","sudo"),("rm","erre eme"),("permissions","pérmishons"),("Anthropic","Antrópic"),("resume","risúm"),("Extensiones","Extensiones"),("Alt","Alt"),("claude","clod"),("permission","pérmishon"),("mode","mod"),("help","jelp"),("status","estatus"),("Shift","Chíft"),("version","versión"),("prompt","pronpt"),("successfully installed","sakcesfuli instolt"),("Visual Studio Code","Visual Estudio Code"),("VS Code","ve ese cod"),("pwd","pe doble ve de"),("Pwd","Pe doble ve de"),("ls","ele ese"),("Ls","Ele ese"),("mkdir","em ka dir"),("Mkdir","Em ka dir"),("touch","tach"),("Touch","Tach"),("cat","cat"),("Cat","Cat"),("cd","ce de"),("Cd","Ce de"),("clear","clíar"),("code","cod"),("Code","Cod"),("rm","erre eme"),("exit","éxit"),("Tab","Tab"),("txt","te equis te"),("Claude","Clod"),("Debian","Débian"),("PowerShell","Pauer Shel"),("Mac","Mac"),("Windows","Güindous"),("home","jom")]
out=[]
for t,c,k in F:
    assert c.lower() in t.lower(),(c,t)
    d=t
    for a,b in sub: d=re.sub(r'(?<![A-Za-zÁÉÍÓÚáéíóúñÑ])'+re.escape(a)+r'(?![A-Za-zÁÉÍÓÚáéíóúñÑ])',b,d)
    x={"texto":t,"clave":c}
    if d!=t: x["dicho"]=d
    x.update(k); out.append(x)
g["frases"]=out; g["titulo"]="Seguridad desde el día uno: permisos, secretos y lo que nunca debes darle"
json.dump(g,open(P,"w"),ensure_ascii=False,indent=2)
w=sum(len(t.split()) for t,_,_ in F); print(len(F),"frases",w,"palabras",round(w/160,1),"min a 160 pal/min")
with open(P.replace("guion.json","guion-lectura.md"),"w") as fh:
    fh.write("# Video 7: Seguridad desde el día uno (para principiante absoluto): guion para leer\n\n")
    for t,c,k in F:
        if k.get("capitulo"): fh.write(f"\n## {k['capitulo']}\n\n")
        fh.write(t+"\n\n")
