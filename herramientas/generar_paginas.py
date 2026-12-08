#!/usr/bin/env python3
"""Genera las páginas estáticas del sitio STM Punta Alta con header/footer comunes.

Uso (desde la carpeta del proyecto):  python3 herramientas/generar_paginas.py
Sobrescribe los .html, robots.txt y sitemap.xml de la carpeta sitio/.
Ver LEEME.md para el procedimiento completo.
"""
from pathlib import Path

import os
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import publicaciones  # noqa: E402  (lee contenido/publicaciones/)

OUT = Path(os.environ.get("STM_SALIDA", Path(__file__).resolve().parent.parent / "sitio"))

# --- MODO DEMOSTRACIÓN -------------------------------------------------------
# True  = prototipo: no se indexa en buscadores, muestra el aviso superior y
#         marca con "A confirmar" los datos pendientes.
# False = sitio definitivo con el dominio propio.
DEMO = True
DOM_DEMO = "https://stm-punta-alta-demo.onrender.com"
DOM_FINAL = "https://www.stmpuntaalta.com"
DOM = DOM_DEMO if DEMO else DOM_FINAL


def pend(texto="A confirmar"):
    """Etiqueta visible de dato pendiente (solo en modo demostración)."""
    return f' <span class="pendiente">{texto}</span>' if DEMO else ""


DEMO_BANNER = """
  <div class="demo-banner" role="note">
    <div class="container"><strong>Prototipo de demostración.</strong> Sitio en preparación: los datos marcados como <span class="pendiente">A confirmar</span> todavía deben ser validados por el sindicato.</div>
  </div>
""" if DEMO else ""
MARCA = "STM Punta Alta"
LEGAL = "Sindicato de Trabajadores Municipales de Coronel Rosales"
TEL_SEDE = "2932-516266"
TEL_SEDE_HREF = "tel:+542932516266"
TEL_SALUD = "2932-576433"
TEL_SALUD_HREF = "tel:+542932576433"
WA_HREF = "https://wa.me/5492932516266"
EMAIL = "stmpuntaalta@gmail.com"
FB = "https://www.facebook.com/people/Sindicato-de-Trabajadores-Municipales-de-Coronel-Rosales/100057497107427/"
DIR = "Juan José Paso 756/8, Punta Alta"
HOY = "2026-12-08"

ICON = {
    "salud": '<path d="M12 21s-7-4.35-9.5-9A5.5 5.5 0 0 1 12 6a5.5 5.5 0 0 1 9.5 6c-2.5 4.65-9.5 9-9.5 9z"/><path d="M12 10v5M9.5 12.5h5"/>',
    "camping": '<path d="M3 20h18"/><path d="M12 4 4 20M12 4l8 16"/><path d="M12 13l-3 7h6z"/>',
    "convenios": '<path d="M20 12v8H4v-8"/><path d="M2 7h20v5H2z"/><path d="M12 22V7"/><path d="M12 7H8a2.5 2.5 0 1 1 0-5c3 0 4 5 4 5zM12 7h4a2.5 2.5 0 1 0 0-5c-3 0-4 5-4 5z"/>',
    "normativa": '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/>',
    "gremial": '<circle cx="9" cy="8" r="3.5"/><circle cx="17" cy="9.5" r="2.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M15 14.3A5 5 0 0 1 21.5 19"/>',
    "obra": '<path d="M3 21h18M5 21V10l7-5 7 5v11"/><path d="M9 21v-6h6v6"/>',
    "escuela": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2.5 9 2.5 12 0v-5"/>',
    "regalo": '<rect x="3" y="8" width="18" height="13" rx="1"/><path d="M3 12h18M12 8v13"/><path d="M12 8c-1-3-5-4-5-1.5S10 8 12 8zm0 0c1-3 5-4 5-1.5S14 8 12 8z"/>',
    "sorteo": '<rect x="3" y="3" width="18" height="18" rx="3"/><circle cx="8.5" cy="8.5" r="1.3" fill="currentColor"/><circle cx="15.5" cy="15.5" r="1.3" fill="currentColor"/><circle cx="12" cy="12" r="1.3" fill="currentColor"/>',
    "social": '<circle cx="12" cy="7" r="3"/><circle cx="5" cy="10" r="2.2"/><circle cx="19" cy="10" r="2.2"/><path d="M6.5 20a5.5 5.5 0 0 1 11 0M1.5 18a3.5 3.5 0 0 1 4-3M22.5 18a3.5 3.5 0 0 0-4-3"/>',
    "unidad": '<path d="M7 11V6a2 2 0 0 1 4 0v4M11 10V4.5a2 2 0 0 1 4 0V10M15 10V6.5a2 2 0 0 1 4 0V14a7 7 0 0 1-7 7h-1a7 7 0 0 1-6-3.4L3 14.5a2 2 0 0 1 3.4-2L7 13.5"/>',
    "solidaridad": '<path d="M12 21s-7-4.35-9.5-9A5.5 5.5 0 0 1 12 6a5.5 5.5 0 0 1 9.5 6c-2.5 4.65-9.5 9-9.5 9z"/>',
    "participacion": '<path d="M21 15a2 2 0 0 1-2 2H8l-5 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8M8 13h5"/>',
    "fortaleza": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "ubicacion": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "telefono": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
    "whatsapp": '<path d="M3 21l1.6-4.7A8.5 8.5 0 1 1 8 19.6z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 1c-1-.5-1.5-1-2-2l1-1-1-2z"/>',
    "email": '<rect x="2.5" y="4.5" width="19" height="15" rx="2"/><path d="M3 6l9 7 9-7"/>',
    "reloj": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "externo": '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
}


def icon(name, size=None):
    s = f' width="{size}" height="{size}"' if size else ""
    return (f'<svg viewBox="0 0 24 24"{s} fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICON[name]}</svg>')


FB_SVG = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false">'
          '<path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.2-.1-2.2 0-3.7 1.3-3.7 3.8v2.4H8.1v3h2.5V21z"/></svg>')
WA_SVG = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false">'
          '<path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.8-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.4-.2z"/></svg>')

NAV = [
    ("index.html", "Inicio"),
    ("nosotros.html", "Institucional"),
    ("servicios.html", "Beneficios"),
    ("noticias.html", "Noticias y actividades"),
    ("normativa.html", "Normativa"),
]


