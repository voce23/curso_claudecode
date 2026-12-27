# Video 19: Tu primera página, con direcciones, vistas y plantillas (para principiante absoluto): guion para leer


## Para quién es este video

¿Quieres ver tu propia página funcionando en tu plataforma? Este video es para ti.

Hoy el cohete se va, y aparece una página que tú escribes.

No hace falta saber programar. Copias los archivos, y yo te explico qué hace cada uno.

Y los comandos y los archivos están en un documento de texto, debajo del video.


## Qué vamos a ver

Te acuerdas del restaurante del video nueve. Tú eras el cliente, el servidor web era el mesero, y Django era la cocina.

Hoy entramos a la cocina, y vemos que tiene tres partes.

La primera es la carta. Dice qué platos existen. En Django se llama el archivo de direcciones, o urls.

La segunda es el cocinero. Recibe el pedido, y prepara el plato. En Django se llama una vista.

Y la tercera es el plato servido. Es la página, con huecos para los datos. En Django se llama una plantilla.

Dirección, vista, y plantilla. Con esas tres piezas se construye cualquier página.

Y vas a conocer una cuarta palabra: app. Una app es una sección de tu proyecto, como una cocina más pequeña dentro de la cocina grande.


## Lo que necesitas

Necesitas cuatro cosas.

Uno: el proyecto del video dieciocho, funcionando.

Dos: PostgreSQL encendido. Si tu computadora se reinició, puede estar apagado. Más abajo te muestro cómo se enciende.

Tres: tu navegador.

Y cuatro: unos veinte minutos.


## Primer paso: crear la app

Primer paso: crear la app.

En la terminal, dentro de la carpeta lms, con el entorno activo, escribe: python manage punto py startapp paginas.

Qué debes ver: no dice nada, pero aparece una carpeta nueva, llamada paginas. Adentro hay varios archivos. Hoy usamos dos: views punto py, y una carpeta que vamos a crear nosotros.

Ahora hay que avisarle a Django que la app existe. Abre config, barra, settings punto py. En la lista INSTALLED_APPS, que significa aplicaciones instaladas, agrega una línea: comilla, paginas, comilla, y una coma.

Si te olvidas de este paso, es el error más común. Lo vemos al final.


## Segundo paso: la plantilla

Segundo paso: la plantilla, el plato servido.

Crea una carpeta dentro de paginas, llamada templates. Y adentro, otra carpeta, también llamada paginas. Quedan dos paginas: paginas, barra, templates, barra, paginas.

¿Por qué repetir el nombre? Porque Django junta las plantillas de todas las apps, y si dos tienen el mismo nombre, se confunden. Con el nombre de la app adelante, cada una tiene su lugar.

Ahora crea el archivo inicio punto html. Es una página web común: tiene un título, un lema, y un párrafo.

Fíjate en las dobles llaves: llave, llave, nombre_sitio, llave, llave. Eso es un hueco. Django lo va a llenar con un dato que le mande la vista. Así, la plantilla es siempre la misma, y los datos cambian.

Qué debes ver: un archivo de texto, con código HTML, como en el video diez.


## Tercer paso: la vista

Tercer paso: la vista, el cocinero.

Abre paginas, barra, views punto py. Borra lo que trae, y escribe una función llamada inicio.

Una función es una receta con nombre. Esta recibe el pedido, que se llama request, y devuelve el plato.

Adentro, primero prepara los datos: un diccionario con dos cosas. El nombre del sitio, Cursosia, y el lema, cursos en línea, a tu ritmo.

Y después, devuelve render, con tres cosas: el pedido, el nombre de la plantilla, y los datos.

Render significa: dibujar. Toma la plantilla, llena los huecos con los datos, y entrega la página lista.


## Cuarto paso: la dirección

Cuarto paso: la dirección, la carta.

Crea el archivo paginas, barra, urls punto py. Aquí va la lista de direcciones de la app.

Cada una es una línea con path. Path significa camino. Lleva tres cosas: la dirección, la vista que responde, y un apodo.

Para la página de inicio: comillas vacías, views punto inicio, y el apodo: inicio.

Las comillas vacías significan: la raíz del sitio, la dirección sin nada más.

El apodo sirve para que los enlaces no se rompan. Después lo usamos.

Arriba, agrega app_name igual a paginas. Es el apellido de las direcciones de esta app, para que no se mezclen con las de otras.

Y falta un último paso. Abre config, barra, urls punto py, y agrega una línea: path, comillas vacías, include, y entre paréntesis, paginas punto urls.

Include significa: incluye. Le dice al proyecto: las direcciones de la app paginas, también cuentan.


## Quinto paso: verla funcionando

Quinto paso: verla funcionando.

Escribe: python manage punto py runserver. Abre tu navegador, en 127 punto 0 punto 0 punto 1, dos puntos, 8000.

Qué debes ver: el cohete ya no está. Ahora aparece tu página: el título Cursosia, el lema, y un párrafo.

¿Por qué se fue el cohete? Es una página provisional. Django la muestra solo cuando no hay ninguna dirección configurada. En cuanto agregaste la tuya, ya no hace falta.

