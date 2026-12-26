import json,glob,re
P=glob.glob("/home/osito/Vídeos/VIRAL-1-CLIC/CODE ART/proyectos/*curso-code-08-*")[0]+"/guion.json"
g=json.load(open(P)); F=[]
def f(t,c,**k): F.append((t,c,k))
# 1
f("Si te da miedo perder tu trabajo, este video es para ti.","perder",capitulo="Para quién es este video",hook=True,golpe="contraste")
f("Hoy guardas tu carpeta en GitHub: una copia de seguridad, en internet, y gratis.","copia",hook=True)
f("No necesitas saber programar. Solo necesitas escribir unos pocos comandos, y seguir los pasos.","pocos",hook=True,golpe="dato")
f("Si viste los videos tres, cuatro y siete, ya tienes todo listo. Los comandos están en un archivo de texto, debajo del video.","archivo",golpe="opinion")
# 2
f("Primero, una idea sencilla. Git es la máquina del tiempo que instalamos en el video tres: guarda versiones de tu carpeta.","máquina",capitulo="Qué vamos a ver",golpe="contraste")
f("Cada versión guardada se llama commit. Es como una foto de tu carpeta, en ese momento.","foto",golpe="dato")
f("Y GitHub es una bodega en internet, donde guardas una copia de esa máquina del tiempo.","bodega")
f("Si tu computadora se daña o se pierde, tu trabajo sigue a salvo en la bodega.","daña",golpe="opinion")
f("Hoy haces tres cosas: preparar la carpeta, sacar la foto, y subirla a la bodega.","tres",golpe="dato")
# 3
f("Necesitas cuatro cosas.","cuatro",capitulo="Lo que necesitas")
f("Uno: una cuenta gratis en github punto com. Si no la tienes, créala ahora, con tu correo.","cuenta",golpe="opinion")
f("Dos: Git instalado, como en el video tres. Compruébalo con git, un espacio, dos guiones seguidos, y la palabra version.","instalado")
f("Tres: la carpeta proyecto, de los videos anteriores.","proyecto")
f("Y cuatro: unos quince minutos. Todo lo que hagamos hoy se puede repetir.","quince",golpe="dato")
f("En Mac y en Windows, casi todo es igual. Las diferencias están en el archivo de texto.","Mac")
# 4
f("Primer paso: decirle a Git quién eres.","quién",capitulo="Primer paso: decirle a Git quién eres",golpe="opinion")
f("Cada foto que guardas lleva tu nombre. Escribe: git, config, dos guiones seguidos, global, user punto name, y tu nombre, entre comillas.","global",golpe="dato")
f("Ahora tu correo, con la misma orden, pero con user punto email, y tu correo entre comillas.","correo")
f("Si no quieres mostrar tu correo, GitHub te da uno privado. Lo encuentras en tu cuenta, en Configuración, y luego Correos.","privado",golpe="opinion")
f("Qué debes ver: no sale nada. Cuando no hay un mensaje de error, es que funcionó.","nada",golpe="dato")
# 5
f("Segundo paso: instalar la herramienta de GitHub para la terminal. Se llama gh.","instalar",capitulo="Segundo paso: instalar gh e iniciar sesión",golpe="contraste")
f("Escribe: sudo, apt, install, gh. Escribe tu contraseña, que no se ve, y pulsa Enter.","contraseña")
f("Comprueba con gh, un espacio, dos guiones seguidos, y la palabra version.","Comprueba",golpe="opinion")
f("Ahora une tu cuenta: escribe gh, auth, login.","une",golpe="dato")
f("gh te hace unas preguntas, en inglés. Elige GitHub punto com, el protocolo HTTPS, y entrar con el navegador.","navegador")
f("Te muestra un código de ocho caracteres. Cópialo, y pégalo en la página que se abre. Luego autoriza.","código",golpe="opinion")
f("Tu contraseña de GitHub se escribe solo en el navegador, nunca en la terminal.","nunca",golpe="dato")
f("Qué debes ver: la terminal dice que iniciaste sesión, con tu nombre de usuario.","iniciaste")
f("Ojo: gh guarda una llave de acceso en tu computadora. Es un secreto: no la muestres ni la compartas.","llave",golpe="contraste")
# 6
f("Tercer paso: preparar la carpeta.","preparar",capitulo="Tercer paso: preparar la carpeta")
f("Entra en proyecto con cd, y escribe git, init, guion b, main. Eso convierte la carpeta en un repositorio: una carpeta con memoria.","repositorio",golpe="dato")
f("Qué debes ver: un mensaje que dice que se inicializó un repositorio vacío.","vacío")
f("Ahora, lo más importante: qué no se debe subir. En el video siete creamos un archivo punto env, con una clave falsa.","falsa",golpe="contraste")
f("Mira qué ve Git. Escribe git, status. Aparece punto env, entre los archivos sin seguimiento. Si no hacemos nada, se subiría.","seguimiento",golpe="dato")
f("Para evitarlo existe un archivo llamado punto gitignore. Es la lista de lo que Git debe ignorar.","ignorar",golpe="opinion")
f("Escribe: eco, entre comillas, punto env, el signo mayor que, y punto gitignore.","eco")
f("Vuelve a escribir git, status. Ahora punto env ya no aparece, pero aparece punto gitignore.","aparece",golpe="dato")
f("Esa es tu primera barrera: lo secreto se queda en tu computadora.","barrera",golpe="opinion")
# 7
f("Cuarto paso: sacar la primera foto de tu carpeta. Son dos comandos.","foto",capitulo="Cuarto paso: la primera foto",golpe="contraste")
f("Primero: git, add, y un punto. Eso dice: prepara todo lo que hay aquí, menos lo que ignoramos.","prepara",golpe="dato")
f("Luego: git, commit, guion m, y entre comillas, un mensaje corto. Por ejemplo: mi primer guardado.","mensaje")
f("Qué debes ver: una línea con la rama, main, y cuántos archivos se guardaron.","rama",golpe="opinion")
f("El mensaje es como la etiqueta de la foto. Escribe algo que tu yo del futuro entienda.","etiqueta",golpe="dato")
f("Para ver tus fotos, escribe git, log, dos guiones seguidos, oneline.","oneline")
# 8
f("Quinto paso: subir tu carpeta a la bodega.","subir",capitulo="Quinto paso: subir tu carpeta",golpe="contraste")
f("Escribe: gh, repo, create, proyecto, dos guiones private, dos guiones source, igual, punto, y dos guiones push.","create",golpe="dato")
f("Private significa privado: solo tú puedes ver tu bodega. Hoy empezamos siempre en privado.","Private",golpe="opinion")
f("Source igual punto, significa: usa esta carpeta. Y push significa: súbela ahora.","Source")
f("Qué debes ver: gh te dice que creó el repositorio, que le puso su dirección web, y que subió tus fotos.","dirección",golpe="dato")
f("Abre esa dirección en tu navegador. Verás tus archivos: notas punto txt, saludo punto txt, y punto gitignore. Y no está punto env.","Abre",golpe="opinion")
f("Esa es tu copia de seguridad. Tu trabajo ya vive en dos lugares.","dos",golpe="contraste")
f("Ya que estás en GitHub, mira un momento la página. Arriba verás tu nombre de usuario, y el de tu repositorio, proyecto.","usuario")
f("Verás también la palabra Private. Te recuerda que nadie más puede ver esta carpeta.","Private",golpe="dato")
f("Busca el número de commits, junto a un reloj. Haz clic ahí para ver todas tus fotos, con su mensaje y su fecha.","reloj")
f("Cada foto se puede abrir, y muestra exactamente qué líneas cambiaron. Esa es la máquina del tiempo funcionando.","líneas",golpe="opinion")
# 9
f("Sexto paso: lo que harás todos los días. Cambia un archivo, por ejemplo agrega una línea a notas punto txt.","todos",capitulo="Sexto paso: guardar cambios nuevos",golpe="dato")
f("Luego repite tres comandos: git add, git commit, y git push.","repite")
f("Add prepara. Commit saca la foto. Push la sube. Prepara, foto, sube.","Prepara",golpe="opinion")
f("Qué debes ver: en GitHub, el archivo con tu cambio, y tu mensaje en la lista.","lista")
f("También puedes pedirle a Claude que lo haga. Escribe: haz un commit con un mensaje claro.","pedirle",golpe="dato")
f("Claude te pedirá permiso para cada comando. Lee el camino, y el verbo, como en el video siete.","permiso",golpe="opinion")
# 9b
f("Ahora, la mejor parte de una copia de seguridad: recuperar tu trabajo.","recuperar",capitulo="Recuperar tu trabajo",golpe="contraste")
f("Imagina que cambiaste de computadora, o que la tuya se dañó. Instala Git y gh, como hoy, e inicia sesión con gh, auth, login.","dañó")
f("Luego escribe: gh, repo, clone, y el nombre de tu repositorio: proyecto.","clone",golpe="dato")
f("Qué debes ver: gh baja tu carpeta, con todo lo que subiste y todas tus fotos.","baja")
f("Una cosa no baja: el archivo punto env, porque nunca lo subimos. Tus secretos los guardas aparte, en un lugar seguro.","aparte",golpe="opinion")
f("Por eso esta copia es un respaldo de tu trabajo, no de tus claves.","respaldo",golpe="dato")
# 10
f("Una regla de oro: antes de subir, mira qué se va a subir. Escribe git status, y revisa la lista.","antes",capitulo="La regla de oro: sin secretos",golpe="contraste")
f("Busca secretos: contraseñas, claves, archivos punto env. Si ves uno, no lo subas.","Busca",golpe="dato")
f("Si ya subiste una clave por error, borrarla del archivo no basta: Git guarda todo el historial.","historial",golpe="contraste")
f("Si pasa, haz lo mismo que en el video siete: borra la clave del servicio, y crea una nueva.","siete",golpe="opinion")
f("Y deja tu repositorio en privado hasta estar seguro. Hacerlo público es otra decisión.","público",golpe="dato")
# 11
f("Si algo sale mal, respira. Git casi siempre dice qué pasó.","respira",capitulo="Si algo sale mal")
f("Si dice que no reconoce el comando git, vuelve al video tres.","reconoce",golpe="dato")
f("Si dice que no encuentra gh, repite el segundo paso.","encuentra")
f("Si dice que no tienes permiso para subir, entra otra vez con gh, auth, login.","permiso",golpe="opinion")
f("Si dice que el repositorio ya existe, elige otro nombre para tu proyecto.","existe")
f("Si dice que no hay nada para guardar, es que no cambiaste ningún archivo.","guardar",golpe="dato")
f("Si algo no se arregla, copia el mensaje exacto del error y compártelo en los comentarios.","comentarios")
# 12
f("Resumen: hoy guardaste tu trabajo en GitHub, sin subir ni un secreto.","Resumen",capitulo="Tu práctica",golpe="dato")
f("Los comandos de hoy: git init, git status, git add, git commit, git push, y gh repo create.","Los")
f("Tu práctica, paso uno: configura tu nombre y tu correo en Git.","uno",golpe="opinion")
f("Paso dos: instala gh, e inicia sesión con tu navegador.","dos")
f("Paso tres: en proyecto, escribe git init, y crea el punto gitignore con punto env.","tres",golpe="dato")
f("Paso cuatro: sácale la primera foto, con git add y git commit.","cuatro")
f("Paso cinco: sube tu carpeta, en privado, con gh repo create.","cinco",golpe="opinion")
f("Y paso seis: cambia un archivo, y súbelo con add, commit, y push.","seis")
f("Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.","exacto")
f("En el siguiente video: cómo funciona una sesión de Claude Code, y qué recuerda.","siguiente",golpe="opinion")