def head(archivo, titulo, descripcion, extra="", noindex=False):
    url = f"{DOM}/" if archivo == "index.html" else f"{DOM}/{archivo}"
    full = titulo if archivo == "index.html" else f"{titulo} | {MARCA}"
    robots = '\n  <meta name="robots" content="noindex, nofollow">' if (noindex or DEMO) else ""
    canonical = "" if (noindex or DEMO) else f'\n  <link rel="canonical" href="{url}">'
    return f"""<!DOCTYPE html>
<html lang="es-AR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{full}</title>
  <meta name="description" content="{descripcion}">{canonical}{robots}

  <meta property="og:type" content="website">
  <meta property="og:locale" content="es_AR">
  <meta property="og:site_name" content="{MARCA}">
  <meta property="og:title" content="{full}">
  <meta property="og:description" content="{descripcion}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{DOM}/img/og-imagen.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">

  <meta name="theme-color" content="#174c77">
  <link rel="icon" href="favicon.png" type="image/png" sizes="64x64">
  <link rel="apple-touch-icon" href="img/apple-touch-icon.png">
  <link rel="stylesheet" href="style.css">
  <script src="script.js" defer></script>{extra}
</head>"""


def logo_html(link=True):
    inner = f"""<img src="img/logo-stm.png" alt="" width="43" height="48">
        <span class="logo__texto">
          <span class="logo__nombre">{MARCA}</span>
          <span class="logo__sub">Trabajadores Municipales</span>
        </span>"""
    if link:
        return f'<a href="index.html" class="logo" aria-label="{MARCA}, ir al inicio">\n        {inner}\n      </a>'
    return f'<p class="logo">\n        {inner}\n      </p>'


def header(actual):
    items = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == actual else ""
        items.append(f'          <li><a href="{href}"{cur}>{label}</a></li>')
    cur = ' aria-current="page"' if actual == "contacto.html" else ""
    items.append(f'          <li><a href="contacto.html" class="btn btn--primary"{cur}>Afiliación y contacto</a></li>')
    nav = "\n".join(items)
    return f"""<body>
  <a class="skip-link" href="#contenido">Saltar al contenido</a>
{DEMO_BANNER}
  <header class="site-header">
    <div class="franja" aria-hidden="true"></div>
    <div class="container header__inner">
      {logo_html()}
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="menu-principal">
        <span class="sr-only">Abrir menú</span>
        <span class="nav-toggle__bar" aria-hidden="true"></span>
      </button>
      <nav aria-label="Principal">
        <ul id="menu-principal" class="nav__list">
{nav}
        </ul>
      </nav>
    </div>
  </header>
"""


FOOTER = f"""
  <footer class="site-footer">
    <div class="franja" aria-hidden="true"></div>
    <div class="container footer__grid">
      <div class="footer__marca">
        {logo_html(link=False)}
        <p>{LEGAL}. En defensa de cada trabajador municipal.</p>
        <p>Adherido a la Federación de Sindicatos Municipales Bonaerenses (FESIMUBO).</p>
        <div class="footer__social">
          <a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook del STM Punta Alta (se abre en una pestaña nueva)">{FB_SVG}</a>
          <a href="{WA_HREF}" target="_blank" rel="noopener" aria-label="WhatsApp del STM Punta Alta (se abre en una pestaña nueva)">{WA_SVG}</a>
        </div>
      </div>

      <nav aria-label="Pie de página">
        <h2>Secciones</h2>
        <ul class="footer__links">
          <li><a href="index.html">Inicio</a></li>
          <li><a href="nosotros.html">Institucional</a></li>
          <li><a href="nosotros.html#autoridades">Autoridades</a></li>
          <li><a href="servicios.html">Beneficios</a></li>
          <li><a href="noticias.html">Noticias y actividades</a></li>
          <li><a href="noticias.html#accion-gremial">Acción gremial</a></li>
          <li><a href="normativa.html">Normativa</a></li>
          <li><a href="contacto.html">Afiliación y contacto</a></li>
        </ul>
      </nav>

      <div>
        <h2>Contacto</h2>
        <address class="footer__links">
          <span>{DIR}, Buenos Aires</span>
          <span>Sede: <a href="{TEL_SEDE_HREF}">{TEL_SEDE}</a>{pend()}</span>
          <span>Turnos de salud: <a href="{TEL_SALUD_HREF}">{TEL_SALUD}</a>{pend()}</span>
          <span><a href="mailto:{EMAIL}">{EMAIL}</a></span>
          <span>Lunes a jueves de 8 a 16 h<br>Viernes de 8 a 14 h</span>
        </address>
      </div>
    </div>
    <div class="container footer__legal">
      <p>© <span data-anio>2026</span> {LEGAL} ({MARCA}). Personería gremial otorgada por Resolución 1289/2008.</p>
    </div>
  </footer>
</body>
</html>
"""


def page_hero(titulo, lead, crumb):
    return f"""
    <section class="page-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Ruta de navegación">
          <ol>
            <li><a href="index.html">Inicio</a></li>
            <li><span aria-current="page">{crumb}</span></li>
          </ol>
        </nav>
        <h1>{titulo}</h1>
        <p class="lead">{lead}</p>
      </div>
    </section>
"""


def foto(src, alt, w=800, h=600, lazy=True):
    load = ' loading="lazy" decoding="async"' if lazy else ""
    return f'<figure class="figure"><img src="img/{src}" alt="{alt}" width="{w}" height="{h}"{load}></figure>'


def write(name, html):
    (OUT / name).write_text(html, encoding="utf-8")


# ---------------------------------------------------------------- Noticias y actividades
# El contenido está en contenido/publicaciones/ (una carpeta por publicación).
PUBS = publicaciones.cargar(OUT)

ICONO_CATEGORIA = {"salud": "salud", "camping": "camping", "obras": "obra", "institucional": "gremial",
                   "gremial": "gremial", "acción social": "regalo", "accion social": "regalo"}


def pub_media(p, clase="pub__media"):
    """Portada de la tarjeta: primera foto o, si no hay, una ilustración de la categoría."""
    if p.fotos:
        f = p.fotos[0]
        return (f'<img class="{clase}" src="{f.mini}" alt="" width="{f.w_mini}" height="{f.h_mini}" '
                f'loading="lazy" decoding="async">')
    ic = ICONO_CATEGORIA.get(p.categoria.lower(), "social")
    return f'<div class="{clase} {clase}--vacia" aria-hidden="true">{icon(ic)}</div>'


