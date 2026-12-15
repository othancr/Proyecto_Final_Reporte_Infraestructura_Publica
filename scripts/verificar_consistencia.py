#!/usr/bin/env python3
"""
Verificación de consistencia del repositorio CitaÁgil (datos SIMULADOS).

Comprueba:
  1. Que las cifras clave documentadas coinciden con datos-simulados.csv.
  2. Que metricas.csv es coherente con datos-simulados.csv.
  3. Que todos los enlaces relativos (archivo y ancla) existen.
  4. Que los identificadores citados (H-, EXP-, DEC-, R-, INC-, EV-, ...) están definidos.
  5. Que el dashboard tiene datos actualizados.

Uso: python3 scripts/verificar_consistencia.py   (código de salida 1 si hay errores)
"""
import csv
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
errores, avisos = [], []


def leer(p):
    return (RAIZ / p).read_text(encoding="utf-8")


def pct(k, n):
    return f"{100 * k / n:.1f}".replace(".", ",") + " %"


# ------------------------------------------------------------ 1. Cifras clave
datos = list(csv.DictReader(open(RAIZ / "04-evidencias/datos-simulados.csv", encoding="utf-8")))
lb = [r for r in datos if r["fase"] == "LB"]
e1 = [r for r in datos if r["fase"] == "EXP-001"]
e3 = [r for r in datos if r["fase"] == "EXP-003"]
aus = lambda f: sum(1 for r in f if r["asistio"] == "no")
ctrl = [r for r in e1 if r["grupo"] == "control"]
intv = [r for r in e1 if r["grupo"] == "intervencion"]
resp = [r for r in datos if r["contacto_exp002"] == "respondio"]
olv = sum(1 for r in resp if r["causa_ausencia"] == "olvido")
lib = [r for r in e3 if r["respuesta_confirmacion"] == "libero"]
reas = [r for r in lib if r["cupo_reasignado"] == "si"]
conf = [r for r in e3 if r["respuesta_confirmacion"] == "confirmo"]
sinr = [r for r in e3 if r["respuesta_confirmacion"] == "sin_respuesta"]

esperado = {
    "04-evidencias/resultados.md": [
        pct(aus(lb), len(lb)), pct(aus(ctrl), len(ctrl)), pct(aus(intv), len(intv)),
        pct(olv, len(resp)), pct(len(reas), len(lib)), pct(aus(e3), len(e3)),
        f"{len(reas)} de {len(lib)}", f"{aus(conf)}/{len(conf)}", f"{aus(sinr)}/{len(sinr)}",
    ],
    "03-experimentos/EXP-001.md": [pct(aus(ctrl), len(ctrl)), pct(aus(intv), len(intv)), "25,5 %"],
    "03-experimentos/EXP-002.md": [pct(olv, len(resp)), f"| Olvido | {olv} |"],
    "03-experimentos/EXP-003.md": [pct(len(reas), len(lib)), pct(len(conf), len(e3)), pct(len(sinr), len(e3))],
    "01-intencion/hipotesis.md": ["25,5 %", pct(olv, len(resp)), pct(len(reas), len(lib))],
    "README.md": [pct(aus(lb), len(lb)), pct(olv, len(resp)), pct(len(reas), len(lib)), pct(aus(e3), len(e3))],
}
for archivo, cifras in esperado.items():
    if not (RAIZ / archivo).exists():
        errores.append(f"No existe {archivo}")
        continue
    texto = leer(archivo)
    for c in cifras:
        if c not in texto:
            errores.append(f"{archivo}: no aparece la cifra esperada «{c}» (calculada desde el CSV)")

# ------------------------------------------------------------ 2. metricas.csv
met = list(csv.DictReader(open(RAIZ / "05-seguimiento/metricas.csv", encoding="utf-8")))
for s in range(1, 9):
    filas = [r for r in datos if int(r["semana"]) == s]
    t2 = round(100 * aus(filas) / len(filas), 1)
    v = [m for m in met if int(m["semana"]) == s and m["id_indicador"] == "IND-T2"]
    if not v or abs(float(v[0]["valor"]) - t2) > 0.051:
        errores.append(f"metricas.csv: IND-T2 semana {s} no coincide con el CSV ({t2})")

# ------------------------------------------------------------ 3. Enlaces


def slug(texto):
    """Aproxima el algoritmo de anclas de GitHub."""
    t = texto.strip().lower()
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"[`*_\[\]]", "", t)
    t = "".join(ch for ch in t if ch.isalnum() or ch in " -" or unicodedata.category(ch) in ("Mn",))
    return t.replace(" ", "-")


