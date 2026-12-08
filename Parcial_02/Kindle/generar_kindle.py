"""Genera versiones para Kindle (EPUB y PDF de página pequeña) de los apuntes del parcial 2.

Uso (desde la raíz del repositorio):
    python3 Parcial_02/Kindle/generar_kindle.py

Lee los .html fuente de Parcial_02 (no los modifica) y escribe en Parcial_02/Kindle:
    - <nombre>.epub  -> para "Enviar a Kindle" (correo, app o web)
    - <nombre>_kindle.pdf -> página de 9 x 12 cm, por si se pasa por cable USB

Las tablas se convierten en listas (en Kindle las tablas anchas no se leen bien).
Necesita pandoc, BeautifulSoup, Node y Playwright (paquete de Node) con Chromium.
"""
import pathlib
import subprocess
import sys

from bs4 import BeautifulSoup

AQUI = pathlib.Path(__file__).resolve().parent
PARCIAL = AQUI.parent

DOCUMENTOS = [
    ("Militar_Supervivencia_y_Modularidad.html", "0_Militar_Supervivencia_y_Modularidad", "PICB - Militar: Supervivencia y Modularidad"),
    ("Resumen_Militar_Al_Grano.html", "1_Militar_al_grano", "PICB - Militar al grano"),
    ("Apuntes_Segundo_Parcial_PICB_Civil.html", "2_Civil_14_preguntas", "PICB - Civil: las 14 preguntas"),
    ("Apuntes_Segundo_Parcial_PICB_Militar.html", "3_Militar_completo", "PICB - Militar completo"),
]

CSS = """
body { font-family: serif; line-height: 1.45; }
h1 { font-size: 1.5em; margin: 1.2em 0 0.4em; }
h2 { font-size: 1.25em; margin: 1.1em 0 0.3em; border-bottom: 1px solid #000; }
h3 { font-size: 1.1em; margin: 0.9em 0 0.2em; }
p { margin: 0.3em 0; }
.mem { border: 2px solid #000; padding: 0.3em 0.5em; margin: 0.6em 0; font-weight: bold; }
.mem p, .aviso p, .frase p, .exam p, .fila-t p { margin: 0; }
.exam { font-weight: bold; font-variant: small-caps; margin: 0.6em 0 0.2em; }
.frase { border-left: 4px solid #000; padding-left: 0.5em; margin: 0.5em 0; font-style: italic; }
.aviso { border: 1px dashed #000; padding: 0.3em 0.5em; margin: 0.5em 0; font-style: italic; }
.fila { margin: 0.5em 0 0.6em; }
.fila-t { font-weight: bold; margin-bottom: 0.1em; }
.fila p { margin: 0.1em 0 0.1em 0.8em; }
.formula { text-align: center; font-weight: bold; margin: 0.5em 0; }
.pq { font-size: 0.9em; }
"""

PDF_CSS = """
@page { size: 90mm 120mm; margin: 5mm 5mm 6mm 5mm; }
body { font-size: 10pt; }
h1 { page-break-before: auto; }
.mem, .fila, .frase { break-inside: avoid; }
h1, h2, h3, .exam, .fila-t { break-after: avoid; }
"""


def texto(celda):
    return celda.decode_contents().strip()


def tabla_a_lista(soup, tabla):
    filas = tabla.find_all("tr")
    cabecera = []
    bloque = soup.new_tag("div")
    for fila in filas:
        celdas = fila.find_all(["th", "td"])
        if not celdas:
            continue
        if all(c.name == "th" for c in celdas):
            cabecera = [c.get_text(" ", strip=True) for c in celdas]
            continue
        div = soup.new_tag("div", attrs={"class": "fila"})
        titulo = BeautifulSoup('<div class="fila-t"><p><strong>' + texto(celdas[0]) + "</strong></p></div>", "html.parser")
        div.append(titulo)
        for i, celda in enumerate(celdas[1:], start=1):
            contenido = texto(celda)
            if not contenido or contenido == "-":
                continue
            etiqueta = cabecera[i] if i < len(cabecera) and cabecera[i] else ""
            prefijo = f"<b>{etiqueta}:</b> " if etiqueta else ""
            div.append(BeautifulSoup(f"<p>{prefijo}{contenido}</p>", "html.parser"))
        bloque.append(div)
    tabla.replace_with(bloque)


