#!/usr/bin/env python3
"""Genera el entrenador de preguntas cortas (HTML) y su versión Markdown.

Uso: generar_cortas.py <banco.txt> --clave <id> --html <salida> --md <salida>
Formato del banco: "# título", "## tema", "? pregunta" ("?! " si es prioritaria),
"= respuesta modelo", "- idea clave". Las claves de progreso salen del texto de la
pregunta: si se cambia el enunciado, se pierde el progreso guardado de esa pregunta.
"""
import argparse, hashlib, html, json, pathlib, sys

a = argparse.ArgumentParser()
a.add_argument("banco"); a.add_argument("--clave", required=True)
a.add_argument("--html", required=True); a.add_argument("--md", required=True)
a = a.parse_args()

titulo, tema, qs = None, None, []
for n, l in enumerate(pathlib.Path(a.banco).read_text("utf-8").splitlines(), 1):
    if l.startswith("## "): tema = l[3:]
    elif l.startswith("# "): titulo = titulo or l[2:]
    elif l.startswith("?"):
        p = l.startswith("?!"); q = l[2 if p else 1:].strip()
        qs.append({"id": hashlib.sha1(q.encode()).hexdigest()[:10], "t": tema, "p": p, "q": q, "r": "", "k": []})
    elif l.startswith("= "): qs[-1]["r"] = l[2:]
    elif l.startswith("- "): qs[-1]["k"].append(l[2:])
    elif l.strip(): sys.exit(f"Línea {n} no reconocida: {l}")
for q in qs:
    if not (q["t"] and q["r"] and q["k"]): sys.exit(f"Pregunta incompleta: {q['q']}")
if len({q["id"] for q in qs}) != len(qs): sys.exit("Hay preguntas repetidas")

pl = (pathlib.Path(__file__).parent / "plantilla_cortas.html").read_text("utf-8")
datos = json.dumps(qs, ensure_ascii=False).replace("<", "\\u003c")
pathlib.Path(a.html).write_text(pl.replace("{{TITULO}}", html.escape(titulo)).replace("{{CLAVE}}", a.clave).replace("{{DATOS}}", datos), "utf-8")

md, tema = [f"# {titulo}", "", "Preguntas originales sacadas de los apuntes; no son de exámenes anteriores. ⭐ = prioritaria. Tapa la respuesta y contesta antes de leerla."], None
for n, q in enumerate(qs, 1):
    if q["t"] != tema: tema = q["t"]; md += ["", f"## {tema}"]
    md += ["", f"**{n}. {q['q']}**{' ⭐' if q['p'] else ''}", "", q["r"]]
pathlib.Path(a.md).write_text("\n".join(md) + "\n", "utf-8")
print(f"{len(qs)} preguntas, {sum(q['p'] for q in qs)} prioritarias")