def pub_card(p, h="h3"):
    fotos = (f'<span class="pub__fotos">{len(p.fotos)} foto{"s" if len(p.fotos) != 1 else ""}</span>'
             if p.fotos else "")
    return f"""
          <li class="card pub card--link" data-tipo="{p.tipo.lower()}">
            {pub_media(p)}
            <div class="pub__body">
              <p class="pub__etiquetas"><span class="badge">{p.tipo}</span> <span class="badge badge--suave">{html_esc(p.categoria)}</span>{fotos}</p>
              <{h} class="card__title"><a href="{p.archivo}">{html_esc(p.titulo)}</a></{h}>
              <p class="news__meta"><time datetime="{p.fecha}">{p.fecha_txt}</time>{pend("Texto en revisión") if p.en_revision else ""}</p>
              <p>{html_esc(p.resumen)}</p>
              <span class="card__link" aria-hidden="true">{"Leer y ver fotos" if p.fotos else "Leer más"} →</span>
            </div>
          </li>"""


def html_esc(t):
    import html as _h
    return _h.escape(t, quote=True)


def acceso(href, ic, titulo, texto):
    return f"""
          <li class="card card--link">
            <span class="card__icon">{icon(ic)}</span>
            <h3 class="card__title"><a href="{href}">{titulo}</a></h3>
            <p>{texto}</p>
          </li>"""


# ---------------------------------------------------------------- index.html
JSONLD = f"""
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "WorkersUnion",
    "name": "{MARCA}",
    "alternateName": "Sindicato de Trabajadores de Punta Alta",
    "legalName": "{LEGAL}",
    "slogan": "En defensa de cada trabajador municipal",
    "url": "{DOM}/",
    "logo": "{DOM}/img/logo-stm.png",
    "image": "{DOM}/img/og-imagen.jpg",
    "email": "{EMAIL}",
    "telephone": "+54 2932 51-6266",
    "address": {{
      "@type": "PostalAddress",
      "streetAddress": "Juan José Paso 756/8",
      "addressLocality": "Punta Alta",
      "addressRegion": "Buenos Aires",
      "addressCountry": "AR"
    }},
    "areaServed": "Partido de Coronel Rosales",
    "memberOf": {{
      "@type": "Organization",
      "name": "Federación de Sindicatos Municipales Bonaerenses (FESIMUBO)",
      "url": "https://www.fesimubo.org/"
    }},
    "sameAs": ["{FB}"]
  }}
  </script>"""

ultimas = "".join(pub_card(p) for p in PUBS[:3])

index = head("index.html", "STM Punta Alta | Sindicato de Trabajadores Municipales de Coronel Rosales",
             "Sindicato de Trabajadores Municipales de Coronel Rosales. Defensa de derechos laborales, negociación colectiva, salud, camping en Pehuen Co y beneficios para afiliados.",
             extra=JSONLD) + header("index.html") + f"""
  <main id="contenido">
    <section class="hero">
      <div class="container hero__inner">
        <div class="hero__texto">
          <p class="eyebrow">{LEGAL}</p>
          <h1>{MARCA}</h1>
          <p class="hero__lema">En defensa de cada trabajador municipal</p>
          <p class="lead">Somos una organización sindical que representa y acompaña a los trabajadores municipales del partido de Coronel Rosales.</p>
          <div class="btn-group">
            <a href="contacto.html#afiliacion" class="btn btn--primary">Quiero afiliarme</a>
            <a href="servicios.html" class="btn btn--outline">Ver beneficios</a>
          </div>
        </div>
        <img class="hero__escudo" src="img/logo-stm.png" alt="Escudo del Sindicato de Trabajadores Municipales de Coronel Rosales, Punta Alta" width="178" height="200" fetchpriority="high">
      </div>
    </section>

    <section class="section" aria-labelledby="titulo-tarea">
      <div class="container split">
        <div>
          <p class="eyebrow">Nuestra tarea</p>
          <h2 id="titulo-tarea">Representación y derechos para los trabajadores municipales</h2>
        </div>
        <div class="stack">
          <p>Trabajamos en la defensa de sus derechos laborales, la negociación colectiva, el mejoramiento de las condiciones de trabajo y el desarrollo de beneficios sociales destinados a nuestros afiliados y sus familias.</p>
          <p>Promovemos la unidad, la solidaridad, la participación y el fortalecimiento de nuestra organización sindical.</p>
          <p class="hero__claim" aria-label="Compromiso, representación y derechos."><span>Compromiso</span><span>Representación</span><span>Derechos</span></p>
        </div>
      </div>
    </section>

    <section class="section section--alt" aria-labelledby="titulo-accesos">
      <div class="container">
        <div class="section__head">
          <p class="eyebrow">Para afiliados</p>
          <h2 id="titulo-accesos">Beneficios y servicios</h2>
        </div>
        <ul class="grid grid--3">{acceso("servicios.html#salud", "salud", "Salud", "Consultorios y enfermería en el sindicato. Turnos al " + TEL_SALUD + ".")}{acceso("servicios.html#camping", "camping", "Camping Pehuen Co", "Un espacio de descanso y recreación para afiliados y sus familias.")}{acceso("servicios.html#accion-social", "regalo", "Acción social", "Kits escolares, sorteos, cajas navideñas y actividades sociales.")}{acceso("servicios.html#sum", "obra", "Salón de usos múltiples", "Una nueva obra en construcción para los afiliados.")}{acceso("noticias.html#accion-gremial", "gremial", "Acción gremial", "Defensa de derechos, negociación colectiva y condiciones de trabajo.")}{acceso("normativa.html", "normativa", "Normativa", "Convenio colectivo de trabajo, Ley 14.656 y reconocimiento legal.")}
        </ul>
      </div>
    </section>

    <section class="section" aria-labelledby="titulo-novedades">
      <div class="container">
        <div class="section__head">
          <p class="eyebrow">Novedades</p>
          <h2 id="titulo-novedades">Noticias y actividades</h2>
        </div>
        <ul class="grid grid--3 pubs">{ultimas}
        </ul>
        <p style="margin-top: var(--espacio-m)"><a href="noticias.html" class="btn btn--outline">Ver todas las noticias y actividades</a></p>
      </div>
    </section>

    <section class="section" aria-labelledby="titulo-afiliate">
      <div class="container">
        <div class="cta-band">
          <h2 id="titulo-afiliate">¿Sos trabajador municipal de Coronel Rosales?</h2>
          <p>Afiliate al STM y accedé a la representación gremial y a los beneficios para vos y tu familia. Acercate a la sede o hablá con un delegado del sindicato.</p>
          <div class="btn-group">
            <a href="contacto.html#afiliacion" class="btn btn--light">Cómo afiliarme</a>
            <a href="{WA_HREF}" class="btn btn--outline" target="_blank" rel="noopener">Escribinos por WhatsApp<span class="sr-only"> (se abre en una pestaña nueva)</span></a>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--alt" aria-labelledby="titulo-sede">
      <div class="container split">
        <div>
          <p class="eyebrow">Sede</p>
          <h2 id="titulo-sede">Te esperamos en Punta Alta</h2>
          <p class="lead">Acercate con tus consultas o comunicate por teléfono, WhatsApp o correo electrónico.</p>
        </div>
        <ul class="info-list">
          <li>{icon("ubicacion")}<span><strong>Dirección</strong>{DIR}, Buenos Aires</span></li>
          <li>{icon("reloj")}<span><strong>Horario de atención</strong>Lunes a jueves de 8 a 16 h · Viernes de 8 a 14 h</span></li>
          <li>{icon("telefono")}<span><strong>Teléfono y WhatsApp</strong><a href="{TEL_SEDE_HREF}">{TEL_SEDE}</a>{pend()}</span></li>
          <li>{icon("email")}<span><strong>Correo electrónico</strong><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
        </ul>
      </div>
    </section>
  </main>
""" + FOOTER
write("index.html", index)

