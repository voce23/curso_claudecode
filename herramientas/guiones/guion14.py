import json,glob,re
P=glob.glob("/home/osito/Vídeos/VIRAL-1-CLIC/CODE ART/proyectos/*curso-code-14-*")[0]+"/guion.json"
g=json.load(open(P)); F=[]
def f(t,c,**k): F.append((t,c,k))
# 1
f("Si Claude a veces parece olvidar lo que le dijiste, este video es para ti.","olvidar",capitulo="Para quién es este video",hook=True,golpe="contraste")
f("Hoy entiendes qué es una sesión, cuánto recuerda Claude, y cómo ordenarla, limpiarla, o continuarla otro día.","sesión",hook=True,golpe="dato")
f("Son solo tres comandos. Y los vas a probar tú mismo, paso a paso.","comandos",hook=True)
f("Los comandos están en un archivo de texto, debajo del video.","archivo")
# 2
f("Imagina una mesa de trabajo. Sobre ella está todo lo que Claude tiene a la vista.","mesa",capitulo="Qué vamos a ver",golpe="contraste")
f("Piensa en tu escritorio: si lo llenas de papeles, ya no encuentras nada. A Claude le pasa lo mismo.","escritorio",golpe="opinion")
f("Tu conversación, los archivos que leyó, y las instrucciones del proyecto. Eso se llama el contexto.","contexto",golpe="dato")
f("Y una sesión es una conversación completa: desde que abres Claude, hasta que sales.","conversación",golpe="opinion")
f("Todo lo que Claude lee o escribe ocupa un pedazo de la mesa: tus mensajes, sus respuestas, y cada archivo que abre.","pedazo",golpe="dato")
f("La mesa tiene un tamaño. Si se llena, Claude trabaja peor, y se le olvidan cosas.","tamaño",golpe="dato")
f("Por eso hay tres movimientos: ver cuánto espacio queda, ordenar la mesa, o limpiarla del todo.","movimientos",golpe="opinion")
f("En las sesiones cortas casi nunca pasa nada. Pero en las largas, conviene saber qué hacer.","largas",golpe="opinion")
f("Y un cuarto: volver mañana a la misma mesa, tal como la dejaste.","mañana",golpe="dato")
# 3
f("Necesitas tres cosas.","tres",capitulo="Lo que necesitas")
f("Uno: Claude Code funcionando, como en el video cinco.","funcionando")
f("Dos: una carpeta para practicar. Sirve la de tu proyecto, o una nueva.","carpeta",golpe="opinion")
f("Y tres: unos quince minutos. Los menús de Claude cambian con las versiones, así que si ves algo distinto, es normal.","versiones",golpe="dato")
# 4
f("Primer paso: abrir una sesión y decirle algo.","abrir",capitulo="Primer paso: abrir una sesión",golpe="contraste")
f("Entra a tu carpeta, y escribe: claude, un espacio, dos guiones seguidos, permission, guion, mode, un espacio, manual.","manual",golpe="dato")
f("Fíjate en la carpeta donde estás: Claude solo trabaja con lo que hay en ella.","Fíjate")
f("Ahora escribe: Estoy pensando en el número cinco cinco uno nueve. Responde solo: Entendido.","pensando",golpe="opinion")
f("Qué debes ver: Claude responde: Entendido. Ese número ya está sobre la mesa.","Entendido",golpe="dato")
# 5
f("Segundo paso: mirar la mesa.","mirar",capitulo="Segundo paso: ver el contexto",golpe="contraste")
f("Escribe: barra, context, y pulsa Enter.","context",golpe="dato")
f("Qué debes ver: un cuadro de colores, y una lista de lo que ocupa espacio: las instrucciones de Claude, sus herramientas, los mensajes, y el espacio libre.","cuadro",golpe="opinion")
f("Mira la fila que dice Messages, o mensajes: es lo que ocupa tu conversación. Ahora es muy poco.","Messages",golpe="dato")
f("Y mira la fila del espacio libre: ahí está casi toda la mesa.","fila",golpe="opinion")
f("Arriba aparece cuánto usaste, por ejemplo, veinticinco mil de un millón. Esas unidades se llaman tokens: pedacitos de texto.","tokens",golpe="dato")
f("Los números en tu pantalla serán distintos, porque dependen de tu cuenta y de tu versión. Lo importante es el porcentaje.","porcentaje",golpe="opinion")
f("En una sesión nueva casi toda la mesa está libre. La conversación se va llenando poco a poco.","libre")
f("Cuando la parte de los mensajes crezca mucho, es la hora de pensar en ordenar la mesa.","crezca",golpe="dato")
# 6
f("Tercer paso: comprobar que recuerda.","recuerda",capitulo="Tercer paso: comprobar la memoria",golpe="contraste")
f("Escribe: ¿En qué número estoy pensando? Responde en una línea.","número",golpe="dato")
f("Qué debes ver: Claude contesta cinco cinco uno nueve. Dentro de una misma sesión, sí recuerda.","contesta",golpe="opinion")
f("Esto parece obvio, pero es la base de todo: mientras la conversación siga abierta, Claude la tiene a la vista.","obvio",golpe="dato")
# 7
f("Cuarto paso: ordenar la mesa con compact.","ordenar",capitulo="Cuarto paso: /compact",golpe="contraste")
f("Escribe: barra, compact, y Enter.","compact",golpe="dato")
f("Qué debes ver: un aviso que dice Compacted, que significa: compactado. Claude resumió la conversación.","Compacted",golpe="opinion")
f("Es como ordenar la mesa: guardas lo importante en una nota corta, y quitas el desorden.","nota",golpe="dato")
f("Pregúntale otra vez: ¿En qué número estoy pensando? Verás que todavía lo sabe.","todavía",golpe="opinion")
f("Pero ojo: un resumen siempre pierde detalles. Por eso, antes de compactar, escribe las decisiones importantes, para que no se pierdan.","detalles",golpe="dato")
f("También puedes decirle qué conservar: escribe compact, un espacio, y una instrucción, como: conserva las decisiones sobre el proyecto.","instrucción",golpe="opinion")
f("Claude también compacta solo cuando la mesa está casi llena. Tú puedes adelantarte cuando veas que el contexto va muy alto.","solo",golpe="opinion")
f("Si después de compactar notas que olvidó algo importante, simplemente repítelo. No es grave.","repítelo",golpe="dato")
# 8
f("Quinto paso: limpiar la mesa con clear.","limpiar",capitulo="Quinto paso: /clear",golpe="contraste")
f("Escribe: barra, clear, y Enter.","clear",golpe="dato")
f("Qué debes ver: la pantalla se limpia, y empieza una conversación nueva, con la mesa vacía.","vacía",golpe="opinion")
f("Piensa en clear como abrir una hoja en blanco: lo anterior sigue guardado, pero Claude ya no lo tiene a la vista.","hoja",golpe="dato")
f("Pregúntale una vez más: ¿En qué número estoy pensando?","vez",golpe="dato")
f("Qué debes ver: ahora no lo sabe. Te dirá que no puede adivinarlo, y se inventará un número. La mesa estaba vacía.","adivinarlo",golpe="opinion")
f("Compara los dos resultados. Ver con tus propios ojos cómo olvida, vale más que cualquier explicación.","Compara",golpe="dato")
f("Usa clear cuando cambies de tema. Una mesa limpia da mejores respuestas, y gasta menos.","tema",golpe="dato")
f("Y no te preocupes: la conversación anterior se guarda, y puedes volver a ella con barra, resume.","guarda",golpe="opinion")
f("Esas conversaciones se guardan sin cifrar, por unos días: lo mismo que viste en el video siete.","cifrar",golpe="dato")
# 9
f("Sexto paso: volver otro día.","volver",capitulo="Sexto paso: continuar otro día",golpe="contraste")
f("Para salir de Claude, escribe: barra, exit.","exit",golpe="dato")
f("Para volver a la última conversación de esa carpeta, escribe: claude, un espacio, dos guiones seguidos, continue.","continue",golpe="opinion")
f("Claude recupera la conversación, tal como la dejaste. Si no pones continue, empiezas una sesión nueva, y esa no recuerda nada.","nueva",golpe="dato")
f("Esto sirve mucho: puedes empezar un trabajo hoy, y terminarlo mañana, sin explicar todo otra vez.","terminarlo",golpe="opinion")
f("Cada carpeta tiene sus propias conversaciones. Así no se mezclan los proyectos.","propias",golpe="dato")
f("Y si quieres elegir entre varias conversaciones, usa dos guiones, resume, y verás una lista.","lista",golpe="opinion")
# 10
f("Hay algo más que conviene saber: la sesión no es la memoria permanente.","permanente",capitulo="Lo que la sesión no es",golpe="contraste")
f("Lo que quieres que Claude recuerde siempre, en cada sesión, va en un archivo del proyecto. Lo veremos en el siguiente video.","siempre",golpe="dato")
f("Piénsalo así: la sesión es la mesa, y el archivo del proyecto es el cuaderno que se queda guardado de un día a otro.","cuaderno",golpe="opinion")
f("Y mientras tanto, cuidado: todo lo que escribes en una sesión se guarda en tu computadora.","guarda",golpe="opinion")
f("Por eso, nunca pegues contraseñas ni claves en la conversación. Tampoco el contenido del punto env.","contraseñas",golpe="dato")
# 11
f("Y ahora, cuatro buenos hábitos.","hábitos",capitulo="Buenos hábitos",golpe="contraste")
f("Uno: una tarea por sesión. Cuando cambies de tema, usa clear.","tarea",golpe="dato")
f("Dos: mira el contexto de vez en cuando, sobre todo en sesiones largas.","largas",golpe="opinion")
f("Tres: antes de compactar, apunta las decisiones importantes en un archivo.","apunta",golpe="dato")
f("Y cuatro: si Claude se vuelve lento, o se olvida de cosas, es señal de que la mesa está llena.","señal",golpe="opinion")
f("Un último hábito: antes de cerrar una sesión larga, pídele a Claude que resuma lo hecho. Así, mañana empiezas sabiendo dónde quedaste.","resuma",golpe="dato")
# 12
f("Si algo sale mal, respira. Ninguno de estos comandos borra tus archivos.","respira",capitulo="Si algo sale mal")
f("Si Claude se ve muy lento, no es que esté roto: quizá la mesa está llena. Mira primero el contexto.","lento",golpe="dato")
f("Si no aparece el comando context, o compact, tu versión de Claude es muy vieja. Actualízala, como en el video tres.","aparece",golpe="dato")
f("Si limpiaste una conversación por error, usa resume, y búscala en la lista.","error",golpe="opinion")
f("Si algo no se arregla, copia el mensaje exacto y compártelo en los comentarios.","comentarios")
# 13
f("Resumen: la sesión es una mesa de trabajo, context la mira, compact la ordena, clear la limpia, y continue vuelve a la de ayer.","Resumen",capitulo="Tu práctica",golpe="dato")
f("Tu práctica, paso uno: abre Claude y dile un número.","uno",golpe="opinion")
f("Paso dos: mira la mesa con barra context.","dos")
f("Paso tres: ordénala con compact, y comprueba que aún recuerda.","tres",golpe="dato")
f("Paso cuatro: límpiala con clear, y comprueba que ya no recuerda.","cuatro")
f("Y paso cinco: sal, y vuelve con claude continue, y mira qué recuerda.","cinco",golpe="opinion")
f("Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.","exacto")
f("Recuerda: no hace falta que te salga a la primera. Repetir el ejercicio es parte de aprender.","Recuerda",golpe="dato")
f("En el siguiente video: el archivo claude punto m d, la memoria del proyecto.","siguiente",golpe="opinion")

