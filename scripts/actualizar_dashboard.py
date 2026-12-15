#!/usr/bin/env python3
"""
Regenera el bloque de datos de 07-visualizaciones/dashboard.html a partir de los
archivos del repositorio (Markdown + CSV). Datos SIMULADOS.

El dashboard no tiene datos propios: todo se deriva de las tablas Markdown y de los CSV,
de modo que actualizar un documento y ejecutar este script mantiene la consistencia.

Uso: python3 scripts/actualizar_dashboard.py
"""
import csv
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def leer(p):
    return (RAIZ / p).read_text(encoding="utf-8")


def limpiar(celda):
    c = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", celda)
    c = c.replace("**", "").replace("*", "").replace("`", "")
    c = re.sub(r"<[^>]+>", "", c)
    return c.strip()


def tabla(archivo, prefijo, seccion=None):
    """Devuelve filas (listas de celdas) de las tablas cuyo primer campo empieza con `prefijo`."""
    texto = leer(archivo)
    if seccion:
        partes = re.split(r"^## ", texto, flags=re.M)
        texto = next(p for p in partes if p.startswith(seccion))
    filas = []
    for linea in texto.splitlines():
        if not linea.startswith("|"):
            continue
        celdas = [limpiar(c) for c in linea.strip().strip("|").split("|")]
        if re.match(prefijo, celdas[0]):
            filas.append(celdas)
    return filas


def numero(texto):
    m = re.search(r"(\d+(?:,\d+)?)", texto)
    return float(m.group(1).replace(",", ".")) if m else None


datos = {"nota": "Datos SIMULADOS del proyecto ficticio CitaÁgil. No es información de la CCSS."}

# Métricas semanales
datos["metricas"] = [
    {"semana": int(r["semana"]), "id": r["id_indicador"], "dimension": r["dimension"],
     "valor": float(r["valor"]), "unidad": r["unidad"]}
    for r in csv.DictReader(open(RAIZ / "05-seguimiento/metricas.csv", encoding="utf-8"))
]

# Indicadores (tablero)
datos["indicadores"] = [
    {"id": f[0], "dimension": f[1], "nombre": f[2], "base": f[3], "meta": f[4],
     "meta_num": numero(f[4]) if f[0] not in ("IND-A3",) else None,
     "actual": f[5], "tendencia": f[6], "lectura": f[7]}
    for f in tabla("05-seguimiento/indicadores.md", r"IND-")
]

# Hipótesis
datos["hipotesis"] = [
    {"id": f[0], "resumen": f[1], "estado": f[2], "experimento": f[3], "evidencia": f[4], "decisiones": f[5]}
    for f in tabla("01-intencion/hipotesis.md", r"H-\d+")
]

# Decisiones
datos["decisiones"] = [
    {"id": f[0], "semana": int(f[1].lstrip("S")), "tipo": f[2], "decision": f[3],
     "evidencia": f[4], "estado": f[5]}
    for f in tabla("06-decisiones/registro-decisiones.md", r"DEC-\d+")
]

# Riesgos
datos["riesgos"] = [
    {"id": f[0], "categoria": f[1], "riesgo": f[2], "p": int(f[3]), "i": int(f[4]),
     "nivel": int(numero(f[5])), "tendencia": f[6], "responsable": f[7], "estado": f[8]}
    for f in tabla("06-decisiones/riesgos.md", r"R-\d+")
]

# Incertidumbres
nivel = {"alto": 3, "medio": 2, "bajo": 1, "—": None}
datos["incertidumbres"] = [
    {"id": f[0], "nombre": f[1], "s5": nivel.get(f[2]), "s8": nivel.get(f[3]),
     "bloquea": f[4], "reduce": f[5]}
    for f in tabla("06-decisiones/incertidumbres.md", r"INC-\d+")
]

# Backlog
datos["actividades"] = [
    {"id": f[0], "actividad": f[1], "tipo": f[2], "vinculo": f[3], "prioridad": f[4], "estado": f[5]}
    for f in tabla("05-seguimiento/backlog.md", r"BL-\d+")
]
datos["preguntas"] = [
    {"id": f[0], "pregunta": f[1], "semana": f[2], "estado": f[3], "respuesta": f[4]}
    for f in tabla("05-seguimiento/backlog.md", r"P-\d+")
]
datos["experimentos_pendientes"] = [
    {"id": f[0], "propuesta": f[1], "hipotesis": f[2], "reduce": f[3], "prioridad": f[4], "estado": f[5]}
    for f in tabla("05-seguimiento/backlog.md", r"EXP-\d+", seccion="Experimentos pendientes")
]

# Resultados de experimentos
datos["experimentos"] = json.loads(leer("scripts/estadisticas.json"))

bloque = "/*DATOS-INICIO*/\nconst DATOS = " + json.dumps(datos, ensure_ascii=False) + ";\n/*DATOS-FIN*/"
ruta = RAIZ / "07-visualizaciones/dashboard.html"
html = ruta.read_text(encoding="utf-8")
html = re.sub(r"/\*DATOS-INICIO\*/.*?/\*DATOS-FIN\*/", lambda m: bloque, html, flags=re.S)
ruta.write_text(html, encoding="utf-8")
print(f"dashboard.html actualizado: {len(datos['metricas'])} métricas, {len(datos['hipotesis'])} hipótesis, "
      f"{len(datos['riesgos'])} riesgos, {len(datos['decisiones'])} decisiones")
