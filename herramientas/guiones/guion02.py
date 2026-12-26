import json,glob
P=glob.glob("/home/osito/Vídeos/VIRAL-1-CLIC/CODE ART/proyectos/*curso-code-02-*")[0]+"/guion.json"
g=json.load(open(P)); F=[]
def f(t,c,**k): F.append((t,c,k))
# 1
f("Claude Code no tiene un solo precio: tiene dos formas de cobrar.","cobrar",capitulo="Lo que vas a lograr",hook=True,golpe="contraste")
f("Si las confundes, puedes pagar de más sin darte cuenta.","confundes",hook=True,golpe="dato")
f("Hoy entiendes los planes, los costos y los límites, con los números oficiales.","números",hook=True)
f("Y con fecha: esto es lo que dicen las páginas oficiales a fines de diciembre de 2026.","fecha")
# 2
f("Forma uno: una suscripción. Pagas un precio fijo al mes y recibes un cupo de uso.","suscripción",capitulo="Las dos formas de pagar")
f("Forma dos: pago por uso. Pagas por lo que gastas, como el medidor de la luz.","luz",golpe="opinion")
f("La suscripción es predecible. El pago por uso, no.","predecible",golpe="contraste")
f("Para aprender, lo más sencillo es la suscripción.","sencillo")
# 3
f("Los planes personales de Claude son cuatro: Gratis, Pro, Max y Ultra.","cuatro",capitulo="Los planes")
f("El plan gratis cuesta cero, pero no incluye Claude Code.","incluye",golpe="dato")
f("Pro cuesta veinte dólares al mes, o diecisiete si pagas el año completo.","Pro")
f("Max cuesta cien dólares al mes, y da cinco veces el uso de Pro.","Max",golpe="dato")
f("Ultra cuesta doscientos dólares al mes, para quien trabaja todo el día con Claude Code.","Ultra")
f("Son precios de la página oficial, en dólares y sin impuestos. En tu país pueden variar.","país")
# 4
f("Un detalle importante: Claude y Claude Code comparten el mismo cupo.","cupo",capitulo="Un solo cupo",golpe="dato")
f("Lo que conversas en la web, en el celular, en la terminal o en VS Code, todo gasta del mismo lugar.","lugar")
f("Si chateas mucho en la mañana, te queda menos para programar en la tarde.","mañana",golpe="contraste")
# 5
f("Los límites son de dos tipos.","tipos",capitulo="Los límites")
f("Uno: la sesión de cinco horas. Empieza cuando mandas tu primer mensaje, y se reinicia cinco horas después.","sesión")
f("Dos: el límite semanal, que se reinicia una vez por semana.","semanal")
f("Cuánto te dura el cupo depende del modelo, del largo de la conversación y del tamaño de tus archivos.","modelo",golpe="dato")
f("Claude te avisa cuando te acercas, y puedes mirar tu uso en tus ajustes.","avisa")
# 6
f("¿Y si llegas al límite? No se rompe nada: tienes cuatro caminos.","caminos",capitulo="Cuando llegas al límite")
f("Uno: esperar a que se reinicie.","esperar")
f("Dos: subir de plan.","subir")
f("Tres: activar los créditos de uso. Sigues trabajando y pagas solo lo extra.","créditos",golpe="dato")
f("Cuatro: usar una cuenta de la Consola, que cobra por uso.","Consola")
f("Mi consejo: si activas créditos, ponles un tope mensual.","tope",golpe="opinion")
# 7
f("Ahora, la trampa que casi nadie cuenta.","trampa",capitulo="La trampa oculta",golpe="contraste")
f("Si en tu computadora existe una variable llamada ANTHROPIC API KEY, Claude Code usa esa clave.","variable")
f("Y entonces cobra por uso, en vez de usar tu suscripción.","suscripción",golpe="dato")
f("Es decir, pagarías tu plan, y además el uso.","además",golpe="contraste")
f("En el video de instalación aprenderás a comprobarlo, en un solo comando.","comprobarlo")
# 8
f("¿Y cuánto cuesta por uso? Depende de cuánto trabajes.","trabajes",capitulo="Cuánto cuesta por uso")
f("La documentación oficial da un promedio de empresas: unos trece dólares por persona, por día de trabajo.","trece",golpe="dato")
f("Y menos de treinta dólares al día, para nueve de cada diez personas.","treinta")
f("Es un promedio de empresas, no una promesa para ti.","promesa",golpe="opinion")
f("Tu gasto depende del modelo, del tamaño de tu proyecto y de cuántas tareas pides a la vez.","tamaño")
# 9
f("Para gastar menos, hay que entender una cosa: lo que más gasta es el contexto.","contexto",capitulo="Cómo gastar menos",golpe="dato")
f("Cada mensaje arrastra la conversación que ya llevas.","arrastra",golpe="dato")
f("Primero: usa el comando barra clear cuando cambies de tarea.","clear",golpe="contraste")
f("Segundo: para tareas sencillas, elige un modelo más ligero, como Sonnet.","ligero")
f("Tercero: mira tu uso con el comando barra usage.","usage",golpe="dato")
f("Cuarto: apaga las conexiones extra que no necesitas.","conexiones")
f("Todo esto lo veremos con calma más adelante en el curso.","calma")
# 10
f("Entonces, ¿qué plan elegir? Mi consejo para este curso.","elegir",capitulo="Qué plan elegir",golpe="opinion")
f("Empieza con Pro, el de veinte dólares.","Empieza")
f("Si chocas con el límite seguido, sube a Max.","chocas",golpe="dato")
f("Y no pagues el año completo hasta probarlo un mes.","probarlo",golpe="opinion")
# 11
f("Los precios y los límites cambian con el tiempo.","cambian",capitulo="Lo que no cambia")
f("Antes de pagar, mira siempre la página oficial de precios.","oficial")
f("Y recuerda: Claude propone, y tú decides, también con tu dinero.","dinero",golpe="opinion")
# 12
f("Tu práctica de hoy: conocer tu plan y tus límites.","práctica",capitulo="Tu práctica",golpe="dato")
f("Abre los ajustes de Claude, en la sección de uso, y anota tu plan.","ajustes")
f("Escribe cuánto dinero puedes gastar al mes, como máximo.","máximo",golpe="dato")
f("Y decide qué forma de pago te conviene.","conviene")
f("Si aún no tienes un plan, solo anota cuál elegirás.","elegirás")
f("En el siguiente video: instalamos todo en Debian, Node, Git, VS Code y Claude Code.","siguiente",golpe="opinion")

sub=[("VS Code","ve ese cod"),("ANTHROPIC API KEY","antrópic a pe i quei"),("Anthropic","Antrópic"),("Claude","Clod"),("Debian","Débian"),("Node","Nod"),("Git","Guit"),("Sonnet","Sónet"),("Max","Maks"),("Ultra","Últra"),("Pro","Pro"),("barra clear","barra clíar"),("barra usage","barra yúsach")]
out=[]
for t,c,k in F:
    assert c in t,(c,t)
    d=t
    for a,b in sub: d=d.replace(a,b)
    x={"texto":t,"clave":c}
    if d!=t: x["dicho"]=d
    x.update(k); out.append(x)
g["frases"]=out; g["titulo"]="Curso Code 02: planes, costos y límites"
json.dump(g,open(P,"w"),ensure_ascii=False,indent=2)
w=sum(len(t.split()) for t,_,_ in F); print(len(F),"frases",w,"palabras",round(w/145,1),"min")