sub=[("claude","clod"),("Claude","Clod"),("permission","pérmishon"),("mode","mod"),("context","cóntext"),("compact","cómpact"),("Compacted","Cómpacted"),("clear","clíar"),("resume","rizúm"),("continue","contínyu"),("exit","éxit"),("tokens","tóquens"),("Git","Guit"),("txt","te equis te"),("md","eme de"),("env","env"),("version","versión"),("Debian","Débian")]
out=[]
for t,c,k in F:
    assert c.lower() in t.lower(),(c,t)
    d=t
    for a,b in sub: d=re.sub(r'(?<![A-Za-zÁÉÍÓÚáéíóúñÑ0-9])'+re.escape(a)+r'(?![A-Za-zÁÉÍÓÚáéíóúñÑ0-9])',b,d)
    x={"texto":t,"clave":c}
    if d!=t: x["dicho"]=d
    x.update(k); out.append(x)
g["frases"]=out; g["titulo"]="Cómo funciona una sesión: contexto, /clear y /compact"
json.dump(g,open(P,"w"),ensure_ascii=False,indent=2)
w=sum(len(t.split()) for t,_,_ in F); print(len(F),"frases",w,"palabras",round(w/160,1),"min a 160 pal/min")
with open(P.replace("guion.json","guion-lectura.md"),"w") as fh:
    fh.write("# Video 14: Cómo funciona una sesión: contexto, /clear y /compact (para principiante absoluto): guion para leer\n\n")
    for t,c,k in F:
        if k.get("capitulo"): fh.write(f"\n## {k['capitulo']}\n\n")
        fh.write(t+"\n\n")
