#!/usr/bin/env python3
"""
Generador de datos SIMULADOS del proyecto ficticio CitaÁgil.

Todos los registros son sintéticos. No representan pacientes, citas ni
establecimientos reales de la CCSS. El script construye los datos a partir
de conteos objetivo fijos (no aleatorios) para que los resultados documentados
en 03-experimentos/ y 04-evidencias/resultados.md sean reproducibles.
Los atributos secundarios (especialidad, edad) se asignan con una semilla fija.

Uso:
    python3 scripts/generar_datos.py          # regenera los CSV
    python3 scripts/verificar_consistencia.py # comprueba cifras y enlaces
"""
import csv
import json
import math
import random
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
rng = random.Random(756)  # semilla fija: curso SINT-756

ESPECIALIDADES = ["medicina_general", "control_cronicos", "odontologia", "control_nino_sano"]
PESOS_ESP = [0.45, 0.30, 0.15, 0.10]
EDADES = ["18-39", "40-64", "65+"]
PESOS_EDAD = [0.35, 0.40, 0.25]

registros = []


def nuevo(fase, semana, ebais, grupo, perfil, **extra):
    r = {
        "id_registro": "",
        "fase": fase,
        "semana": semana,
        "ebais": ebais,
        "grupo": grupo,
        "especialidad": rng.choices(ESPECIALIDADES, PESOS_ESP)[0],
        "rango_edad": rng.choices(EDADES, PESOS_EDAD)[0],
        "perfil_barrera": perfil,
        "recordatorio_sms": "no",
        "respuesta_confirmacion": "na",
        "asistio": "si",
        "cupo_reasignado": "na",
        "asistio_reasignado": "na",
        "contacto_exp002": "na",
        "causa_ausencia": "na",
        "canal_preferido": "na",
    }
    r.update(extra)
    return r


def perfiles_barrera(n, t, h, a):
    """Lista de perfiles con barreras: transporte, horario, ambas."""
    assert t + h + a == n
    return ["transporte"] * t + ["horario"] * h + ["ambas"] * a


