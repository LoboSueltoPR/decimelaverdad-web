# -*- coding: utf-8 -*-
"""
Genera el PDF de presentación de la maqueta + presupuesto de Decime la Verdad.

Para cambiar montos, horas o textos: se edita ACÁ y se vuelve a correr
    python generar-pdf.py
Las capturas se regeneran con capturar.py (Chrome headless sobre el server local).
"""

import os

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (BaseDocTemplate, Frame, Image, KeepTogether,
                                PageTemplate, Paragraph, Spacer, Table,
                                TableStyle, HRFlowable)

AQUI = os.path.dirname(os.path.abspath(__file__))
CAPTURAS = os.path.join(AQUI, "capturas")
SALIDA = os.path.join(os.path.dirname(AQUI), "Decime-la-Verdad-Maqueta-y-Presupuesto.pdf")

# ------------------------------------------------- números del presupuesto

PRECIO_DESARROLLO = "$700.000"
PRECIO_MENSUAL = "$50.000"
PLAZO = "unas 2 semanas"
URL_MAQUETA = "https://lobosueltopr.github.io/decimelaverdad-web/"

TINTA = colors.HexColor("#141414")
SUAVE = colors.HexColor("#3D3D3D")
GRIS = colors.HexColor("#767674")
LINEA = colors.HexColor("#DDDDDA")
FONDO = colors.HexColor("#F4F4F2")
ACENTO = colors.HexColor("#2B1FD0")

MARGEN = 20 * mm
ANCHO = A4[0] - 2 * MARGEN

# ------------------------------------------------------------------ estilos


def st(name, **kw):
    base = dict(fontName="Helvetica", fontSize=9.5, leading=14, textColor=SUAVE,
                alignment=TA_LEFT, spaceAfter=0)
    base.update(kw)
    return ParagraphStyle(name, **base)


S = {
    "titulo":    st("titulo", fontName="Helvetica-Bold", fontSize=27, leading=29, textColor=TINTA),
    "subtitulo": st("subtitulo", fontSize=11.5, leading=16, textColor=GRIS),
    "h1":        st("h1", fontName="Helvetica-Bold", fontSize=15, leading=18, textColor=TINTA, spaceAfter=3),
    "h2":        st("h2", fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=TINTA, spaceAfter=2),
    "kicker":    st("kicker", fontName="Helvetica-Bold", fontSize=7.5, leading=10, textColor=ACENTO),
    "cuerpo":    st("cuerpo", spaceAfter=7),
    "chico":     st("chico", fontSize=8.5, leading=12.5, textColor=GRIS),
    "epigrafe":  st("epigrafe", fontSize=8, leading=11.5, textColor=GRIS),
    "celda":     st("celda", fontSize=8.5, leading=12),
    "celdaB":    st("celdaB", fontName="Helvetica-Bold", fontSize=8.5, leading=12, textColor=TINTA),
    "cabecera":  st("cabecera", fontName="Helvetica-Bold", fontSize=7.5, leading=10, textColor=GRIS),
    "total":     st("total", fontName="Helvetica-Bold", fontSize=13, leading=16, textColor=TINTA),
    "url":       st("url", fontName="Helvetica-Bold", fontSize=12.5, leading=17, textColor=ACENTO),
    "precio":    st("precio", fontName="Helvetica-Bold", fontSize=25, leading=27, textColor=TINTA),
    "precioSub": st("precioSub", fontSize=8.5, leading=12.5, textColor=GRIS),
}


def P(txt, estilo="cuerpo"):
    return Paragraph(txt, S[estilo])


def kicker(txt):
    """El texto ya viene en mayúsculas: upper() rompería las entidades HTML."""
    return P(txt, "kicker")


def h1(txt):
    return [Spacer(1, 13), P(txt, "h1"),
            HRFlowable(width="100%", thickness=1.1, color=TINTA, spaceBefore=3, spaceAfter=8)]


