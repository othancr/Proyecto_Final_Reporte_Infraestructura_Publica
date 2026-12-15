#!/usr/bin/env python3
"""Verificación documental de InfraReporte; no certifica validez empírica."""
import argparse
import re
import shutil
import subprocess
import tempfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = {
    "README.md", "AGENTS.md", "CHANGELOG.md",
    "01-intencion/problema.md", "01-intencion/transformacion.md",
    "01-intencion/propuesta-valor.md", "01-intencion/hipotesis.md", "01-intencion/catalogo-reportes.md",
    "02-sistema/actores.md", "02-sistema/procesos.md", "02-sistema/dependencias.md",
    "02-sistema/restricciones.md", "02-sistema/priorizacion.md", "03-experimentos/README.md",
    "03-experimentos/EXP-001.md", "03-experimentos/EXP-002.md", "03-experimentos/EXP-003.md",
    "04-evidencias/observaciones.md", "04-evidencias/entrevistas.md", "04-evidencias/resultados.md",
    "05-seguimiento/indicadores.md", "05-seguimiento/backlog.md",
    "05-seguimiento/aprendizaje.md", "05-seguimiento/estado-proyecto.md", "05-seguimiento/hoja-de-ruta.md",
    "06-decisiones/riesgos.md", "06-decisiones/incertidumbres.md",
    "06-decisiones/escenarios.md", "06-decisiones/registro-decisiones.md",
    "07-visualizaciones/flujo-actual.md", "07-visualizaciones/flujo-propuesto.md",
    "07-visualizaciones/mapa-actores.md", "07-visualizaciones/mapa-sistema.md",
    "07-visualizaciones/evolucion-proyecto.md", "07-visualizaciones/dashboard.html",
    "07-visualizaciones/prototipo.html", "08-comunicacion/resumen-ejecutivo.md",
    "08-comunicacion/narrativa-transformacion.md", "08-comunicacion/presentacion.html",
    "08-comunicacion/retroalimentacion.md"
}
RETIRED = {
    "04-evidencias/datos-simulados.csv", "05-seguimiento/metricas.csv",
    "scripts/generar_datos.py", "scripts/actualizar_dashboard.py",
    "scripts/estadisticas.json", "scripts/configurar_github.sh",
    ".github/configuracion/issues.json", ".github/configuracion/milestones.json"
}
IDS = re.compile(r"\b(?:H|EXP|IND|ACT|DEP|OBS|BL|APR|R|INC|ESC|DEC)-\d+\b")
DEFS = re.compile(r"^(?:#{1,6}\s+|\|\s*)([A-Z]+-\d+)(?=\s|\||$)")
LINK = re.compile(r"\]\(([^)\s]+)\)")
FENCE = re.compile(r"^\s*(" + chr(96)*3 + r"|~~~)")

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.anchors, self.scripts = [], set(), []
        self.script = None
        self.slides = 0
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.anchors.add(attrs["id"])
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])
        if tag == "script":
            self.script = []
        if tag == "section" and "slide" in attrs.get("class", "").split():
            self.slides += 1
    def handle_data(self, data):
        if self.script is not None:
            self.script.append(data)
    def handle_endtag(self, tag):
        if tag == "script" and self.script is not None:
            self.scripts.append("".join(self.script))
            self.script = None

def markdown(text):
    prose, diagrams = [], 0
    opened = False
    for line in text.splitlines():
        if FENCE.match(line):
            if not opened and line.strip().endswith("mermaid"):
                diagrams += 1
            opened = not opened
        elif not opened:
            prose.append(line)
    return prose, diagrams, opened

def anchors(path):
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".html":
        page = Page()
        page.feed(text)
        return page.anchors
    result = set()
    for line in markdown(text)[0]:
        m = re.match(r"^#{1,6}\s+(.*)$", line)
        if m:
            slug = "".join(c for c in m.group(1).lower() if c.isalnum() or c in " -").replace(" ", "-")
            result.add(slug)
    return result