def anclas(ruta):
    texto = ruta.read_text(encoding="utf-8")
    res, cont = set(), {}
    en_codigo = False
    for linea in texto.splitlines():
        if linea.startswith("```"):
            en_codigo = not en_codigo
            continue
        if en_codigo:
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", linea)
        if m:
            s = slug(m.group(2))
            n = cont.get(s, 0)
            res.add(s if n == 0 else f"{s}-{n}")
            cont[s] = n + 1
    res.update(re.findall(r'<a id="([^"]+)"', texto))
    return res


md_files = [p for p in RAIZ.rglob("*.md") if ".git" not in p.parts]
cache = {}
for p in md_files:
    texto = p.read_text(encoding="utf-8")
    texto_sin_codigo = re.sub(r"```.*?```", "", texto, flags=re.S)
    for destino in re.findall(r"\]\(([^)\s]+)\)", texto_sin_codigo):
        if destino.startswith(("http://", "https://", "mailto:")):
            continue
        ruta, _, ancla = destino.partition("#")
        objetivo = (p.parent / ruta).resolve() if ruta else p
        if not objetivo.exists():
            errores.append(f"{p.relative_to(RAIZ)}: enlace roto → {destino}")
            continue
        if ancla and objetivo.suffix == ".md":
            if objetivo not in cache:
                cache[objetivo] = anclas(objetivo)
            if ancla not in cache[objetivo]:
                errores.append(f"{p.relative_to(RAIZ)}: ancla inexistente → {destino}")

# ------------------------------------------------------------ 4. Identificadores
definiciones = {
    "H": ("01-intencion/hipotesis.md", r"^### (H-\d+)"),
    "DEC": ("06-decisiones/registro-decisiones.md", r"^### (DEC-\d+)"),
    "R": ("06-decisiones/riesgos.md", r"^### (R-\d+)"),
    "INC": ("06-decisiones/incertidumbres.md", r"^### (INC-\d+)"),
    "EV": ("04-evidencias/resultados.md", r"^## (EV-\d+)"),
    "OBS": ("04-evidencias/observaciones.md", r"^### (OBS-\d+)"),
    "ENT": ("04-evidencias/entrevistas.md", r"^### (ENT-\d+)"),
    "ACT": ("02-sistema/actores.md", r'id="act-(\d+)"'),
    "IND": ("05-seguimiento/indicadores.md", r"^### (IND-[A-Z]\d+)"),
    "BL": ("05-seguimiento/backlog.md", r"^\| (BL-\d+)"),
    "P": ("05-seguimiento/backlog.md", r"^\| (P-\d+)"),
}
definidos = {}
for pref, (archivo, patron) in definiciones.items():
    ids = set(re.findall(patron, leer(archivo), flags=re.M))
    if pref == "ACT":
        ids = {f"ACT-{i}" for i in ids}
    definidos[pref] = ids
exp_def = {p.stem for p in (RAIZ / "03-experimentos").glob("EXP-*.md")}
exp_def |= set(re.findall(r"^\| (EXP-\d+)", leer("05-seguimiento/backlog.md"), flags=re.M))

for p in md_files:
    if p.parent.name == "templates" or ".github" in p.parts:
        continue
    texto = p.read_text(encoding="utf-8")
    for pref, ids in definidos.items():
        for ref in set(re.findall(rf"\b({pref}-[A-Z]?\d+)\b", texto)):
            if pref == "P" and not re.fullmatch(r"P-\d{2}", ref):
                continue
            if ref not in ids:
                errores.append(f"{p.relative_to(RAIZ)}: {ref} citado pero no definido")
    for ref in set(re.findall(r"\b(EXP-\d{3})\b", texto)):
        if ref not in exp_def:
            errores.append(f"{p.relative_to(RAIZ)}: {ref} citado pero no definido")

# ------------------------------------------------------------ 5. Dashboard
dash = leer("07-visualizaciones/dashboard.html")
m = re.search(r"/\*DATOS-INICIO\*/(.*?)/\*DATOS-FIN\*/", dash, flags=re.S)
if not m:
    errores.append("dashboard.html: no se encontró el bloque de datos")
else:
    d = json.loads(m.group(1).strip().removeprefix("const DATOS =").rstrip(";"))
    if len(d.get("metricas", [])) != len(met):
        errores.append("dashboard.html: datos desactualizados; ejecuta scripts/actualizar_dashboard.py")

# ------------------------------------------------------------ Mermaid (opcional)
bloques = sum(leer(str(p.relative_to(RAIZ))).count("```mermaid") for p in md_files)

print(f"Archivos Markdown: {len(md_files)} · bloques Mermaid: {bloques} · registros CSV: {len(datos)}")
for a in avisos:
    print("AVISO:", a)
for e in errores:
    print("ERROR:", e)
print("✔ Consistencia verificada" if not errores else f"✘ {len(errores)} error(es)")
sys.exit(1 if errores else 0)
