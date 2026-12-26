import json,glob
P=glob.glob("/home/osito/Vídeos/VIRAL-1-CLIC/CODE ART/proyectos/*curso-code-01-*")[0]+"/guion.json"
g=json.load(open(P)); F=[]
def f(t,c,**k): F.append((t,c,k))
# 1
f("Claude Code es Claude, pero con manos.","manos",capitulo="Lo que vas a lograr",hook=True,golpe="opinion")
f("Puede leer tus archivos, escribir código y ejecutar comandos en tu computadora.","comandos",hook=True,golpe="dato")
f("Hoy entiendes qué es, para qué sirve y qué no es.","sirve",hook=True,golpe="contraste")
f("Y lo vemos sin cosas ocultas: costos, riesgos y límites.","ocultas")
# 2
f("Imagina un arquitecto al que le hablas por teléfono.","teléfono",capitulo="Chat contra Claude Code")
f("Te da ideas, pero no ve tu obra.","obra",golpe="contraste")
f("Eso es Claude en el chat: no ve tu computadora.","computadora",golpe="dato")
f("Claude Code es ese mismo arquitecto, parado en tu obra, con casco y herramientas.","casco",golpe="opinion")
f("Ve tus carpetas, lee tus archivos y hace los cambios por ti.","carpetas")
# 3
f("La documentación oficial lo resume en cuatro verbos.","cuatro",capitulo="Qué puede hacer",golpe="dato")
f("Leer tu proyecto.","Leer")
f("Editar archivos.","Editar")
f("Ejecutar comandos.","Ejecutar")
f("Y conectarse con tus otras herramientas.","conectarse")
f("Los técnicos le llaman a esto una herramienta «agéntica»: no solo responde, también actúa, paso a paso.","agéntica",golpe="dato")
# 4
f("Cuando le pides algo, Claude repite un ciclo.","ciclo",capitulo="Cómo trabaja")
f("Paso uno: juntar información. Lee archivos y busca lo que necesita.","información")
f("Paso dos: actuar. Cambia archivos o corre un comando.","actuar")
f("Paso tres: verificar. Corre una prueba para ver si funcionó.","verificar",golpe="dato")
f("Es como un cocinero que prueba la sopa antes de servirla.","sopa",golpe="opinion")
f("Y tú puedes detenerlo en cualquier momento.","detenerlo",golpe="contraste")
# 5
f("Un ejemplo, dibujado: tienes una carpeta con tu página web.","ejemplo",capitulo="Un ejemplo")
f("Tú preguntas: «¿Por qué no carga mi página?»","carga")
f("Claude lee los archivos, encuentra el error en una sola línea y la corrige.","línea",golpe="dato")
f("Corre la prueba, y te muestra qué cambió.","muestra")
f("Tú lo revisas, y apruebas o rechazas.","apruebas",golpe="opinion")
# 6
f("¿Dónde se usa? En la terminal, en tu editor de código, en una app de escritorio o en el navegador.","terminal",capitulo="Dónde se usa",golpe="dato")
f("La terminal es una ventana donde das órdenes escribiendo, en vez de tocar botones.","órdenes")
f("Un editor de código es como un procesador de texto, pero para programas.","procesador")
f("En este curso usaremos VS Code, que es un editor, junto con su terminal.","VS Code")
f("Todas funcionan con el mismo motor: lo que aprendas en una sirve en las demás.","motor",golpe="dato")
# 7
f("Para usarlo necesitas una suscripción de pago de Claude, o una cuenta de desarrollador de Anthropic.","suscripción",capitulo="Qué necesitas",golpe="dato")
f("El plan gratis de Claude no alcanza para esto.","gratis",golpe="contraste")
f("Los costos y los límites los vemos con calma en el siguiente video.","costos")
# 8
f("Ahora, lo que Claude Code no es.","Ahora",capitulo="Lo que no es")
f("No es magia: puede equivocarse, y se equivoca con total seguridad.","magia",golpe="contraste")
f("No es piloto automático: te pide permiso antes de hacer cambios importantes.","piloto",golpe="dato")
f("No es gratis: usa los límites de tu plan, o cobra por lo que gastas.","límites")
f("Y no piensa por ti: si no sabes qué quieres construir, él tampoco lo sabe.","tampoco",golpe="opinion")
f("Por eso aprenderás a pedir, a revisar y a probar.","revisar")
# 9
f("Un dato que casi nadie cuenta: lo que escribes viaja cifrado a los servidores de Anthropic.","cifrado",capitulo="Lo que cuidar",golpe="dato")
f("Y también lo que Claude lee de tus archivos para poder trabajar.","lee")
f("Por eso, nunca le des claves, contraseñas ni datos privados.","claves",golpe="opinion")
f("En los planes personales, si permites que mejoren sus modelos con tus datos, los guardan hasta cinco años.","cinco",golpe="contraste")
f("Si no lo permites, treinta días. Eso se cambia en tus ajustes de privacidad.","treinta")
# 10
f("Entonces, ¿para qué sirve?","sirve",capitulo="Para qué sirve")
f("Para entender un proyecto que no conoces.","entender")
f("Para corregir errores y escribir pruebas.","errores")
f("Para crear funciones nuevas, y hasta páginas completas.","páginas",golpe="dato")
f("Y para el día a día: ordenar carpetas, renombrar archivos, automatizar lo repetido.","automatizar")
# 11
f("En este curso vamos a usarlo de verdad.","verdad",capitulo="Lo que vamos a construir")
f("Construiremos, módulo por módulo, una plataforma de cursos en línea.","plataforma",golpe="dato")
f("Con cursos gratis y de pago, y cada lección con su video, su texto, y su PDF y su EPUB para descargar.","EPUB",golpe="dato")
f("La haremos con Django, un conjunto de herramientas de Python para crear páginas web.","Django")
f("Y con Claude Code como tu compañero de trabajo.","compañero")
# 11b
f("Así será el camino.","camino",capitulo="El camino del curso")
f("Primero, instalarlo y usarlo con seguridad.","instalarlo")
f("Después, su memoria y sus reglas.","memoria")
f("Luego, el trabajo profesional: pruebas, cambios y revisiones.","pruebas",golpe="dato")
f("Más adelante, sus herramientas extra: comandos propios, ayudantes y automatizaciones.","ayudantes")
f("Y al final, el proyecto completo, publicado en internet.","internet",golpe="opinion")
# 12
f("Una regla para todo el curso: Claude propone, y tú decides.","decides",capitulo="Lo que no cambia",golpe="opinion")
f("Claude escribe rápido. Tú eres quien entiende y se hace responsable.","responsable")
# 13
f("Tu práctica de hoy: decidir qué quieres construir.","práctica",capitulo="Tu práctica",golpe="dato")
f("Escribe en una frase el proyecto que te gustaría tener.","frase")
f("Y anota tres tareas que le pedirías a Claude Code.","tres",golpe="dato")
f("No importa si no sabes cómo se hacen: de eso trata el curso.","curso")
f("En el siguiente video: los planes, los costos y los límites, sin cosas ocultas.","siguiente",golpe="opinion")

sub=[("VS Code","ve ese cod"),("Django","Yango"),("PDF","pe de efe"),("EPUB","i pab"),("Anthropic","Antrópic"),("Claude","Clod"),("Cowork","Cauwork"),("claude.ai","clod punto a i")]
out=[]
for t,c,k in F:
    assert c in t,(c,t)
    d=t
    for a,b in sub: d=d.replace(a,b)
    x={"texto":t,"clave":c}
    if d!=t: x["dicho"]=d
    x.update(k); out.append(x)
g["frases"]=out; g["titulo"]="Curso Code 01: qué es Claude Code y qué no es"
json.dump(g,open(P,"w"),ensure_ascii=False,indent=2)
w=sum(len(t.split()) for t,_,_ in F); print(len(F),"frases",w,"palabras",round(w/145,1),"min")