# ---------------------------------------------------------------- nosotros.html
def valor(ic, t, d):
    return f"""
          <li class="card">
            <span class="card__icon">{icon(ic)}</span>
            <h3>{t}</h3>
            <p>{d}</p>
          </li>"""

def persona(ini, nombre, cargo):
    return f"""
          <li class="card person">
            <span class="person__avatar" aria-hidden="true">{ini}</span>
            <h3>{nombre}</h3>
            <p class="person__role">{cargo}</p>
          </li>"""

nosotros = head("nosotros.html", "Institucional",
                "Conocé al Sindicato de Trabajadores Municipales de Coronel Rosales: quiénes somos, autoridades, reconocimiento legal y federación.") + header("nosotros.html") + page_hero(
    "Institucional", "Quiénes somos, quiénes nos conducen y el reconocimiento legal de nuestra organización.", "Institucional") + f"""
  <main id="contenido">
    <section class="section" aria-labelledby="titulo-quienes">
      <div class="container split">
        <div class="stack">
          <p class="eyebrow">Quiénes somos</p>
          <h2 id="titulo-quienes">Desde Punta Alta, junto a cada trabajador municipal</h2>
          <p>El {LEGAL}, conocido como <strong>{MARCA}</strong>, es la organización sindical que representa y acompaña a los trabajadores municipales del partido de Coronel Rosales.</p>
          <p>Desde nuestra sede en Punta Alta trabajamos en la defensa de sus derechos laborales, la negociación colectiva, la mejora de las condiciones de trabajo y el desarrollo de beneficios sociales para los afiliados y sus familias.</p>
        </div>
        {foto("sede-fachada.svg", "Fachada de la sede del STM en Juan José Paso 756, Punta Alta")}
      </div>
    </section>

    <section class="section section--alt" aria-labelledby="titulo-valores">
      <div class="container">
        <div class="section__head">
          <p class="eyebrow">Lo que promovemos</p>
          <h2 id="titulo-valores">Nuestros valores</h2>
        </div>
        <ul class="grid">{valor("unidad", "Unidad", "Los trabajadores municipales organizados tienen más fuerza para defender sus derechos.")}{valor("solidaridad", "Solidaridad", "Acompañamos a cada compañero y a su familia, especialmente en los momentos difíciles.")}{valor("participacion", "Participación", "Promovemos que los afiliados y delegados sean parte activa de las decisiones del sindicato.")}{valor("fortaleza", "Fortalecimiento", "Trabajamos para consolidar una organización sindical sólida, transparente y cercana.")}
        </ul>
      </div>
    </section>

    <section class="section" id="autoridades" aria-labelledby="titulo-autoridades">
      <div class="container">
        <div class="section__head">
          <p class="eyebrow">Conducción</p>
          <h2 id="titulo-autoridades">Autoridades</h2>
          <p>Electas en las elecciones del 15 de mayo de 2025.{pend("Nombres y mandato a confirmar")}</p>
        </div>
        <ul class="grid">{persona("MS", "Marcelo Omar Sottile", "Secretario General")}{persona("VS", "Víctor Sarmiento", "Secretario General Adjunto")}
        </ul>
      </div>
    </section>

    <section class="section section--alt" id="reconocimiento-legal" aria-labelledby="titulo-legal">
      <div class="container split split--top">
        <div class="stack">
          <p class="eyebrow">Reconocimiento legal</p>
          <h2 id="titulo-legal">Una organización con personería gremial</h2>
          <p>El sindicato cuenta con inscripción gremial y personería gremial otorgadas por el Ministerio de Trabajo de la Nación.</p>
          <p><a href="normativa.html">Ver normativa y documentos</a></p>
        </div>
        <dl class="legal-list">
          <div><dt>Denominación legal</dt><dd>{LEGAL}</dd></div>
          <div><dt>Inscripción gremial</dt><dd>N.º 1687, Resolución 406 del 31/05/1993</dd></div>
          <div><dt>Personería gremial</dt><dd>Resolución 1289/2008 del 14/10/2008, publicada en el Boletín Oficial N.º 31.515 del 22/10/2008 (Expediente 1.187.465/2006)</dd></div>
          {'<div><dt>Número registral de personería gremial</dt><dd><span class="pendiente">A confirmar</span></dd></div>' if DEMO else ''}
          <div><dt>Ámbito de representación</dt><dd>Trabajadores dependientes de la Municipalidad de Coronel de Marina Leonardo Rosales</dd></div>
        </dl>
      </div>
    </section>

    <section class="section" aria-labelledby="titulo-federacion">
      <div class="container">
        <div class="notice">
          <h2 id="titulo-federacion" style="font-size: var(--fs-h3); margin-bottom: .5rem">Federación</h2>
          <p>El STM Punta Alta forma parte de la <strong>Federación de Sindicatos Municipales Bonaerenses (FESIMUBO)</strong>, que nuclea a los sindicatos municipales de la provincia de Buenos Aires. <a href="https://www.fesimubo.org/" target="_blank" rel="noopener">Sitio de FESIMUBO<span class="sr-only"> (se abre en una pestaña nueva)</span></a></p>
        </div>
      </div>
    </section>
  </main>
""" + FOOTER
write("nosotros.html", nosotros)