def preparar(origen):
    soup = BeautifulSoup(origen.read_text(encoding="utf-8"), "html.parser")
    for etiqueta in soup(["script", "style"]):
        etiqueta.decompose()
    for tabla in soup.find_all("table"):
        tabla_a_lista(soup, tabla)
    # Cajas de estilo: se dejan como <div> con clase (pandoc conserva las clases de los div)
    # y su texto en negrita, para que se distingan aunque el lector ignore el CSS.
    for div in soup.select("div.info"):
        div["class"] = ["aviso"]
    for div in soup.select("div.mem, div.exam"):
        contenido = div.decode_contents()
        div.clear()
        div.append(BeautifulSoup(f"<p><strong>{contenido}</strong></p>", "html.parser"))
    for div in soup.select("div.exam"):
        div.p.strong.insert(0, "» ")
    for div in soup.select("div.frase, div.aviso"):
        contenido = div.decode_contents()
        div.clear()
        div.append(BeautifulSoup(f"<p><em>{contenido}</em></p>", "html.parser"))
    # Preguntas del resumen como subtítulos
    for q in soup.select("p.q"):
        q.name = "h3"
        del q["class"]
    # Portada: título como h1
    for t in soup.select(".portada .t"):
        t.name = "h1"
    # Contenedores sin significado
    for div in soup.select("div.junto, div.bloque, div.repaso, div.portada"):
        div.unwrap()
    # Etiqueta flotante de las secciones del resumen
    for span in soup.select("h2 span.p"):
        span.string = f" ({span.get_text(strip=True)})"
        span.unwrap()
    # h1 de portada duplicados con el título del libro: se quitan los saltos forzados
    for h in soup.find_all("h1"):
        h.attrs.pop("class", None)
    return soup


NODE_PDF = """
const { chromium } = require('playwright');
(async () => {
  const [src, out] = process.argv.slice(1);
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto(src);
  await p.pdf({ path: out, printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
"""


def main():
    AQUI.mkdir(exist_ok=True)
    css_epub = AQUI / "_kindle.css"
    css_epub.write_text(CSS, encoding="utf-8")
    temporales = [css_epub]
    if True:
        for fuente, nombre, titulo in DOCUMENTOS:
            soup = preparar(PARCIAL / fuente)
            cuerpo = soup.body.decode_contents()
            html = (
                f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>{titulo}</title>'
                f"<style>{CSS}</style></head><body>{cuerpo}</body></html>"
            )
            intermedio = AQUI / f"_{nombre}.html"
            intermedio.write_text(html, encoding="utf-8")
            temporales.append(intermedio)
            epub = AQUI / f"{nombre}.epub"
            subprocess.run(
                [
                    "pandoc", str(intermedio), "-f", "html", "-o", str(epub),
                    "--toc", "--toc-depth=2", "--split-level=1",
                    "--css", str(css_epub),
                    "--metadata", f"title={titulo}",
                    "--metadata", "lang=es",
                    "--metadata", "author=Apuntes PICB",
                ],
                check=True,
            )
            pdf_html = AQUI / f"_{nombre}_pdf.html"
            pdf_html.write_text(html.replace("</style>", PDF_CSS + "</style>"), encoding="utf-8")
            temporales.append(pdf_html)
            subprocess.run(
                ["node", "-e", NODE_PDF, pdf_html.as_uri(), str(AQUI / f"{nombre}_kindle.pdf")],
                check=True,
            )
            print("OK", epub.name, f"{nombre}_kindle.pdf")
    for t in temporales:
        t.unlink()


if __name__ == "__main__":
    sys.exit(main())
