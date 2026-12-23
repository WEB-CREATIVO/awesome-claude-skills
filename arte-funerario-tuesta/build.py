# Genera index.html. Uso: python3 build.py
import json, pathlib
TEL="+34648478773"; TEL_V="648 478 773"; MAIL="josetuesta25@hotmail.com"
DIR="Avenida del Águila 138, Urb. Alta Vista, 28400 Collado Villalba (Madrid)"
BASE="https://www.artefunerariojosetuesta.es/"
SERV=[
 ("lapidas","Lápidas en mármol y granito","Lápidas personalizadas, cuidando tanto el diseño como la resistencia del material, con distintos acabados y estilos."),
 ("nichos","Lápidas para nichos","Exactitud en medidas y acabados según la normativa de cada cementerio. De la fabricación a la colocación."),
 ("columbarios","Lápidas para columbarios","Soluciones sobrias y discretas, adaptadas a espacios reducidos donde cada detalle cuenta."),
 ("sepulturas","Sarcófagos y sepulturas","Formatos grandes y a la intemperie: materiales resistentes, estabilidad e integración en el entorno."),
 ("inscripciones","Inscripciones talladas y pinchadas","Cada texto se trabaja para que se lea con claridad y respete el diseño y el material elegidos."),
 ("limpieza","Limpieza y reformas","Recuperamos el aspecto de la lápida, corregimos desperfectos y prolongamos su conservación."),
]
FAQ=[
 ("¿Qué necesito para pedir presupuesto?","El tipo de trabajo (lápida, inscripción, limpieza o reforma), el cementerio y, si puede, una foto y las medidas aproximadas. Si no las tiene, le orientamos."),
 ("¿Se encargan de la colocación?","En las lápidas para nichos nos ocupamos de todo el proceso, desde la fabricación hasta la colocación. Para otros trabajos, consúltenos."),
 ("¿Pueden trabajar sobre una lápida que ya existe?","Sí. Hacemos limpieza, reformas, mantenimiento e inscripciones."),
 ("¿Dónde trabajan?","Atendemos principalmente a particulares en Collado Villalba y alrededores."),
]
ld={"@context":"https://schema.org","@type":"LocalBusiness","name":"Arte Funerario José Tuesta","url":BASE,"telephone":TEL,"email":MAIL,
 "areaServed":"Collado Villalba y alrededores","address":{"@type":"PostalAddress","streetAddress":"Avenida del Águila 138, Urb. Alta Vista","postalCode":"28400","addressLocality":"Collado Villalba","addressRegion":"Madrid","addressCountry":"ES"}}
def wa(t): 
    from urllib.parse import quote
    return f"https://wa.me/{TEL[1:]}?text={quote(t)}"
cards="".join(f'''<article class="card" id="{i}"><div class="foto" data-foto="img/{i}.jpg" aria-hidden="true"></div>
<h3>{t}</h3><p>{d}</p><a href="{wa('Hola, quería información sobre: '+t)}">Consultar<span class="sr"> sobre {t}</span> →</a></article>''' for i,t,d in SERV)
faq="".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in FAQ)
opts="".join(f"<option>{t}</option>" for _,t,_ in SERV)
fotos=sorted(pathlib.Path(__file__).parent.glob("img/galeria-*.jpg"))
galeria=nav_g=""
if fotos:
    nav_g='<a href="#trabajos">Trabajos</a>'
    galeria='<section id="trabajos"><div class="w"><h2>Trabajos realizados</h2><p class="sub">Pulse una fotografía para verla ampliada.</p><div class="galeria">'+"".join(
      f'<a href="img/{f.name}"><img src="img/{f.name}" alt="Trabajo en piedra funeraria, fotografía {n}" loading="lazy"></a>' for n,f in enumerate(fotos,1))+'</div></div></section>'
html=f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lápidas en Collado Villalba | Arte Funerario José Tuesta</title>
<meta name="description" content="Lápidas en mármol y granito, nichos, columbarios, sepulturas, inscripciones y limpieza en Collado Villalba y alrededores. Tel. {TEL_V}.">
<link rel="canonical" href="{BASE}">
<meta property="og:title" content="Arte Funerario José Tuesta · Collado Villalba">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<link rel="preload" href="fonts/cormorant-garamond-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="estilos.css">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head>
<body>
<a class="salto" href="#contenido">Saltar al contenido</a>
<header class="cab"><div class="w">
 <a class="marca" href="#"><small>Marmolista</small>José Tuesta</a>
 <nav aria-label="Principal"><a href="#servicios">Servicios</a>{nav_g}<a href="#inscripcion">Su inscripción</a><a href="#proceso">Cómo trabajamos</a><a href="#contacto">Contacto</a></nav>
 <a class="btn" href="tel:{TEL}">{TEL_V}</a>