# ---------------------------------------------------------------- servicios.html
servicios = head("servicios.html", "Beneficios para afiliados",
                 "Beneficios del STM Punta Alta: consultorios y enfermería, camping en Pehuen Co, salón de usos múltiples, kits escolares, cajas navideñas y convenios.") + header("servicios.html") + page_hero(
    "Beneficios para afiliados", "Salud, recreación y acción social para los trabajadores municipales y sus familias.", "Beneficios") + f"""
  <main id="contenido">
    <section class="section" id="salud" aria-labelledby="titulo-salud">
      <div class="container split">
        <div class="stack">
          <span class="card__icon">{icon("salud")}</span>
          <h2 id="titulo-salud">Salud: consultorios y enfermería</h2>
          <p>El sindicato ofrece atención en consultorios y servicio de enfermería para sus afiliados.</p>
          <ul class="info-list">
            <li>{icon("telefono")}<span><strong>Turnos</strong><a href="{TEL_SALUD_HREF}">{TEL_SALUD}</a>{pend()}</span></li>
            <li>{icon("ubicacion")}<span><strong>Lugar</strong>Sede del sindicato, {DIR}</span></li>
          </ul>
          <p class="notice">Las especialidades, los días y los horarios de atención pueden cambiar: confirmalos al pedir tu turno.</p>
        </div>
        {foto("consultorios.svg", "Consultorio de atención para afiliados en la sede del STM")}
      </div>
    </section>

    <section class="section section--alt" id="camping" aria-labelledby="titulo-camping">
      <div class="container split">
        {foto("camping-pehuen-co.svg", "Camping del STM en Pehuen Co")}
        <div class="stack">
          <span class="card__icon">{icon("camping")}</span>
          <h2 id="titulo-camping">Camping en Pehuen Co</h2>
          <p>El STM cuenta con un camping en la localidad balnearia de Pehuen Co, dentro del partido de Coronel Rosales: un espacio de descanso y recreación para los afiliados y sus familias.</p>
          <p>Consultá en la sede la temporada, las tarifas y las condiciones de uso.{pend("Detalles a confirmar")}</p>
          <div class="btn-group">
            <a href="{WA_HREF}" class="btn btn--primary" target="_blank" rel="noopener">Consultar por WhatsApp<span class="sr-only"> (se abre en una pestaña nueva)</span></a>
          </div>
        </div>
      </div>
    </section>

    <section class="section" id="sum" aria-labelledby="titulo-sum">
      <div class="container split">
        <div class="stack">
          <span class="badge badge--obra">En construcción</span>
          <h2 id="titulo-sum">Salón de usos múltiples</h2>
          <p>El sindicato avanza con la construcción de un salón de usos múltiples destinado a los afiliados. Será un nuevo espacio para actividades sociales, institucionales y de encuentro.</p>
          <p>Vamos a informar en esta página las novedades de la obra y la fecha de inauguración.</p>
        </div>
        {foto("sum-obra.svg", "Obra del nuevo salón de usos múltiples del STM")}
      </div>
    </section>

    <section class="section section--alt" id="accion-social" aria-labelledby="titulo-social">
      <div class="container">
        <div class="section__head">
          <h2 id="titulo-social">Acción social</h2>
          <p>Acompañamos a los afiliados y sus familias durante todo el año.</p>
        </div>
        <ul class="grid">{valor("escuela", "Kits escolares", "Útiles para acompañar a los hijos de los afiliados en el inicio del ciclo lectivo.")}{valor("sorteo", "Sorteos", "Sorteos y premios para los afiliados en distintas fechas del año.")}{valor("regalo", "Cajas navideñas", "Un reconocimiento para compartir las fiestas en familia.")}{valor("social", "Actividades sociales", "Encuentros y actividades que fortalecen la vida sindical y el compañerismo.")}
        </ul>
      </div>
    </section>

    <section class="section" id="convenios" aria-labelledby="titulo-convenios">
      <div class="container">
        <div class="section__head">
          <h2 id="titulo-convenios">Convenios y descuentos</h2>
          <p>Los afiliados acceden a beneficios en comercios y servicios adheridos.</p>
        </div>
        <div class="notice">
          <p>{pend("Listado a confirmar").strip()} <strong>Estamos actualizando el listado de convenios.</strong> Para conocer los comercios adheridos, los requisitos y los descuentos vigentes, consultá en la sede o escribinos por <a href="{WA_HREF}" target="_blank" rel="noopener">WhatsApp<span class="sr-only"> (se abre en una pestaña nueva)</span></a>.</p>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="titulo-cta-beneficios">
      <div class="container">
        <div class="cta-band">
          <h2 id="titulo-cta-beneficios">Todos estos beneficios son para vos</h2>
          <p>Si sos trabajador de la Municipalidad de Coronel Rosales, afiliate al STM.</p>
          <div class="btn-group">
            <a href="contacto.html#afiliacion" class="btn btn--light">Cómo afiliarme</a>
          </div>
        </div>
      </div>
    </section>
  </main>
""" + FOOTER
write("servicios.html", servicios)