def bloque(fase, grupo, semanas, ebais_lista, n_barrera, abs_barrera, n_nb, abs_nb, sms):
    """Construye un bloque de citas con conteos exactos de ausencia."""
    filas = []
    # barrera: 70/60/20 proporcional
    t = round(n_barrera * 70 / 150)
    h = round(n_barrera * 60 / 150)
    a = n_barrera - t - h
    perf = perfiles_barrera(n_barrera, t, h, a)
    rng.shuffle(perf)
    asis_b = ["no"] * abs_barrera + ["si"] * (n_barrera - abs_barrera)
    rng.shuffle(asis_b)
    for p, s in zip(perf, asis_b):
        filas.append((p, s))
    asis_nb = ["no"] * abs_nb + ["si"] * (n_nb - abs_nb)
    rng.shuffle(asis_nb)
    for s in asis_nb:
        filas.append(("ninguna", s))
    rng.shuffle(filas)
    out = []
    for i, (p, s) in enumerate(filas):
        semana = semanas[i * len(semanas) // len(filas)]
        ebais = ebais_lista[i % len(ebais_lista)]
        out.append(nuevo(fase, semana, ebais, grupo, p, asistio=s,
                         recordatorio_sms="si" if sms else "no"))
    return out


# ---------------------------------------------------------------- Línea base
# Semanas 1-2, tres EBAIS ficticios, 400 citas, 88 ausencias (22,0 %)
lb = bloque("LB", "linea_base", [1, 2], ["Norte", "Centro", "Sur", "Norte", "Centro"],
            n_barrera=120, abs_barrera=36, n_nb=280, abs_nb=52, sms=False)
# Ajuste para que Sur tenga 120 y Norte/Centro 140
for i, r in enumerate(lb):
    r["ebais"] = ["Norte", "Centro", "Sur"][0 if i < 140 else (1 if i < 280 else 2)]
rng.shuffle(lb)
lb.sort(key=lambda r: r["semana"])

# ---------------------------------------------------------------- EXP-001
# Semanas 3-5, EBAIS Norte y Centro. Control 500 / Intervención 500
ctrl = bloque("EXP-001", "control", [3, 4, 5], ["Norte", "Centro"],
              n_barrera=150, abs_barrera=45, n_nb=350, abs_nb=65, sms=False)
intv = bloque("EXP-001", "intervencion", [3, 4, 5], ["Norte", "Centro"],
              n_barrera=150, abs_barrera=43, n_nb=350, abs_nb=39, sms=True)
exp1 = ctrl + intv
exp1.sort(key=lambda r: r["semana"])

# ---------------------------------------------------------------- EXP-002
# Seguimiento telefónico de las 280 ausencias de LB y EXP-001
ausentes = [r for r in lb + exp1 if r["asistio"] == "no"]
assert len(ausentes) == 280
aus_b = [r for r in ausentes if r["perfil_barrera"] != "ninguna"]
aus_nb = [r for r in ausentes if r["perfil_barrera"] == "ninguna"]
rng.shuffle(aus_b)
rng.shuffle(aus_nb)

# 55 respondientes con barrera, 65 sin barrera
tr = [r for r in aus_b if r["perfil_barrera"] in ("transporte", "ambas")]
resp_b = []
for r in tr[:26]:
    r["causa_ausencia"] = "transporte"
    resp_b.append(r)
hr = [r for r in aus_b if r["perfil_barrera"] in ("horario", "ambas") and r not in resp_b]
for r in hr[:24]:
    r["causa_ausencia"] = "horario_laboral"
    resp_b.append(r)
resto_b = [r for r in aus_b if r not in resp_b]
for r, c in zip(resto_b[:5], ["olvido", "olvido", "comunicacion", "comunicacion", "comunicacion"]):
    r["causa_ausencia"] = c
    resp_b.append(r)

causas_nb = (["olvido"] * 30 + ["comunicacion"] * 14 + ["ya_no_necesitaba"] * 10 +
             ["cuidado_familiar"] * 7 + ["otro"] * 4)
rng.shuffle(causas_nb)
resp_nb = aus_nb[:65]
for r, c in zip(resp_nb, causas_nb):
    r["causa_ausencia"] = c

respondientes = resp_b + resp_nb
assert len(respondientes) == 120
for r in respondientes:
    r["contacto_exp002"] = "respondio"
no_resp = [r for r in ausentes if r["contacto_exp002"] == "na"]
rng.shuffle(no_resp)
for i, r in enumerate(no_resp):
    r["contacto_exp002"] = "numero_invalido" if i < 38 else "no_contesto"

# Canal preferido: WhatsApp 58, llamada 31, SMS 22, correo 9.
# Las personas de 65+ se asignan primero a "llamada".
mayores = [r for r in respondientes if r["rango_edad"] == "65+"]
otros = [r for r in respondientes if r["rango_edad"] != "65+"]
canales_m = (["llamada"] * min(len(mayores), 24))
canales_m += ["whatsapp"] * (len(mayores) - len(canales_m))
for r, c in zip(mayores, canales_m):
    r["canal_preferido"] = c
falt = {"whatsapp": 58 - canales_m.count("whatsapp"),
        "llamada": 31 - canales_m.count("llamada"), "sms": 22, "correo": 9}
pool = [c for c, n in falt.items() for _ in range(n)]
assert len(pool) == len(otros), (len(pool), len(otros))
rng.shuffle(pool)
for r, c in zip(otros, pool):
    r["canal_preferido"] = c

# ---------------------------------------------------------------- EXP-003
# Semanas 6-8, EBAIS Norte, 240 citas con solicitud de confirmación a 72 h
exp3 = []
estados = (["confirmo_si"] * 140 + ["confirmo_no"] * 8 +
           ["libero_reasig_si"] * 17 + ["libero_reasig_no"] * 3 + ["libero_sin_reasig"] * 16 +
           ["sin_resp_si"] * 41 + ["sin_resp_no"] * 15)
assert len(estados) == 240
rng.shuffle(estados)
perf3 = perfiles_barrera(72, 34, 28, 10) + ["ninguna"] * 168
rng.shuffle(perf3)
for i, (e, p) in enumerate(zip(estados, perf3)):
    semana = [6, 7, 8][i * 3 // 240]
    r = nuevo("EXP-003", semana, "Norte", "piloto", p, recordatorio_sms="si")
    if e.startswith("confirmo"):
        r["respuesta_confirmacion"] = "confirmo"
        r["asistio"] = "si" if e.endswith("si") else "no"
    elif e.startswith("libero"):
        r["respuesta_confirmacion"] = "libero"
        r["asistio"] = "liberado"
        if e == "libero_sin_reasig":
            r["cupo_reasignado"] = "no"
        else:
            r["cupo_reasignado"] = "si"
            r["asistio_reasignado"] = "si" if e.endswith("si") else "no"
    else:
        r["respuesta_confirmacion"] = "sin_respuesta"
        r["asistio"] = "si" if e.endswith("si") else "no"
    exp3.append(r)

registros = lb + exp1 + exp3
for i, r in enumerate(registros, 1):
    r["id_registro"] = f"SIM-{i:05d}"

campos = list(registros[0].keys())
with open(RAIZ / "04-evidencias" / "datos-simulados.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=campos)
    w.writeheader()
    w.writerows(registros)

# ---------------------------------------------------------------- Estadística


def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - m, c + m


def ztest(k1, n1, k2, n2):
    p1, p2 = k1 / n1, k2 / n2
    p = (k1 + k2) / (n1 + n2)
    se = math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    z = (p1 - p2) / se
    pval = math.erfc(abs(z) / math.sqrt(2))
    return z, pval


def tasa(filas):
    n = len(filas)
    k = sum(1 for r in filas if r["asistio"] == "no")
    return k, n


def perdidos(filas):
    """Cupos perdidos = ausencias sin aviso + cupos liberados no aprovechados."""
    k = 0
    for r in filas:
        if r["asistio"] == "no":
            k += 1
        elif r["asistio"] == "liberado":
            if r["cupo_reasignado"] == "no" or r["asistio_reasignado"] == "no":
                k += 1
    return k


est = {}
k, n = tasa(lb)
est["lb"] = {"n": n, "ausencias": k, "tasa": k / n,
             "por_ebais": {e: tasa([r for r in lb if r["ebais"] == e]) for e in ["Norte", "Centro", "Sur"]}}
kc, nc = tasa(ctrl)
ki, ni = tasa(intv)
z, pv = ztest(kc, nc, ki, ni)
est["exp001"] = {"control": [kc, nc, kc / nc], "intervencion": [ki, ni, ki / ni],
                 "dif_pp": (kc / nc - ki / ni) * 100, "red_rel": 1 - (ki / ni) / (kc / nc), "z": z, "p": pv}
sub = {}
for nombre, cond in [("con_barrera", lambda r: r["perfil_barrera"] != "ninguna"),
                     ("sin_barrera", lambda r: r["perfil_barrera"] == "ninguna")]:
    a = tasa([r for r in ctrl if cond(r)])
    b = tasa([r for r in intv if cond(r)])
    zz, pp = ztest(a[0], a[1], b[0], b[1])
    sub[nombre] = {"control": a, "intervencion": b, "red_rel": 1 - (b[0] / b[1]) / (a[0] / a[1]), "p": pp}
est["exp001"]["subgrupos"] = sub

cont = {}
for r in ausentes:
    cont[r["contacto_exp002"]] = cont.get(r["contacto_exp002"], 0) + 1
causas = {}
for r in respondientes:
    causas[r["causa_ausencia"]] = causas.get(r["causa_ausencia"], 0) + 1
canales = {}
for r in respondientes:
    canales[r["canal_preferido"]] = canales.get(r["canal_preferido"], 0) + 1
canales_65 = {}
for r in mayores:
    canales_65[r["canal_preferido"]] = canales_65.get(r["canal_preferido"], 0) + 1
lo, hi = wilson(causas["olvido"], 120)
est["exp002"] = {"contacto": cont, "causas": causas, "olvido_ic95": [lo, hi],
                 "canales": canales, "canales_65": canales_65, "n_65": len(mayores)}

resp = {}
for r in exp3:
    resp[r["respuesta_confirmacion"]] = resp.get(r["respuesta_confirmacion"], 0) + 1
lib = [r for r in exp3 if r["respuesta_confirmacion"] == "libero"]
reas = [r for r in lib if r["cupo_reasignado"] == "si"]
lo3, hi3 = wilson(len(reas), len(lib))
sin_aviso = sum(1 for r in exp3 if r["asistio"] == "no")
est["exp003"] = {"n": len(exp3), "respuestas": resp,
                 "abs_confirmo": sum(1 for r in exp3 if r["respuesta_confirmacion"] == "confirmo" and r["asistio"] == "no"),
                 "abs_sin_resp": sum(1 for r in exp3 if r["respuesta_confirmacion"] == "sin_respuesta" and r["asistio"] == "no"),
                 "liberados": len(lib), "reasignados": len(reas), "tasa_reasig": len(reas) / len(lib),
                 "ic95_reasig": [lo3, hi3],
                 "reasig_atendidos": sum(1 for r in reas if r["asistio_reasignado"] == "si"),
                 "ausencia_sin_aviso": sin_aviso, "tasa_sin_aviso": sin_aviso / len(exp3),
                 "cupos_perdidos": perdidos(exp3), "tasa_perdidos": perdidos(exp3) / len(exp3)}

# ---------------------------------------------------------------- Métricas semanales
# Indicadores derivados de datos (se calculan) + indicadores de proceso (se declaran
# y deben coincidir con 05-seguimiento/backlog.md y 06-decisiones/registro-decisiones.md)
proceso = {
    # semana: (IND-E1 % actividades completadas, IND-E2 experimentos iniciados acum,
    #          IND-A1 hipótesis con evidencia acum, IND-A2 % decisiones con evidencia citada,
    #          IND-A3 preguntas abiertas acum, IND-T3 actores involucrados acum,
    #          IND-V3 horas adicionales personal por semana)
    1: (100, 0, 0, 0, 4, 3, 0.0),
    2: (80, 0, 0, 50, 6, 4, 0.0),
    3: (83, 2, 0, 67, 7, 5, 1.0),
    4: (75, 2, 1, 67, 9, 6, 1.0),
    5: (86, 2, 3, 80, 11, 7, 1.5),
    6: (71, 3, 4, 71, 13, 8, 2.0),
    7: (78, 3, 5, 75, 14, 9, 2.0),
    8: (70, 3, 6, 70, 15, 9, 2.5),
}
metricas = []


def add(sem, ind, dim, valor, unidad, fuente):
    metricas.append({"semana": sem, "id_indicador": ind, "dimension": dim,
                     "valor": round(valor, 1) if isinstance(valor, float) else valor,
                     "unidad": unidad, "fuente": fuente})


recuperados_acum = 0
for s in range(1, 9):
    filas = [r for r in registros if r["semana"] == s]
    pe, ex, hip, dec, preg, act, horas = proceso[s]
    add(s, "IND-E1", "ejecucion", pe, "%", "05-seguimiento/backlog.md")
    add(s, "IND-E2", "ejecucion", ex, "experimentos", "03-experimentos/README.md")
    add(s, "IND-A1", "aprendizaje", hip, "hipotesis", "01-intencion/hipotesis.md")
    add(s, "IND-A2", "aprendizaje", dec, "%", "06-decisiones/registro-decisiones.md")
    add(s, "IND-A3", "aprendizaje", preg, "preguntas", "05-seguimiento/backlog.md")
    k, n = tasa(filas)
    conf = sum(1 for r in filas if r["respuesta_confirmacion"] in ("confirmo", "libero"))
    add(s, "IND-T1", "transformacion", 100 * conf / n, "%", "04-evidencias/datos-simulados.csv")
    add(s, "IND-T2", "transformacion", 100 * k / n, "%", "04-evidencias/datos-simulados.csv")
    add(s, "IND-T3", "transformacion", act, "actores", "02-sistema/actores.md")
    add(s, "IND-V1", "valor", 100 * perdidos(filas) / n, "%", "04-evidencias/datos-simulados.csv")
    recuperados_acum += sum(1 for r in filas if r["asistio_reasignado"] == "si")
    add(s, "IND-V2", "valor", recuperados_acum, "cupos", "04-evidencias/datos-simulados.csv")
    add(s, "IND-V3", "valor", horas, "h/semana", "04-evidencias/observaciones.md")

with open(RAIZ / "05-seguimiento" / "metricas.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(metricas[0].keys()))
    w.writeheader()
    w.writerows(metricas)

with open(RAIZ / "scripts" / "estadisticas.json", "w", encoding="utf-8") as f:
    json.dump(est, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    print(json.dumps(est, ensure_ascii=False, indent=1))
    for m in metricas:
        if m["id_indicador"] in ("IND-T1", "IND-T2", "IND-V1", "IND-V2"):
            print(m["semana"], m["id_indicador"], m["valor"])