def aviso(titulo, texto, color=ACENTO, fondo=FONDO):
    """Caja con barra de color a la izquierda."""
    interior = Table([[P(titulo, "h2")], [P(texto, "chico")]],
                     colWidths=[ANCHO - 12], style=TableStyle([
                         ("LEFTPADDING", (0, 0), (-1, -1), 0),
                         ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                         ("TOPPADDING", (0, 0), (-1, -1), 1),
                         ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
                     ]))
    return Table([[interior]], colWidths=[ANCHO], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), fondo),
        ("LINEBEFORE", (0, 0), (0, -1), 2.6, color),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
    ]))


def caja_link():
    """Bloque destacado con el enlace para recorrer la maqueta online."""
    interior = Table([
        [P("Se puede recorrer ahora mismo", "h2")],
        [Spacer(1, 5)],
        [P('<a href="%s" color="#2B1FD0">%s</a>' % (URL_MAQUETA, URL_MAQUETA), "url")],
        [Spacer(1, 4)],
        [P("Abre en cualquier navegador, del celular o de la computadora. Se entra al panel de "
           "redacción desde el botón <b>Ingresar</b>, arriba a la derecha: la maqueta deja elegir si "
           "se quiere ver como escritor, corrector o administración.", "chico")],
    ], colWidths=[ANCHO - 12], style=TableStyle([
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    return Table([[interior]], colWidths=[ANCHO], style=TableStyle([
        ("BOX", (0, 0), (-1, -1), 1.2, TINTA),
        ("LEFTPADDING", (0, 0), (-1, -1), 14),
        ("RIGHTPADDING", (0, 0), (-1, -1), 14),
        ("TOPPADDING", (0, 0), (-1, -1), 13),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
    ]))


def tabla(cabeceras, filas, anchos, alinear_der=()):
    data = [[P(c, "cabecera") for c in cabeceras]]
    for f in filas:
        data.append([c if not isinstance(c, str) else P(c, "celda") for c in f])
    estilo = [
        ("LINEBELOW", (0, 0), (-1, 0), 0.9, TINTA),
        ("LINEBELOW", (0, 1), (-1, -2), 0.5, LINEA),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]
    for col in alinear_der:
        estilo.append(("ALIGN", (col, 0), (col, -1), "RIGHT"))
        estilo.append(("RIGHTPADDING", (col, 0), (col, -1), 0))
    return Table(data, colWidths=anchos, repeatRows=1, style=TableStyle(estilo))


def bullets(items, ancho=None):
    w = ancho or ANCHO
    data = [[P("&bull;", "celdaB"), P(x, "celda")] for x in items]
    return Table(data, colWidths=[9, w - 9], style=TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 1.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5),
    ]))


def dos_columnas(t1, l1, t2, l2):
    w = (ANCHO - 16) / 2
    col1 = [P(t1, "h2"), Spacer(1, 5), bullets(l1, w)]
    col2 = [P(t2, "h2"), Spacer(1, 5), bullets(l2, w)]
    return Table([[col1, col2]], colWidths=[w, w], style=TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (0, 0), 0),
        ("LEFTPADDING", (1, 0), (1, 0), 16),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))


def flujo():
    """Fila de estados: borrador > ... > publicada."""
    pasos = ["Borrador", "En revisión", "Correcciones", "Aprobada", "Publicada"]
    flecha = 16
    ancho_paso = (ANCHO - (len(pasos) - 1) * flecha) / len(pasos)
    centrado = st("flujoTxt", fontName="Helvetica-Bold", fontSize=8, leading=11,
                  textColor=TINTA, alignment=1)
    sep = st("flujoSep", fontSize=10, leading=11, textColor=GRIS, alignment=1)

    fila, anchos = [], []
    for i, p in enumerate(pasos):
        fila.append(Paragraph(p.upper(), centrado))
        anchos.append(ancho_paso)
        if i < len(pasos) - 1:
            fila.append(Paragraph("&#8250;", sep))
            anchos.append(flecha)

    estilo = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]
    for col in range(0, len(fila), 2):
        estilo.append(("BOX", (col, 0), (col, 0), 0.8, LINEA))
    return Table([fila], colWidths=anchos, style=TableStyle(estilo))


