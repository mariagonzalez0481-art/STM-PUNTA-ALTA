"""Lectura de las publicaciones (noticias y actividades) y preparación de sus fotos.

Cada publicación es una carpeta dentro de contenido/publicaciones/ con:
  - publicacion.md : datos entre líneas '---' y luego el texto (ver _plantilla/publicacion.md)
  - las fotos (.jpg, .jpeg, .png, .webp) nombradas en las líneas 'foto:' de los datos

Las fotos se convierten a WebP en dos tamaños (miniatura y ampliada), se corrige la
orientación del celular y se eliminan los metadatos (ubicación GPS, modelo de cámara).
Requiere Pillow:  pip install pillow
"""
from __future__ import annotations

import html
import os
import re
from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CONTENIDO = Path(os.environ.get("STM_CONTENIDO", RAIZ / "contenido" / "publicaciones"))

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
TIPOS = {"noticia": "Noticia", "actividad": "Actividad"}
EXT_FOTO = {".jpg", ".jpeg", ".png", ".webp"}
ANCHO_MINI, ANCHO_GRANDE = 800, 1600  # píxeles del lado más largo


class ErrorPublicacion(Exception):
    pass


@dataclass
class Foto:
    archivo: str          # nombre original en la carpeta de la publicación
    descripcion: str      # texto alternativo y epígrafe
    mini: str = ""        # ruta pública (relativa a sitio/) de la miniatura
    grande: str = ""      # ruta pública de la versión ampliada
    w_mini: int = 0
    h_mini: int = 0
    w_grande: int = 0
    h_grande: int = 0


@dataclass
class Publicacion:
    slug: str
    titulo: str
    fecha: str            # AAAA-MM-DD
    tipo: str             # Noticia | Actividad
    categoria: str
    resumen: str
    cuerpo_html: str
    fuente: str = ""
    fuente_url: str = ""
    en_revision: bool = False
    fotos: list[Foto] = field(default_factory=list)

    @property
    def archivo(self) -> str:
        return f"noticia-{self.slug}.html"

    @property
    def fecha_txt(self) -> str:
        a, m, d = self.fecha.split("-")
        return f"{int(d)} de {MESES[int(m) - 1]} de {a}"


# ------------------------------------------------------------------ texto
def _inline(texto: str) -> str:
    """Escapa HTML y aplica **negrita**, *cursiva* y [enlaces](https://...)."""
    t = html.escape(texto, quote=True)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", t)

    def enlace(m):
        etiqueta, url = m.group(1), m.group(2)
        if url.startswith(("http://", "https://")):
            return (f'<a href="{url}" target="_blank" rel="noopener">{etiqueta}'
                    f'<span class="sr-only"> (se abre en una pestaña nueva)</span></a>')
        return f'<a href="{url}">{etiqueta}</a>'

    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", enlace, t)


def texto_a_html(texto: str) -> str:
    """Convierte el cuerpo: párrafos separados por línea en blanco, listas con '- ',
    subtítulos con '## '."""
    bloques, salida = re.split(r"\n\s*\n", texto.strip()), []
    for b in bloques:
        lineas = [l.strip() for l in b.strip().splitlines() if l.strip()]
        if not lineas:
            continue
        if all(l.startswith("- ") for l in lineas):
            items = "".join(f"<li>{_inline(l[2:])}</li>" for l in lineas)
            salida.append(f"<ul>{items}</ul>")
        elif lineas[0].startswith("## ") and len(lineas) == 1:
            salida.append(f"<h2>{_inline(lineas[0][3:])}</h2>")
        else:
            salida.append(f"<p>{_inline(' '.join(lineas))}</p>")
    return "\n".join(salida)