Este es el recorrido completo. El navegador pide la raíz. Django mira la carta, y encuentra: la vista inicio. El cocinero prepara los datos. Y la plantilla los recibe, y se convierte en página.


## Sexto paso: una segunda página

Sexto paso: una segunda página.

Ahora que conoces el camino, repítelo. Se hace en tres pasos, y siempre son los mismos.

Uno: la plantilla. Crea acerca punto html, con otro título y otro texto.

Dos: la vista. En views, otra función, llamada acerca, con su render.

Y tres: la dirección. En urls, otra línea: path, comillas, acerca, barra, comillas, views punto acerca, y el apodo: acerca.

Ahora conecta las dos páginas con enlaces. En la plantilla del inicio, escribe una etiqueta a, con href igual a: llave, porcentaje, url, comilla, paginas, dos puntos, acerca, comilla, porcentaje, llave.

Esa etiqueta se llama url. En vez de escribir la dirección a mano, usa el apodo. Si algún día cambias la dirección, los enlaces siguen funcionando.

Qué debes ver: en tu navegador, el enlace del inicio te lleva a acerca, y el de acerca, te devuelve al inicio.


## Séptimo paso: la página que no existe

Séptimo paso: una página que no existe.

Escribe en el navegador: 127 punto 0 punto 0 punto 1, dos puntos, 8000, barra, no, guion, existe.

Qué debes ver: Page not found, cuatrocientos cuatro. Te acuerdas del video nueve: es pedir un plato que no está en la carta.

Esta pantalla está en inglés, porque es técnica, y solo la ves tú, en tu computadora. Te muestra algo muy útil: la lista de direcciones que Django conoce. Admin, la raíz, y acerca.

Cuando una página no aparece, mira esa lista. Casi siempre, falta una línea, o está mal escrita.

Y a los visitantes de verdad les mostraremos una página amable. La haremos más adelante.


## Octavo paso: las pruebas

Octavo paso: las pruebas.

Ya sabes que una prueba automática revisa que todo funciona. Ahora agrega cinco, en tests, barra, test_paginas punto py.

Usan un navegador de mentira, llamado client. Con client punto get, pide una dirección, y mira la respuesta.

Las pruebas revisan que el inicio carga, que usa la plantilla correcta, que acerca carga, que los enlaces se apuntan entre sí, que los apodos dan las direcciones correctas, y que una dirección inexistente da cuatrocientos cuatro.

Escribe: python, guion m, pytest.

Qué debes ver: ocho passed. Las tres del video dieciocho, y las cinco nuevas. Todo en verde.


## Guardar tu trabajo

Hora de guardar.

Escribe git status. Aparecen la carpeta paginas y la prueba nueva. Después: git add, un espacio, punto, git commit con un mensaje, y git tag video guion diecinueve.

Y en la hoja del proyecto, claude punto m d, agregué la carpeta paginas a la estructura.

Todavía las páginas se ven simples, y repiten mucho código: cada plantilla escribe su propio título y su propio estilo. En el siguiente video lo resolvemos, con una plantilla común.


## Si algo sale mal

Si algo sale mal, respira. Estos son los errores de verdad que encontré.

Uno: TemplateDoesNotExist, paginas barra inicio punto html. Django no encuentra tu plantilla. Dos causas: la carpeta está en el lugar equivocado, o te olvidaste de agregar la app en INSTALLED_APPS. Revisa las dos.

Dos: NoReverseMatch, Reverse for acerca not found. En el enlace escribiste el apodo sin el apellido. Debe ser paginas, dos puntos, acerca.

Tres: connection refused, o conexión rechazada, al encender el servidor. PostgreSQL está apagado. Enciéndelo con: sudo systemctl start postgresql. Y si quieres que arranque solo, sudo systemctl enable postgresql.

Cuatro: Page not found en una dirección que sí existe. Mira la lista que muestra Django, y compara.

Cinco: escribes acerca sin la barra final, y el navegador te lleva solo a acerca con barra. No es un error: Django agrega la barra por ti.

Y seis: cambias un archivo, y la página no cambia. Revisa que guardaste. El servidor se reinicia solo al guardar Python, pero a veces conviene recargar el navegador, con Control y R.

Si algo no se arregla, copia el mensaje exacto y compártelo en los comentarios.


## Tu práctica

Resumen: una página nace de tres piezas: la dirección, que es la carta; la vista, que es el cocinero; y la plantilla, que es el plato.

Tu práctica, paso uno: crea la app paginas, y agrégala a INSTALLED_APPS.

Paso dos: escribe la plantilla inicio punto html, la vista inicio, y su dirección.

Paso tres: conecta las direcciones con include, y mira tu página en el navegador.

Paso cuatro: agrega la página acerca, y enlázalas con la etiqueta url.

Paso cinco: visita una dirección que no existe, y lee la lista de Django.

Y paso seis: ejecuta pytest, hasta ver ocho passed.

Si algo no funcionó, copia el mensaje exacto y compártelo en los comentarios.

Recuerda: no hace falta que te salga a la primera. Repetir el ejercicio es parte de aprender.

En el siguiente video: archivos estáticos y una plantilla base, para que todas las páginas compartan el mismo diseño.