def captura(nombre, epigrafe, ancho=ANCHO):
    """Imagen con borde y epígrafe, sin que se corte entre páginas."""
    ruta = os.path.join(CAPTURAS, nombre + ".png")
    iw, ih = ImageReader(ruta).getSize()
    alto = ancho * ih / iw
    marco = Table([[Image(ruta, width=ancho, height=alto)]], colWidths=[ancho],
                  style=TableStyle([
                      ("BOX", (0, 0), (-1, -1), 0.7, LINEA),
                      ("LEFTPADDING", (0, 0), (-1, -1), 0),
                      ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                      ("TOPPADDING", (0, 0), (-1, -1), 0),
                      ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                  ]))
    return KeepTogether([marco, Spacer(1, 4), P(epigrafe, "epigrafe"), Spacer(1, 13)])


# ---------------------------------------------------------------- contenido


def contenido():
    c = []

    # ======================================================= portada
    c.append(kicker("PROPUESTA DE SITIO WEB &#183; JULIO 2026"))
    c.append(Spacer(1, 5))
    c.append(P("Decime la Verdad", "titulo"))
    c.append(Spacer(1, 4))
    c.append(P("Maqueta del sitio y presupuesto de desarrollo", "subtitulo"))
    c.append(HRFlowable(width="100%", thickness=2, color=TINTA, spaceBefore=10, spaceAfter=12))

    c.append(aviso(
        "Esto es un primer boceto",
        "El diseño y la estructura que se ven en las capturas son una <b>primera aproximación</b>, "
        "hecha para tener algo concreto sobre la mesa y discutir a partir de ahí. Los textos, títulos, "
        "fotos y logos son de relleno. Nada de lo que se ve está cerrado: colores, tipografías, orden "
        "de las secciones y nombres pueden cambiar sin que eso implique rehacer el trabajo. La idea es "
        "revisarlo juntos y ajustar antes de programar nada en firme."))
    c.append(Spacer(1, 12))

    c.append(P(
        "La maqueta es un sitio navegable de 17 páginas, ya publicado en internet. Sirve para recorrer "
        "cómo se vería el sitio y, sobre todo, cómo funcionaría el sistema interno de publicación: "
        "quién escribe, quién corrige y quién publica.", "cuerpo"))
    c.append(Spacer(1, 5))
    c.append(caja_link())
    c.append(Spacer(1, 12))
    c.append(P(
        "Como referencia visual se tomó <b>Revista Anfibia</b>, siguiendo el pedido de que se vea "
        "sobrio: fondo blanco, texto casi negro, títulos en mayúsculas con tipografía condensada, un "
        "solo color de acento y nada de adornos. Se replicó el criterio de diseño, no el contenido: "
        "no se usó ninguna imagen, texto ni código de ese sitio.", "cuerpo"))
    c.append(Spacer(1, 6))

    c.append(captura("portada",
                     "Portada. La nota principal a la izquierda y las secundarias a la derecha. Los "
                     "recuadros grises con rayas son los espacios de foto, todavía sin material real."))

    # ======================================================= público
    publico = h1("Lo que ve el público")
    publico.append(tabla(
        ["Página", "Qué tiene"],
        [
            ["<b>Portada</b>", "Nota principal destacada, notas secundarias, el vivo de Twitch, franja de sponsors, las cuatro columnas y las últimas notas publicadas."],
            ["<b>El programa</b>", "Qué es Decime la Verdad, cómo se produce cada nota, ficha técnica y presentación de las columnas."],
            ["<b>Columnas</b>", "Una página de archivo por columna: Migaja, Operación Circo, ¡Epa! y Vegetalitos is the new black. Cada una con su descripción, quién la conduce y todas sus notas."],
            ["<b>Nota</b>", "La nota en sí: volanta, título, bajada, foto de apertura con epígrafe, cuerpo, citas destacadas, firma del autor y notas relacionadas."],
            ["<b>Audios</b>", "Archivo de audios del programa, filtrable por columna o por emisión completa."],
            ["<b>Audio individual</b>", "Reproductor, transcripción completa con marcas de tiempo y un resumen en puntos al costado."],
            ["<b>En vivo</b>", "El stream de Twitch embebido, la grilla semanal y los enlaces a las plataformas donde se replica."],
            ["<b>Sponsors</b>", "Las marcas agrupadas por plan (principal, bloque y apoyo) y una sección para quien quiera anunciar."],
            ["<b>Contacto</b>", "Formulario, correos directos y acceso al panel para el equipo."],
        ],
        [78, ANCHO - 78]))
    publico.append(Spacer(1, 8))
    publico.append(P(
        "Los enlaces a las redes aparecen arriba de todo y repetidos en el pie, en todas las páginas. "
        "La franja de sponsors también se repite en las páginas principales.", "chico"))
    c.append(KeepTogether(publico))
    c.append(Spacer(1, 13))

    c.append(captura("envivo",
                     "Página de vivo. El reproductor de Twitch va embebido acá y en la portada; en la "
                     "maqueta se ve el cartel de referencia porque Twitch exige el dominio definitivo."))
    c.append(captura("columna",
                     "Archivo de una columna. La misma plantilla sirve para las cuatro: cambia el "
                     "nombre, la descripción, quién conduce y las notas."))
    c.append(captura("nota",
                     "Nota individual. Columna de lectura angosta y tipografía con serifa, para que una "
                     "nota larga se lea cómoda."))
    c.append(captura("audio",
                     "Audio del programa: reproductor, transcripción con marcas de tiempo y, al "
                     "costado, el resumen en puntos y la ficha."))

    # ======================================================= panel
    c.append(KeepTogether(h1("El sistema interno: admin, correctores y escritores") + [
        P("Es la parte central del pedido: que el equipo pueda escribir, corregir y publicar solo, sin "
          "depender de nadie externo. Todo el contenido pasa por el mismo circuito y nadie publica "
          "directo a la portada.", "cuerpo"),
        Spacer(1, 3),
        flujo(),
    ]))
    c.append(Spacer(1, 11))

    c.append(tabla(
        ["Rol", "Qué puede hacer", "Qué no puede"],
        [
            ["<b>Escritor</b>", "Crear y editar sus propias notas, subir audios, enviar a corrección y ver las devoluciones que le hacen.", "Publicar, ni ver ni tocar las notas de otros."],
            ["<b>Corrector</b>", "Ver la cola de todo lo que espera revisión, comentar párrafo por párrafo, pedir cambios o aprobar. Revisar transcripciones y resúmenes.", "Publicar ni administrar accesos."],
            ["<b>Admin</b>", "Todo lo anterior, más: dar de alta y de baja personas, asignar roles, crear columnas, cargar sponsors, armar la portada y publicar.", "—"],
        ],
        [52, (ANCHO - 52) * 0.58, (ANCHO - 52) * 0.42]))
    c.append(Spacer(1, 13))

    c.append(captura("panel-corrector",
                     "Cola de corrección. Arriba, el circuito editorial con el estado actual marcado; "
                     "el mismo indicador se ve igual para escritores, correctores y administración."))
    c.append(captura("panel-editor",
                     "Editor de nota. A la izquierda el texto como se va a leer; a la derecha la "
                     "columna, el autor, la foto de apertura y las devoluciones de corrección."))
    c.append(captura("panel-admin",
                     "Usuarios y roles. Administración da de alta, asigna roles, suspende accesos y ve "
                     "qué habilita cada rol, sin depender de nadie externo."))

    c.append(P("Las ocho pantallas del panel", "h2"))
    c.append(Spacer(1, 4))
    c.append(bullets([
        "<b>Ingreso</b> — cada persona entra con su correo y su contraseña.",
        "<b>Mis notas</b> — el escritor ve todo lo suyo separado por estado: borradores, en revisión, con correcciones pedidas, publicadas.",
        "<b>Editor de nota</b> — volanta, título, bajada y cuerpo, con el texto mostrado tal como se va a leer en el sitio. Foto de apertura con epígrafe y crédito, columna, autor y fecha. Las devoluciones del corrector aparecen al costado.",
        "<b>Cola de corrección</b> — todo lo que espera revisión ordenado por antigüedad, lo aprobado sin publicar y las transcripciones pendientes.",
        "<b>Revisar nota</b> — el texto enviado, comentarios, marcas sobre los datos a chequear, una lista de control y los botones de aprobar o pedir correcciones.",
        "<b>Usuarios y roles</b> — el equipo completo, invitaciones por correo, suspensión de accesos y el detalle de qué habilita cada rol.",
        "<b>Columnas, sponsors y portada</b> — crear o editar columnas, cargar sponsors con su logo y su plan, ordenar la portada, publicar lo aprobado y cambiar el canal de Twitch y los enlaces de redes.",
        "<b>Audios y transcripciones</b> — subir el audio, transcribirlo automáticamente y editar el resumen antes de publicarlo.",
    ]))

    # ======================================================= PWA
    c += h1("El panel se instala como aplicación, con notificaciones")
    c.append(P(
        "Escritores, correctores y administración no van a tener que entrar por el navegador cada vez. "
        "El panel se entrega como <b>aplicación instalable</b>: desde el celular o la computadora se "
        "instala en un toque, sin pasar por Play Store ni App Store. Queda con su ícono en la pantalla "
        "de inicio, abre a pantalla completa y se usa igual que cualquier otra app.", "cuerpo"))
    c.append(P(
        "Sobre eso va el <b>manejo de notificaciones</b>, que es lo que hace que el circuito no "
        "dependa de que alguien se acuerde de entrar a mirar:", "cuerpo"))
    c.append(Spacer(1, 2))
    c.append(bullets([
        "Al <b>escritor</b>: cuando le aprobaron la nota o cuando corrección le pidió cambios.",
        "Al <b>corrector</b>: cuando entra una nota nueva a la cola o cuando alguien reenvía una nota ya corregida.",
        "A <b>administración</b>: cuando hay algo aprobado esperando publicación o cuando alguien acepta una invitación al equipo.",
        "Cada persona decide qué avisos quiere recibir y por dónde.",
    ]))
    c.append(Spacer(1, 8))
    c.append(P(
        "Para el público el sitio sigue siendo un sitio web común: entra, lee y ve el vivo sin "
        "instalar nada. La aplicación es para el equipo que produce.", "chico"))

    # ======================================================= detalles
    c += h1("Tres detalles que conviene saber")
    c.append(P("Sobre las notas de voz y los resúmenes", "h2"))
    c.append(P(
        "El circuito propuesto es: se sube el audio, un servicio lo transcribe automáticamente, el "
        "sistema arma un resumen en puntos y una persona del equipo lo revisa y corrige antes de que "
        "se publique. La transcripción automática nunca sale al aire sin que alguien la mire: los "
        "nombres propios y las cifras son justamente donde más se equivoca.", "cuerpo"))
    c.append(P("Sobre el vivo de Twitch", "h2"))
    c.append(P(
        "El reproductor de Twitch queda embebido en la portada y en la página de vivo. Twitch exige "
        "que el reproductor se cargue desde el dominio definitivo del sitio, así que en la maqueta se "
        "ve un cartel de referencia con el enlace al canal en lugar del video. Al publicar el sitio en "
        "el dominio real, el reproductor funciona.", "cuerpo"))
    c.append(P("Sobre el contenido de la maqueta", "h2"))
    c.append(P(
        "Los nombres de las cuatro columnas son los reales. Todo lo demás —notas, autores, fechas, "
        "sponsors, textos— es de relleno y está puesto para poder ver el diseño con volumen. Falta "
        "definir el nombre y la marca definitivos: la maqueta usa el nombre del programa.", "cuerpo"))

    # ======================================================= presupuesto
    c += h1("Presupuesto")
    c.append(P(
        "Cotiza el <b>desarrollo completo</b>: el sitio público, el sistema interno de roles "
        "funcionando de verdad (con base de datos y contraseñas reales), la aplicación instalable con "
        "notificaciones, la transcripción de audios y la publicación en el dominio, que el canal ya "
        "tiene comprado.", "cuerpo"))
    c.append(Spacer(1, 4))

    c.append(aviso(
        "Cómo se armó este número, con todas las cartas sobre la mesa",
        "El presupuesto se armó pasándole el proyecto completo a una inteligencia artificial y "
        "pidiéndole una cotización de mercado para un desarrollo de este tamaño. <b>El número que "
        "devolvió es bastante más alto que el que figura acá abajo.</b> Lo bajé por dos razones "
        "concretas: este es uno de mis primeros proyectos y me interesa hacerlo, y no estoy en "
        "condiciones de ofrecer facturación. Me pareció más honesto decirlo que inflar el número y "
        "después negociar.",
        color=colors.HexColor("#B26A00"), fondo=colors.HexColor("#FBF6EC")))
    c.append(Spacer(1, 14))

    w = (ANCHO - 14) / 2
    izq = [P("Desarrollo completo", "h2"), Spacer(1, 7), P(PRECIO_DESARROLLO, "precio"),
           Spacer(1, 6),
           P("Pago único por todo lo descripto en este documento: del diseño final al sitio "
             "publicado, con el equipo capacitado para usarlo.", "precioSub")]
    der = [P("Acompañamiento mensual", "h2"), Spacer(1, 7),
           P(PRECIO_MENSUAL + ' <font size="11">/ mes</font>', "precio"),
           Spacer(1, 6),
           P("Una formalidad para que quede un vínculo abierto: si pasa cualquier cosa con la "
             "página, estoy a disposición. Arranca una vez publicado el sitio.", "precioSub")]
    c.append(Table([[izq, der]], colWidths=[w, w], style=TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (-1, -1), FONDO),
        ("LINEABOVE", (0, 0), (-1, 0), 2, TINTA),
        ("LINEBELOW", (0, 0), (-1, -1), 0.7, LINEA),
        ("LEFTPADDING", (0, 0), (-1, -1), 14),
        ("RIGHTPADDING", (0, 0), (-1, -1), 14),
        ("TOPPADDING", (0, 0), (-1, -1), 14),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 16),
    ])))
    c.append(Spacer(1, 11))
    c.append(bullets([
        "<b>La forma de pago se conversa.</b> Puede ser en cuotas, atada a las etapas de entrega o "
        "con cualquier esquema que les cierre mejor. Lo acordamos antes de arrancar.",
        "<b>Sin factura:</b> no estoy en condiciones de emitirla, y eso ya está contemplado en el precio.",
        "<b>Los servicios de terceros</b> (Google/Firebase y el servicio de transcripción de audios) "
        "se pagan directo al proveedor según consumo. Con el ritmo previsto es un monto bajo; lo "
        "detallo aparte cuando definamos qué servicio de transcripción usamos.",
        "<b>El dominio</b> ya lo tiene el canal: no se cobra, solo se configura.",
    ]))
    c.append(Spacer(1, 14))

    # --- desglose de trabajo
    desglose = [P("En qué se va el trabajo", "h2"), Spacer(1, 2),
                P("El desglose es para que se entienda de dónde sale el número, no para cotizar "
                  "etapas por separado: el precio de arriba es por el proyecto completo. Los tiempos "
                  "están más abajo.", "chico"),
                Spacer(1, 9)]
    filas = [
        ["<b>1</b>", "<b>Diseño final y sistema visual</b><br/><font color='#767674'>Cierre de paleta, tipografías y componentes a partir de este boceto, con los ajustes que pidan.</font>"],
        ["<b>2</b>", "<b>Sitio público</b><br/><font color='#767674'>Portada, columnas, notas, sponsors, contacto y adaptación a celular.</font>"],
        ["<b>3</b>", "<b>Ingresos, usuarios y permisos</b><br/><font color='#767674'>Contraseñas, invitaciones por correo y los tres roles con sus límites reales.</font>"],
        ["<b>4</b>", "<b>Panel de redacción y circuito editorial</b><br/><font color='#767674'>Editor de notas, envío a corrección, comentarios, aprobaciones y estados.</font>"],
        ["<b>5</b>", "<b>Panel de administración</b><br/><font color='#767674'>Alta y baja de personas, columnas, sponsors, armado de portada y publicación.</font>"],
        ["<b>6</b>", "<b>Audios, transcripción y resumen</b><br/><font color='#767674'>Carga de audio, transcripción automática, resumen editable y publicación.</font>"],
        ["<b>7</b>", "<b>Aplicación instalable y notificaciones</b><br/><font color='#767674'>El panel como app en el celular y los avisos de cada paso del circuito.</font>"],
        ["<b>8</b>", "<b>Twitch, buscadores, pruebas y publicación</b><br/><font color='#767674'>Embed del vivo, optimización para Google y redes, pruebas y salida al dominio.</font>"],
    ]
    desglose.append(tabla(["", "Etapa del trabajo"], filas, [24, ANCHO - 24]))
    c.append(KeepTogether(desglose))
    c.append(Spacer(1, 14))

    # --- tecnologías (sin KeepTogether: la tabla puede partirse y repite cabecera)
    c.append(P("Con qué se hace", "h2"))
    c.append(Spacer(1, 5))
    c.append(tabla(
        ["Para qué", "Con qué", "Por qué"],
        [
            ["Sitio y panel", "Next.js (React + TypeScript)", "Carga rápido y aparece bien en Google, que para un medio es central."],
            ["Base de datos", "Firebase Firestore", "Guarda notas, audios, usuarios y sponsors. No hay que administrar servidores."],
            ["Ingresos y permisos", "Firebase Authentication", "Contraseñas y roles gestionados por Google, no a mano."],
            ["Fotos y audios", "Firebase Storage", "Almacenamiento de archivos pesados con enlaces directos."],
            ["App y avisos", "PWA + Firebase Cloud Messaging", "El panel se instala como app y las notificaciones llegan al celular."],
            ["Publicación", "Firebase Hosting + dominio propio", "El dominio ya está comprado: se configura y queda apuntando al sitio."],
            ["Transcripción", "Servicio de transcripción por API", "Convierte el audio del programa en texto con marcas de tiempo."],
            ["Resúmenes", "API de Claude", "Arma el resumen en puntos a partir de la transcripción, para que el equipo solo lo corrija."],
            ["Streaming", "Reproductor embebido de Twitch", "El vivo se ve dentro del sitio, sin salir a otra plataforma."],
        ],
        [70, 108, ANCHO - 178]))

    # --- plazos
    plazos = h1("Tiempos de entrega")
    plazos.append(P(
        "<b>El desarrollo completo son " + PLAZO + ".</b> Ese es el tiempo de armar todo lo que está "
        "descripto acá: el sitio, el panel con los tres roles, los audios y la app instalable.", "cuerpo"))
    plazos.append(P(
        "Después de esas dos semanas viene una <b>serie de idas y vueltas</b>: lo revisan, marcan lo "
        "que quieren distinto y yo lo ajusto, hasta las modificaciones finales. Esa parte no tiene un "
        "plazo rígido porque depende de cuánto quieran cambiar, y no se cobra aparte.", "cuerpo"))
    plazos.append(P(
        "Las etapas listadas arriba son el orden en que se trabaja, <b>no cinco tramos largos uno "
        "detrás del otro</b>. Cada una la vamos viendo en contacto permanente: les muestro cómo va, "
        "me dicen qué cambiar y lo personalizamos a su gusto sobre la marcha. Nadie se entera al final "
        "de cómo quedó.", "cuerpo"))
    c.append(KeepTogether(plazos))

    # --- incluye / no incluye
    inc = ["Diseño y desarrollo completo de todo lo descripto en este documento.",
           "La aplicación instalable y el sistema de notificaciones.",
           "Carga inicial de contenido de ejemplo y de las cuatro columnas.",
           "Configuración del dominio que ya tiene el canal y publicación del sitio.",
           "Capacitación del equipo para usar el panel (una sesión grabada).",
           "Las idas y vueltas y las modificaciones finales, trabajadas en contacto directo.",
           "30 días de corrección de errores sin cargo después de publicar."]
    noinc = ["Redacción de los textos, fotografía e ilustraciones.",
             "Diseño de logo o identidad de marca, si hiciera falta rehacerla.",
             "Los servicios de terceros y la renovación del dominio.",
             "Producción del contenido en video o audio.",
             "App publicada en Play Store o App Store: se instala desde el navegador.",
             "Factura."]
    c.append(KeepTogether(h1("Qué incluye y qué no") + [dos_columnas("Incluye", inc, "No incluye", noinc)]))

    # --- condiciones
    cond = h1("Condiciones")
    cond.append(bullets([
        "<b>Forma de pago:</b> a conversar. Puede ser en cuotas o atada a las etapas de entrega.",
        "<b>Validez de esta propuesta:</b> 30 días.",
        "<b>Las dos semanas corren</b> desde que arrancamos y con el contenido disponible; las demoras "
        "en la entrega de textos y fotos corren los tiempos.",
        "<b>El código y el sitio</b> quedan en propiedad del canal, en sus propias cuentas de Google "
        "y Firebase.",
        "<b>El acompañamiento mensual</b> se puede cortar cuando quieran, avisando con un mes.",
    ]))
    c.append(KeepTogether(cond))
    c.append(Spacer(1, 14))
    c.append(HRFlowable(width="100%", thickness=0.6, color=LINEA, spaceAfter=8))
    c.append(P(
        'Documento preparado sobre la maqueta navegable, que se puede recorrer en '
        '<a href="%s" color="#2B1FD0"><b>%s</b></a>. Cualquier punto se puede reordenar o recortar '
        'según prioridades y presupuesto disponible.' % (URL_MAQUETA, URL_MAQUETA), "chico"))
    return c


# ---------------------------------------------------------------- documento


def pie(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(LINEA)
    canvas.setLineWidth(0.6)
    y = 13 * mm
    canvas.line(MARGEN, y + 5, A4[0] - MARGEN, y + 5)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(GRIS)
    canvas.drawString(MARGEN, y - 2, "Decime la Verdad — Maqueta y presupuesto — Julio 2026")
    canvas.drawRightString(A4[0] - MARGEN, y - 2, "Página %d" % doc.page)
    canvas.restoreState()


def main():
    doc = BaseDocTemplate(SALIDA, pagesize=A4,
                          leftMargin=MARGEN, rightMargin=MARGEN,
                          topMargin=18 * mm, bottomMargin=22 * mm,
                          title="Decime la Verdad - Maqueta del sitio y presupuesto",
                          author="Alejo", subject="Propuesta de desarrollo web")
    marco = Frame(MARGEN, 22 * mm, ANCHO, A4[1] - 18 * mm - 22 * mm, id="cuerpo",
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="normal", frames=[marco], onPage=pie)])
    doc.build(contenido())
    print("PDF generado:", SALIDA)


if __name__ == "__main__":
    main()