# ---------------------------------------------------------------- noticias.html
n_act = sum(1 for p in PUBS if p.tipo == "Actividad")
n_not = len(PUBS) - n_act
tarjetas = "".join(pub_card(p, h="h2") for p in PUBS)
noticias = head("noticias.html", "Noticias y actividades",
                "Noticias y actividades del STM Punta Alta con textos y fotos: obras, salud, camping, acción social y acción gremial para los trabajadores municipales.") + header("noticias.html") + page_hero(
    "Noticias y actividades", "Las novedades del sindicato con sus textos y fotos, para leer sin necesidad de redes sociales.", "Noticias y actividades") + f"""
  <main id="contenido">
    <section class="section" id="publicaciones" aria-label="Publicaciones">
      <div class="container">
        <div class="filtros" role="group" aria-label="Filtrar publicaciones" hidden>
          <button type="button" class="filtro" data-filtro="todas" aria-pressed="true">Todas <span class="filtro__n">{len(PUBS)}</span></button>
          <button type="button" class="filtro" data-filtro="noticia" aria-pressed="false">Noticias <span class="filtro__n">{n_not}</span></button>
          <button type="button" class="filtro" data-filtro="actividad" aria-pressed="false">Actividades <span class="filtro__n">{n_act}</span></button>
        </div>
        <p class="filtros__estado sr-only" role="status" aria-live="polite"></p>
        <ul class="grid grid--3 pubs">{tarjetas}
        </ul>
        <p class="pubs__vacio" hidden>Todavía no hay publicaciones en esta categoría.</p>
      </div>
    </section>

    <section class="section section--alt" id="accion-gremial" aria-labelledby="titulo-gremial">
      <div class="container split split--top">
        <div class="stack">
          <p class="eyebrow">Acción gremial</p>
          <h2 id="titulo-gremial">Defendemos los derechos de cada trabajador municipal</h2>
          <p>La tarea central del sindicato es representar a los trabajadores de la Municipalidad de Coronel Rosales y defender sus derechos en cada ámbito de trabajo.</p>
        </div>
        <ul class="check-list">
          <li>Defensa de los derechos laborales de los trabajadores municipales.</li>
          <li>Negociación colectiva de salarios y condiciones de trabajo.</li>
          <li>Seguimiento del cumplimiento del Convenio Colectivo de Trabajo local.</li>
          <li>Mejora de las condiciones y el ambiente de trabajo.</li>
          <li>Acompañamiento a delegados y afiliados en sus reclamos.</li>
        </ul>
      </div>
    </section>

    <section class="section" aria-labelledby="titulo-redes">
      <div class="container">
        <div class="notice">
          <h2 id="titulo-redes" style="font-size: var(--fs-h3); margin-bottom: .5rem">También en Facebook</h2>
          <p>Todas las novedades se publican en esta página. Si usás Facebook, también podés seguir la <a href="{FB}" target="_blank" rel="noopener">página del sindicato<span class="sr-only"> (se abre en una pestaña nueva)</span></a>.</p>
        </div>
      </div>
    </section>
  </main>
""" + FOOTER
write("noticias.html", noticias)


def pagina_publicacion(p, anterior, siguiente):
    portada = ""
    if p.fotos:
        f = p.fotos[0]
        portada = f"""
        <figure class="pub-detalle__portada">
          <img src="{f.grande}" alt="{html_esc(f.descripcion)}" width="{f.w_grande}" height="{f.h_grande}" fetchpriority="high">
          <figcaption>{html_esc(f.descripcion)}</figcaption>
        </figure>"""
    galeria = ""
    if len(p.fotos) > 1:
        items = "".join(f"""
            <li><a class="galeria__item" href="{f.grande}" data-ancho="{f.w_grande}" data-alto="{f.h_grande}">
              <img src="{f.mini}" alt="{html_esc(f.descripcion)}" width="{f.w_mini}" height="{f.h_mini}" loading="lazy" decoding="async">
            </a></li>""" for f in p.fotos)
        galeria = f"""
        <section class="galeria" aria-labelledby="titulo-galeria">
          <h2 id="titulo-galeria">Fotos <span class="galeria__n">({len(p.fotos)})</span></h2>
          <p class="form__nota">Tocá una foto para verla más grande.</p>
          <ul class="galeria__grid">{items}
          </ul>
        </section>"""
    fuente = ""
    if p.fuente:
        enlace = (f'<a href="{p.fuente_url}" target="_blank" rel="noopener">{html_esc(p.fuente)}'
                  f'<span class="sr-only"> (se abre en una pestaña nueva)</span></a>') if p.fuente_url else html_esc(p.fuente)
        fuente = f'\n        <p class="news__source">Fuente: {enlace}</p>'
    nav = ""
    if anterior or siguiente:
        a = f'<a class="pub-nav__link" href="{anterior.archivo}" rel="prev"><span>← Más reciente</span>{html_esc(anterior.titulo)}</a>' if anterior else "<span></span>"
        b = f'<a class="pub-nav__link pub-nav__link--sig" href="{siguiente.archivo}" rel="next"><span>Anterior →</span>{html_esc(siguiente.titulo)}</a>' if siguiente else ""
        nav = f'\n      <nav class="pub-nav container" aria-label="Otras publicaciones">{a}{b}</nav>'
    imagen_og = f"\n  <meta property=\"og:image:alt\" content=\"{html_esc(p.fotos[0].descripcion)}\">" if p.fotos else ""
    pagina = head(p.archivo, p.titulo, html_esc(p.resumen), extra=imagen_og).replace(
        f'content="{DOM}/img/og-imagen.jpg"', f'content="{DOM}/{p.fotos[0].grande}"' if p.fotos else f'content="{DOM}/img/og-imagen.jpg"'
    ) + header("noticias.html") + f"""
  <main id="contenido">
    <article class="pub-detalle">
      <header class="page-hero">
        <div class="container container--texto">
          <nav class="breadcrumb" aria-label="Ruta de navegación">
            <ol>
              <li><a href="index.html">Inicio</a></li>
              <li><a href="noticias.html">Noticias y actividades</a></li>
              <li><span aria-current="page">{html_esc(p.titulo)}</span></li>
            </ol>
          </nav>
          <p class="pub__etiquetas"><span class="badge">{p.tipo}</span> <span class="badge badge--suave">{html_esc(p.categoria)}</span></p>
          <h1>{html_esc(p.titulo)}</h1>
          <p class="news__meta"><time datetime="{p.fecha}">{p.fecha_txt}</time>{pend("Texto en revisión") if p.en_revision else ""}</p>
        </div>
      </header>
      <div class="container container--texto section pub-detalle__cuerpo">{portada}
        <div class="prosa">
{p.cuerpo_html}
        </div>{fuente}{galeria}
        <div class="pub-detalle__acciones">
          <a href="noticias.html" class="btn btn--outline">← Volver a noticias y actividades</a>
          <button type="button" class="btn btn--primary compartir" data-titulo="{html_esc(p.titulo)}" hidden>Compartir</button>
          <p class="compartir__estado" role="status" aria-live="polite"></p>
        </div>
      </div>
    </article>{nav}
  </main>
""" + FOOTER
    write(p.archivo, pagina)