sub=[("GitHub","Guit jab"),("github","guit jab"),("gitignore","guit ignor"),("Git","Guit"),("git","guit"),("commit","comit"),("push","push"),("init","init"),("config","config"),("global","glóbal"),("user","iúser"),("name","neim"),("email","imeil"),("status","estatus"),("log","log"),("oneline","uan lain"),("gh","ge hache"),("Add","Ad"),("Commit","Comit"),("Push","Push"),("Private","Práibet"),("Source","Sors"),("clone","clon"),("repo","ripo"),("create","crieit"),("auth","oz"),("login","login"),("private","práibet"),("source","sors"),("env","e ene uve"),("apt","ápt"),("sudo","sudo"),("install","instol"),("version","versión"),("eco","eco"),("Claude","Clod"),("claude","clod"),("cd","ce de"),("add","ad"),("txt","te equis te"),("Mac","Mac"),("Windows","Güindous"),("Debian","Débian"),("HTTPS","a che te te pe ese"),("main","mein")]
out=[]
for t,c,k in F:
    assert c.lower() in t.lower(),(c,t)
    d=t
    for a,b in sub: d=re.sub(r'(?<![A-Za-zÁÉÍÓÚáéíóúñÑ])'+re.escape(a)+r'(?![A-Za-zÁÉÍÓÚáéíóúñÑ])',b,d)
    x={"texto":t,"clave":c}
    if d!=t: x["dicho"]=d
    x.update(k); out.append(x)
g["frases"]=out; g["titulo"]="Guardar tu trabajo en GitHub: tu copia de seguridad"
json.dump(g,open(P,"w"),ensure_ascii=False,indent=2)
w=sum(len(t.split()) for t,_,_ in F); print(len(F),"frases",w,"palabras",round(w/160,1),"min a 160 pal/min")
with open(P.replace("guion.json","guion-lectura.md"),"w") as fh:
    fh.write("# Video 8: Guardar tu trabajo en GitHub (para principiante absoluto): guion para leer\n\n")
    for t,c,k in F:
        if k.get("capitulo"): fh.write(f"\n## {k['capitulo']}\n\n")
        fh.write(t+"\n\n")