def audit(root, required=REQUIRED, retired=RETIRED):
    errors = []
    for name in sorted(required):
        if not (root / name).is_file():
            errors.append("Falta archivo obligatorio: " + name)
    for name in sorted(retired):
        if (root / name).exists():
            errors.append("Contenido heredado incompatible: " + name)
    md = [p for p in root.rglob("*.md") if ".git" not in p.parts]
    html = [p for p in root.rglob("*.html") if ".git" not in p.parts]
    defs, references, links = set(), [], []
    diagrams = js = 0
    for path in md:
        prose, count, opened = markdown(path.read_text(encoding="utf-8"))
        diagrams += count
        if opened:
            errors.append(f"Bloque sin cerrar: {path.relative_to(root)}")
        for line in prose:
            m = DEFS.match(line)
            if m and IDS.fullmatch(m.group(1)):
                defs.add(m.group(1))
            references.extend((path, ident) for ident in IDS.findall(line))
            links.extend((path, target) for target in LINK.findall(line))
    for path in html:
        page = Page()
        body = path.read_text(encoding="utf-8")
        page.feed(body)
        links.extend((path, target) for target in page.links)
        if path.name == "presentacion.html" and page.slides != 8:
            errors.append("La presentación no tiene 8 diapositivas")
        if not body.lower().startswith("<!doctype html>") or not body.strip().lower().endswith("</html>"):
            errors.append(f"HTML incompleto: {path.relative_to(root)}")
        for script in page.scripts:
            if shutil.which("node"):
                proc = subprocess.run(["node", "--check", "-"], input=script, text=True, capture_output=True)
                js += 1
                if proc.returncode:
                    errors.append(f"JavaScript inválido: {path.relative_to(root)}: {proc.stderr}")
    for path, ident in references:
        if ident not in defs:
            errors.append(f"ID no definido: {path.relative_to(root)}: {ident}")
    relative = 0
    for path, target in links:
        u = urlsplit(target)
        if u.scheme or u.netloc:
            continue
        relative += 1
        dest = (path.parent / unquote(u.path)).resolve() if u.path else path
        if not dest.exists() or not dest.is_relative_to(root.resolve()):
            errors.append(f"Enlace roto: {path.relative_to(root)}: {target}")
        elif u.fragment and dest.is_file() and dest.suffix in (".md", ".html"):
            if unquote(u.fragment) not in anchors(dest):
                errors.append(f"Ancla no encontrada: {path.relative_to(root)}: {target}")
    return errors, (len(md), len(html), relative, len(defs), diagrams, js)

def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "a.md").write_text("# H-01\n[OK](b.md)\n", encoding="utf-8")
        (root / "b.md").write_text("# Destino\n", encoding="utf-8")
        assert not audit(root, {"a.md", "b.md"}, {"old.csv"})[0]
        (root / "a.md").write_text("# H-01\nH-99 [roto](no.md) [ancla](b.md#ausente)\n", encoding="utf-8")
        (root / "old.csv").write_text("legacy", encoding="utf-8")
        errors, _ = audit(root, {"a.md", "b.md"}, {"old.csv"})
        assert all(any(label in e for e in errors) for label in
                   ("ID no definido", "Enlace roto", "Ancla no encontrada", "Contenido heredado"))
    print("Autopruebas correctas: caso válido, enlace, ancla, ID y legado.")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    errors, stats = audit(args.root.resolve())
    print("Markdown: %d | HTML: %d | enlaces relativos: %d | IDs: %d | Mermaid: %d | JS comprobados: %d" % stats)
    for error in errors:
        print("ERROR:", error)
    print("Errores:", len(errors))
    print("Alcance: estructura y referencias; no valida evidencia, renderización, accesibilidad ni funcionamiento interactivo.")
    return bool(errors)

if __name__ == "__main__":
    raise SystemExit(main())