for i, p in enumerate(PUBS):
    pagina_publicacion(p, PUBS[i - 1] if i > 0 else None, PUBS[i + 1] if i + 1 < len(PUBS) else None)

# Borra páginas de publicaciones que ya no existen
for viejo in OUT.glob("noticia-*.html"):
    if viejo.name not in {p.archivo for p in PUBS}:
        viejo.unlink()

# ---------------------------------------------------------------- normativa.html
def doc(titulo, desc, url=None, etiqueta="Ver documento"):
    if url:
        accion = f'<a href="{url}" class="btn btn--outline" target="_blank" rel="noopener">{etiqueta} {icon("externo", 18)}<span class="sr-only"> (se abre en una pestaña nueva)</span></a>'
    else:
        accion = '<span class="badge badge--obra">Próximamente</span>'
    return f"""
          <li class="doc">
            <span class="doc__icon">{icon("normativa")}</span>
            <div>
              <h3>{titulo}</h3>
              <p>{desc}</p>
            </div>
            {accion}
          </li>"""

normativa = head("normativa.html", "Normativa",
                 "Normativa para trabajadores municipales de Coronel Rosales: Convenio Colectivo de Trabajo (Ordenanza 3561), Ley 14.656 y personería gremial del STM.") + header("normativa.html") + page_hero(
    "Normativa", "Las normas que regulan el trabajo municipal y el reconocimiento legal de nuestro sindicato.", "Normativa") + f"""
  <main id="contenido">
    <section class="section" aria-labelledby="titulo-trabajo">
      <div class="container">
        <div class="section__head">
          <h2 id="titulo-trabajo">Trabajo municipal</h2>
        </div>
        <ul class="doc-list">{doc("Convenio Colectivo de Trabajo de Coronel Rosales", "Convenio colectivo local de los trabajadores municipales, aprobado por la Ordenanza Municipal 3561.", "https://www.trabajo.gba.gov.ar/documentos/convenios_colectivos_municipales/8_CORONEL_ROSALES.pdf", "Ver PDF")}{doc("Ley provincial 14.656", "Régimen de relaciones laborales de los trabajadores municipales de la provincia de Buenos Aires.", "https://normas.gba.gob.ar/ar-b/ley/2014/14656/2655", "Ver ley")}
        </ul>
      </div>
    </section>

    <section class="section section--alt" aria-labelledby="titulo-sindicato">
      <div class="container">
        <div class="section__head">
          <h2 id="titulo-sindicato">Nuestro sindicato</h2>
        </div>
        <ul class="doc-list">{doc("Resolución 1289/2008: personería gremial", "Otorgamiento de la personería gremial al " + LEGAL + ", del 14/10/2008.", "https://www.argentina.gob.ar/normativa/nacional/norma-146176", "Ver norma")}{doc("Boletín Oficial N.º 31.515", "Publicación de la Resolución 1289/2008 del 22/10/2008, página 55.", "https://www4.hcdn.gob.ar/BO/boletin08/2008-10/BO22-10-2008leg.pdf#page=55", "Ver Boletín")}{doc("Estatuto del sindicato", "El estatuto vigente y sus actualizaciones estarán disponibles en esta sección.")}
        </ul>
        <p class="form__nota" style="margin-top: var(--espacio-m)">Los documentos enlazados se encuentran en sitios oficiales externos. Ante cualquier duda sobre su aplicación, consultá en la sede del sindicato.</p>
      </div>
    </section>
  </main>
""" + FOOTER
write("normativa.html", normativa)