</div></header>
<main id="contenido">
<section class="hero"><div class="w">
 <div>
  <p class="ojo">Collado Villalba y alrededores</p>
  <h1>Un recuerdo en piedra, hecho con respeto</h1>
  <p class="lead">Trabajamos el mármol y el granito aplicados al arte funerario. Le acompañamos en un momento delicado, con trato cercano y una ejecución artesanal cuidada.</p>
  <p class="acciones"><a class="btn oro" href="{wa('Hola, quería pedir presupuesto.')}">Pedir presupuesto por WhatsApp</a><a class="btn linea" href="tel:{TEL}">Llamar</a></p>
 </div>
 <div class="estela" data-foto="img/portada.jpg" aria-hidden="true"><span class="cruz">✝</span><span class="rip">En memoria</span><i></i></div>
</div></section>

<section id="servicios"><div class="w">
 <h2>Servicios</h2><p class="sub">Trabajos nuevos, mejoras y conservación, adaptados a cada familia y a cada espacio.</p>
 <div class="rejilla">{cards}</div>
</div></section>

{galeria}
<section id="inscripcion" class="oscuro"><div class="w dos">
 <div>
  <h2>Pruebe su inscripción</h2>
  <p class="sub">Escriba el texto y vea una idea aproximada. Es orientativo: el material, la letra y las medidas se deciden con usted.</p>
  <form id="f-ins">
   <label>Nombre<input id="i-nombre" maxlength="40" autocomplete="off"></label>
   <div class="fila"><label>Nacimiento<input id="i-nac" maxlength="20"></label><label>Fallecimiento<input id="i-fal" maxlength="20"></label></div>
   <label>Dedicatoria<textarea id="i-ded" rows="2" maxlength="90"></textarea></label>
   <fieldset><legend>Fondo</legend><label><input type="radio" name="piedra" value="negro" checked> Oscuro</label><label><input type="radio" name="piedra" value="gris"> Gris</label><label><input type="radio" name="piedra" value="blanco"> Claro</label></fieldset>
   <button class="btn oro">Enviar este texto por WhatsApp</button>
  </form>
 </div>
 <figure class="placa negro" id="placa" aria-live="polite"><span class="cruz" aria-hidden="true">✝</span><strong id="p-nombre">Nombre y apellidos</strong><span id="p-fechas">Fecha — Fecha</span><em id="p-ded">Su dedicatoria</em></figure>
</div></section>

<section id="proceso"><div class="w">
 <h2>Cómo trabajamos</h2>
 <ol class="pasos">
  <li><h3>Le escuchamos</h3><p>Nos cuenta qué necesita y en qué cementerio. Resolvemos sus dudas sin compromiso.</p></li>
  <li><h3>Le orientamos</h3><p>Material, acabado y texto según el tipo de trabajo y el lugar de instalación.</p></li>
  <li><h3>Elaboramos</h3><p>Fabricación precisa, respetando medidas y normativa del recinto.</p></li>
  <li><h3>Colocamos</h3><p>Instalación cuidada para un resultado estable y armónico.</p></li>
 </ol>
 <h2 class="preg">Preguntas frecuentes</h2>{faq}
</div></section>

<section id="contacto" class="piedra"><div class="w dos">
 <div>
  <h2>Contacto</h2><p class="sub">Atención cercana y discreta desde el primer momento.</p>
  <address>
   <p><b>Teléfono y WhatsApp</b><br><a href="tel:{TEL}">{TEL_V}</a></p>
   <p><b>Correo</b><br><a href="mailto:{MAIL}">{MAIL}</a></p>
   <p><b>Dirección</b><br>{DIR}<br><a href="https://www.google.com/maps/search/?api=1&query=Avenida+del+%C3%81guila+138+28400+Collado+Villalba" rel="noopener">Cómo llegar →</a></p>
  </address>
 </div>
 <form id="f-con">
  <label>Su nombre<input id="c-nombre" required autocomplete="name"></label>
  <label>Tipo de trabajo<select id="c-tipo">{opts}</select></label>
  <label>Cementerio<input id="c-cem"></label>
  <label>Mensaje<textarea id="c-msg" rows="4" required></textarea></label>
  <button class="btn oro">Continuar en WhatsApp</button>
  <p class="nota">Esta web no guarda sus datos: se abrirá WhatsApp con el mensaje escrito y usted decide si lo envía.</p>
 </form>
</div></section>
</main>
<footer><div class="w">
 <p>Mármoles y Granitos José Tuesta · Collado Villalba</p>
 <p><a href="{BASE}aviso-legal">Aviso legal</a> <a href="{BASE}politica-de-privacidad">Privacidad</a></p>
</div></footer>
<div class="movil"><a href="tel:{TEL}">Llamar</a><a href="{wa('Hola, quería información.')}">WhatsApp</a></div>
<script src="app.js"></script>
</body></html>'''
pathlib.Path(__file__).with_name("index.html").write_text(html,encoding="utf-8")