def _leer(carpeta: Path) -> Publicacion:
    archivo = carpeta / "publicacion.md"
    crudo = archivo.read_text(encoding="utf-8").replace("\r\n", "\n")
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", crudo, re.S)
    if not m:
        raise ErrorPublicacion(f"{archivo}: faltan las líneas '---' que encierran los datos.")
    datos, fotos = {}, []
    for n, linea in enumerate(m.group(1).splitlines(), 2):
        if not linea.strip() or linea.lstrip().startswith("#"):
            continue
        if ":" not in linea:
            raise ErrorPublicacion(f"{archivo}, línea {n}: se esperaba 'clave: valor'.")
        clave, valor = (s.strip() for s in linea.split(":", 1))
        clave = clave.lower()
        if clave == "foto":
            if "|" not in valor:
                raise ErrorPublicacion(f"{archivo}, línea {n}: la foto necesita una descripción: "
                                       "'foto: archivo.jpg | Descripción de lo que se ve'.")
            nombre, desc = (s.strip() for s in valor.split("|", 1))
            if not (carpeta / nombre).is_file():
                raise ErrorPublicacion(f"{archivo}, línea {n}: no existe la foto '{nombre}' en la carpeta.")
            if not desc:
                raise ErrorPublicacion(f"{archivo}, línea {n}: falta la descripción de '{nombre}'.")
            fotos.append(Foto(nombre, desc))
        else:
            datos[clave] = valor

    for req in ("titulo", "fecha", "tipo", "resumen"):
        if not datos.get(req):
            raise ErrorPublicacion(f"{archivo}: falta el dato obligatorio '{req}'.")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", datos["fecha"]):
        raise ErrorPublicacion(f"{archivo}: la fecha debe tener el formato AAAA-MM-DD.")
    tipo = TIPOS.get(datos["tipo"].lower())
    if not tipo:
        raise ErrorPublicacion(f"{archivo}: 'tipo' debe ser Noticia o Actividad.")
    cuerpo = m.group(2).strip()
    if not cuerpo:
        raise ErrorPublicacion(f"{archivo}: falta el texto de la publicación (debajo de los datos).")

    sobrantes = [p.name for p in carpeta.iterdir()
                 if p.suffix.lower() in EXT_FOTO and p.name not in {f.archivo for f in fotos}]
    if sobrantes:
        print(f"  Aviso: {carpeta.name} tiene fotos sin línea 'foto:' (no se publican): {', '.join(sobrantes)}")

    slug = re.sub(r"[^a-z0-9-]", "", carpeta.name.lower())
    return Publicacion(
        slug=slug, titulo=datos["titulo"], fecha=datos["fecha"], tipo=tipo,
        categoria=datos.get("categoria", tipo), resumen=datos["resumen"],
        cuerpo_html=texto_a_html(cuerpo), fuente=datos.get("fuente", ""),
        fuente_url=datos.get("fuente_url", ""),
        en_revision=datos.get("estado", "").lower() in {"en revision", "en revisión", "a confirmar"},
        fotos=fotos,
    )


# ------------------------------------------------------------------ fotos
def _preparar_fotos(pub: Publicacion, carpeta: Path, salida: Path) -> None:
    if not pub.fotos:
        return
    try:
        from PIL import Image, ImageOps
    except ImportError as e:  # pragma: no cover
        raise ErrorPublicacion("Para procesar fotos hace falta Pillow: pip install pillow") from e

    destino = salida / "img" / "publicaciones" / pub.slug
    destino.mkdir(parents=True, exist_ok=True)
    usados = set()
    for foto in pub.fotos:
        base = re.sub(r"[^a-z0-9-]", "-", Path(foto.archivo).stem.lower()).strip("-") or "foto"
        origen = carpeta / foto.archivo
        for ancho, sufijo in ((ANCHO_MINI, "mini"), (ANCHO_GRANDE, "grande")):
            nombre = f"{base}-{sufijo}.webp"
            usados.add(nombre)
            ruta = destino / nombre
            if not ruta.exists() or ruta.stat().st_mtime < origen.stat().st_mtime:
                with Image.open(origen) as im:
                    im = ImageOps.exif_transpose(im).convert("RGB")
                    lado = max(im.width, im.height)  # el límite se aplica al lado más largo
                    if lado > ancho:
                        f = ancho / lado
                        im = im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS)
                    im.save(ruta, "WEBP", quality=80, method=6)  # sin EXIF: se descartan metadatos
            with Image.open(ruta) as im:
                w, h = im.size
            publica = f"img/publicaciones/{pub.slug}/{nombre}"
            if sufijo == "mini":
                foto.mini, foto.w_mini, foto.h_mini = publica, w, h
            else:
                foto.grande, foto.w_grande, foto.h_grande = publica, w, h
    for viejo in destino.iterdir():  # limpia fotos que ya no se usan
        if viejo.name not in usados:
            viejo.unlink()


def cargar(salida: Path) -> list[Publicacion]:
    """Devuelve las publicaciones ordenadas de la más nueva a la más vieja."""
    if not CONTENIDO.is_dir():
        return []
    pubs, errores = [], []
    for carpeta in sorted(CONTENIDO.iterdir()):
        if not carpeta.is_dir() or carpeta.name.startswith(("_", ".")):
            continue
        try:
            pub = _leer(carpeta)
            _preparar_fotos(pub, carpeta, salida)
            pubs.append(pub)
        except ErrorPublicacion as e:
            errores.append(str(e))
    if errores:
        raise SystemExit("No se generó el sitio. Revisá estas publicaciones:\n- " + "\n- ".join(errores))
    slugs = [p.slug for p in pubs]
    duplicados = {s for s in slugs if slugs.count(s) > 1}
    if duplicados:
        raise SystemExit(f"Hay carpetas de publicaciones con el mismo nombre: {duplicados}")
    # Borra fotos de publicaciones eliminadas
    raiz_img = salida / "img" / "publicaciones"
    if raiz_img.is_dir():
        for d in raiz_img.iterdir():
            if d.is_dir() and d.name not in slugs:
                for f in d.iterdir():
                    f.unlink()
                d.rmdir()
    return sorted(pubs, key=lambda p: (p.fecha, p.slug), reverse=True)