# ---------------------------------------------------------------- contacto.html
contacto = head("contacto.html", "Afiliación y contacto",
                "Afiliate al STM Punta Alta. Sede en Juan José Paso 756/8, Punta Alta. Teléfono y WhatsApp 2932-516266. Lunes a jueves de 8 a 16 h y viernes de 8 a 14 h.") + header("contacto.html") + page_hero(
    "Afiliación y contacto", "Sumate al sindicato o hacenos tu consulta. Estamos para acompañarte.", "Afiliación y contacto") + f"""
  <main id="contenido">
    <section class="section" id="afiliacion" aria-labelledby="titulo-afiliacion">
      <div class="container split split--top">
        <div class="stack">
          <p class="eyebrow">Afiliación</p>
          <h2 id="titulo-afiliacion">Cómo afiliarte al STM</h2>
          <p>Pueden afiliarse los trabajadores dependientes de la Municipalidad de Coronel Rosales. El trámite es simple.</p>
          <div class="btn-group">
            <a href="{WA_HREF}" class="btn btn--primary" target="_blank" rel="noopener">Consultar por WhatsApp<span class="sr-only"> (se abre en una pestaña nueva)</span></a>
          </div>
        </div>
        <ol class="steps">
          <li>
            <h3>Acercate o contactanos</h3>
            <p>Vení a la sede en {DIR}, o hablá con un delegado o representante del sindicato en tu lugar de trabajo.</p>
          </li>
          <li>
            <h3>Completá la ficha de afiliación</h3>
            <p>Te damos la ficha y te ayudamos a completarla.</p>
          </li>
          <li>
            <h3>Ya sos parte del STM</h3>
            <p>Contás con la representación del sindicato y accedés a los beneficios para vos y tu familia.</p>
          </li>
        </ol>
      </div>
    </section>

    <section class="section section--alt" id="contacto" aria-labelledby="titulo-contacto">
      <div class="container split split--top">
        <div class="stack">
          <h2 id="titulo-contacto">Contacto</h2>
          <ul class="info-list">
            <li>{icon("ubicacion")}<span><strong>Sede</strong>{DIR}, Buenos Aires</span></li>
            <li>{icon("telefono")}<span><strong>Teléfono</strong><a href="{TEL_SEDE_HREF}">{TEL_SEDE}</a>{pend()}</span></li>
            <li>{icon("whatsapp")}<span><strong>WhatsApp</strong><a href="{WA_HREF}" target="_blank" rel="noopener">{TEL_SEDE}<span class="sr-only"> (se abre en una pestaña nueva)</span></a>{pend()}</span></li>
            <li>{icon("salud")}<span><strong>Turnos de salud</strong><a href="{TEL_SALUD_HREF}">{TEL_SALUD}</a>{pend()}</span></li>
            <li>{icon("email")}<span><strong>Correo electrónico</strong><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
          </ul>
          <h3>Horario de atención</h3>
          <table class="hours">
            <caption class="sr-only">Horario de atención de la sede</caption>
            <tbody>
              <tr><th scope="row">Lunes a jueves</th><td>8 a 16 h</td></tr>
              <tr><th scope="row">Viernes</th><td>8 a 14 h</td></tr>
              <tr><th scope="row">Sábados, domingos y feriados</th><td>Cerrado</td></tr>
            </tbody>
          </table>
        </div>

        <div class="card">
          <h2 style="font-size: var(--fs-h3)">Envianos tu consulta</h2>
          <p class="form__nota">Los campos marcados con * son obligatorios.</p>
          <!-- PENDIENTE: definir el servicio de envío (por ejemplo Formspree) y reemplazar
               data-pendiente por action="URL-del-servicio" method="POST". -->
          <form class="form" data-pendiente method="POST" novalidate>
            <div class="form__campo">
              <label for="nombre">Nombre y apellido <span aria-hidden="true">*</span></label>
              <input id="nombre" name="nombre" type="text" autocomplete="name" required>
            </div>
            <div class="form__campo">
              <label for="email">Correo electrónico <span aria-hidden="true">*</span></label>
              <input id="email" name="email" type="email" autocomplete="email" required>
            </div>
            <div class="form__campo">
              <label for="telefono">Teléfono</label>
              <input id="telefono" name="telefono" type="tel" autocomplete="tel">
            </div>
            <div class="form__campo">
              <label for="asunto">Motivo de la consulta</label>
              <select id="asunto" name="asunto">
                <option>Afiliación</option>
                <option>Consulta gremial</option>
                <option>Salud y turnos</option>
                <option>Camping Pehuen Co</option>
                <option>Beneficios y convenios</option>
                <option>Otro</option>
              </select>
            </div>
            <div class="form__campo">
              <label for="mensaje">Mensaje <span aria-hidden="true">*</span></label>
              <textarea id="mensaje" name="mensaje" rows="5" required></textarea>
            </div>
            <div class="form__campo form__campo--check">
              <input id="consentimiento" name="consentimiento" type="checkbox" required>
              <label for="consentimiento">Acepto que el sindicato use mis datos solo para responder esta consulta. <span aria-hidden="true">*</span></label>
            </div>
            <div class="sr-only" aria-hidden="true"><label for="_gotcha">No completar</label><input id="_gotcha" type="text" name="_gotcha" tabindex="-1" autocomplete="off"></div>
            <button type="submit" class="btn btn--primary">Enviar consulta</button>
            <p class="form__estado" role="status"></p>
          </form>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="titulo-mapa">
      <div class="container">
        <h2 id="titulo-mapa" class="section__head">Cómo llegar</h2>
        <div class="map">
          <iframe src="https://www.google.com/maps?q=Juan+Jos%C3%A9+Paso+756,+Punta+Alta,+Buenos+Aires&amp;output=embed" title="Mapa de la sede del STM en Juan José Paso 756, Punta Alta" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
        </div>
        <p style="margin-top: var(--espacio-s)"><a href="https://www.google.com/maps/search/?api=1&amp;query=Juan+Jos%C3%A9+Paso+756,+Punta+Alta" target="_blank" rel="noopener">Abrir en Google Maps<span class="sr-only"> (se abre en una pestaña nueva)</span></a></p>
      </div>
    </section>
  </main>
""" + FOOTER
write("contacto.html", contacto)

# ---------------------------------------------------------------- 404.html
e404 = head("404.html", "Página no encontrada", "La página que buscás no existe o cambió de dirección.", noindex=True) + header("") + f"""
  <main id="contenido">
    <section class="error-page">
      <div class="container">
        <p class="eyebrow">Error 404</p>
        <h1>No encontramos esta página</h1>
        <p class="lead">Puede que la dirección esté mal escrita o que la página haya cambiado de lugar.</p>
        <div class="btn-group">
          <a href="index.html" class="btn btn--primary">Ir al inicio</a>
          <a href="contacto.html" class="btn btn--outline">Contactanos</a>
        </div>
      </div>
    </section>
  </main>
""" + FOOTER
write("404.html", e404)

# ---------------------------------------------------------------- robots / sitemap
if DEMO:
    write("robots.txt", "# Prototipo de demostración: no indexar.\nUser-agent: *\nDisallow: /\n")
else:
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOM}/sitemap.xml\n")
urls = ["", "nosotros.html", "servicios.html", "noticias.html", "normativa.html", "contacto.html"] + [p.archivo for p in PUBS]
body = "\n".join(f"  <url><loc>{DOM}/{u}</loc><lastmod>{HOY}</lastmod></url>" for u in urls)
write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n')

# ---------------------------------------------------------------- imágenes
# El escudo oficial (img/logo-stm.png) y el favicon se preparan aparte, a partir del archivo del sindicato.

for nombre, texto in [("sede-fachada", "Foto pendiente: fachada de la sede"),
                      ("consultorios", "Foto pendiente: consultorios"),
                      ("camping-pehuen-co", "Foto pendiente: camping Pehuen Co"),
                      ("sum-obra", "Foto pendiente: obra del SUM")]:
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600">
  <rect width="800" height="600" fill="#eff7fc"/>
  <rect x="0" y="0" width="800" height="600" fill="none" stroke="#75bce8" stroke-width="12" stroke-dasharray="28 18"/>
  <g fill="none" stroke="#174c77" stroke-width="10" stroke-linejoin="round" opacity=".55">
    <rect x="320" y="200" width="160" height="120" rx="16"/><circle cx="400" cy="260" r="34"/><path d="M350 200l18-24h64l18 24"/>
  </g>
  <text x="400" y="400" text-anchor="middle" font-family="Arial, sans-serif" font-size="34" font-weight="700" fill="#174c77">{texto}</text>
</svg>
"""
    (OUT / "img" / f"{nombre}.svg").write_text(svg, encoding="utf-8")

print("ok")
