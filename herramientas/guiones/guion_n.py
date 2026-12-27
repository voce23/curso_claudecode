# Construye guion.json de un video del curso desde su guion-lectura.md (frase por línea; cada «## capítulo» marca su primera frase).
# Uso: python3 -I guion_n.py <NN> "<título>"
import json,glob,re,sys
NN=sys.argv[1]; TIT=sys.argv[2]
D=glob.glob(f"/home/osito/Vídeos/VIRAL-1-CLIC/CODE ART/proyectos/*curso-code-{NN}-*")[0]
P=D+"/guion.json"
g=json.load(open(P))
sub=[("Template Syntax Error","Témplet síntax érror"),("Template Does Not Exist","Témplet dos not igsíst"),("Invalid block tag static","Invalid bloc tag estátic"),("extends must be the first tag","ecstends most bi de ferst tag"),("STATICFILES_DIRS","estátic fáils dirs"),("STATIC_URL","estátic iu erre ele"),("STATIC_ROOT","estátic rut"),("BASE_DIR","beis dir"),("collectstatic","colect estátic"),("findstatic","faind estátic"),("ciento treinta y dos static files copied","ciento treinta y dos estátic fáils cópid"),("staticfiles","estátic fáils"),("load static","loud estátic"),("extends","ecstends"),("endblock","end bloc"),("block","bloc"),("static","estátic"),("DIRS","dirs"),("TEMPLATES","témplets"),("templates","témplets"),("CSS","ce ese ese"),("css","ce ese ese"),("svg","ese ve ge"),("Found","Faund"),("mkdir","em ka dir"),("img","i eme ge"),("Shift","Chíft"),("estilos punto ce ese ese","estilos punto ce ese ese"),("TemplateDoesNotExist","Témplet dás nat igsíst"),("NoReverseMatch","No rivérs match"),("Reverse for acerca not found","Rivérs for acerca not faund"),("connection refused","conécshon rifiúsd"),("Page not found","Peich not faund"),("INSTALLED_APPS","instolt aps"),("app_name","ap neim"),("nombre_sitio","nombre sitio"),("test_paginas","test paginas"),("HTML","hache te eme ele"),("html","hache te eme ele"),("systemctl","sistem ce te ele"),("postgresql","postgres ese cu ele"),("enable","enéibol"),("start","estart"),("Render","Rénder"),("render","rénder"),("request","riquést"),("Include","Inclúd"),("include","inclúd"),("Path","Pat"),("path","pat"),("views","viuz"),("client","cláient"),("get","guet"),("href","jref"),("System check identified no issues","Sístem chec aidéntifaid no ishus"),("No module named django","No módiul néimd yango"),("Error, that port is already in use","Error, dat port is olredi in ius"),("Invalid HTTP_HOST header","Invalid eich ti ti pi jost jéder"),("UndefinedValueError","ándefaind válius error"),("SECRET_KEY not found","sícret qui not faund"),("ALTER ROLE cursosia CREATEDB","olter rol cursosia crit de be"),("AUTH_USER_MODEL","ot iúser módel"),("ALLOWED_HOSTS","aláud josts"),("SECRET_KEY","sícret qui"),("DEBUG","dibag"),("True","tru"),("makemigrations","meik maigréishons"),("migrate","máigreit"),("runserver","ranserver"),("startproject","estart proyect"),("startapp","estart ap"),("django-admin","yango admin"),("manage","mánach"),("decouple","dicúpol"),("pytest","paitest"),("passed","past"),("Applying","Aplaying"),("Create model","Crit módel"),("AbstractUser","ábstract iúser"),("settings","séttings"),("urls","iu erre eles"),("config","cónfig"),("check","chec"),("Starting development server","Estarting divélopment sérver"),("password authentication failed","pásword ozentiqueishon feild"),("permission denied to create database","permishon dinaid tu crieit dateibeis"),("psql","pe ese cu ele"),("python","páiton"),("git","guit"),("freeze","frís"),("activate","áctivéit"),("venv","ve en ve"),("pip","pip"),("install","instol"),("tag","tag"),("status","estatus"),("add","ad"),("localhost","lócal jost"),("cursosia","cursosia"),("YouTube","Yutiub"),("docs","doks"),("PLAN","plan"),("Would you like to proceed","Wud iu laic tu prosíd"),("Yes, and use auto mode","Yes, and iuz áuto mod"),("Yes, manually approve edits","Yes, mánuali aprúv édits"),("Tell Claude what to change","Tel Clod guat tu cheinch"),("plan mode on","plan mod on"),("manual mode on","mánual mod on"),("accept edits on","axépt édits on"),("plan mode","plan mod"),("md5sum","eme de cinco sum"),("Shift","Chíft"),("accept","axépt"),("edits","édits"),("auto","áuto"),("py","pe i"),("test","test"),("requisitos","requisitos"),("initialization","inishialisheishon"),("claude","clod"),("Claude","Clod"),("permission","pérmishon"),("mode","mod"),("context","cóntext"),("clear","clíar"),("resume","rizúm"),("exit","éxit"),("Git","Guit"),("txt","te equis te"),("md","eme de"),("env","en ve"),("init","ínit"),("memory","mémori"),("hook","juk"),("markdown","márcdaun"),("PostgreSQL","Postgres ese cu ele"),("Python","Páiton"),("Django","Yango"),("Visual Studio Code","Visual Estudio Coud"),("mkdir","em ka dir"),("cd","ce de"),("ls","ele ese"),("Linux","Línux"),("stack","estac"),("commit","comit"),("Enter","énter"),("Demo","Démo"),("Listo","Listo"),("version","versión"),("Debian","Débian"),("Control","Control"),("video","video")]
STOP=set("para esta este esto cuando como cada todo todos todas desde hasta entre sobre antes después donde porque tiene tienes puede puedes hace haces solo sola solos están estás quiere quieres siempre ahora nunca nueva nuevo mismo misma aquí allí otra otro cosas cosa".split())
L=[ln.strip() for ln in open(D+"/guion-lectura.md",encoding="utf-8").read().splitlines()]
F=[];cap=None
for ln in L:
    if not ln or ln.startswith("# "): continue
    if ln.startswith("## "): cap=ln[3:]; continue
    F.append([ln,cap]); cap=None
def clave(t):
    ws=[w for w in re.findall(r"[A-Za-zÁÉÍÓÚáéíóúñÑ]{5,}",t) if w.lower() not in STOP]
    return max(ws,key=len) if ws else re.findall(r"[A-Za-zÁÉÍÓÚáéíóúñÑ]+",t)[0]
gol=["dato","opinion","contraste"];ig=0;out=[]
for i,(t,c) in enumerate(F):
    k=clave(t); assert k.lower() in t.lower()
    d=t
    for a,b in sub: d=re.sub(r'(?<![A-Za-zÁÉÍÓÚáéíóúñÑ0-9])'+re.escape(a)+r'(?![A-Za-zÁÉÍÓÚáéíóúñÑ0-9])',b,d)
    x={"texto":t,"clave":k}
    if d!=t: x["dicho"]=d
    if c: x["capitulo"]=c
    if i<3: x["hook"]=True
    if c or len(t.split())>=7:
        x["golpe"]="contraste" if c else gol[ig%3]; ig+= 0 if c else 1
    out.append(x)
g["frases"]=out; g["titulo"]=TIT; g["idioma"]="es"; g["reglaDeOro"]=True; g["formato"]="horizontal"; g["subtitulos"]="abajo"
g["voz"]={"estabilidad":0.25,"similitud":0.7,"estilo":0.55,"velocidad":1.08}
json.dump(g,open(P,"w"),ensure_ascii=False,indent=2)
w=sum(len(t.split()) for t,_ in F); print(len(F),"frases",w,"palabras",round(w/160,1),"min a 160 pal/min;",sum(1 for f in out if f.get("capitulo")),"capítulos;",sum(len(f.get("dicho",f["texto"])) for f in out),"letras")
