# Resultados y registro de evidencias

> ⚠️ **Todas las evidencias son simuladas.** Las cifras se calculan a partir de [datos-simulados.csv](datos-simulados.csv) (1 640 registros sintéticos) y son reproducibles con [`scripts/generar_datos.py`](../scripts/generar_datos.py). La verificación automática está en [`scripts/verificar_consistencia.py`](../scripts/verificar_consistencia.py).

## Diccionario de datos de `datos-simulados.csv`

| Columna | Valores | Descripción |
|---|---|---|
| `id_registro` | SIM-00001 … SIM-01640 | Identificador sintético de la cita |
| `fase` | LB, EXP-001, EXP-003 | Línea base (S1–S2), EXP-001 (S3–S5), EXP-003 (S6–S8) |
| `semana` | 1–8 | Semana del proyecto simulado |
| `ebais` | Norte, Centro, Sur | EBAIS ficticio |
| `grupo` | linea_base, control, intervencion, piloto | Brazo del experimento |
| `especialidad` | medicina_general, control_cronicos, odontologia, control_nino_sano | Tipo de cita |
| `rango_edad` | 18-39, 40-64, 65+ | Rango de edad |
| `perfil_barrera` | ninguna, transporte, horario, ambas | Barrera registrada administrativamente |
| `recordatorio_sms` | si, no | Recibió recordatorio |
| `respuesta_confirmacion` | confirmo, libero, sin_respuesta, na | Solo EXP-003 |
| `asistio` | si, no, liberado | `liberado` = la persona liberó el cupo antes de la cita |
| `cupo_reasignado` | si, no, na | Si el cupo liberado se reasignó |
| `asistio_reasignado` | si, no, na | Asistencia de la persona que recibió el cupo |
| `contacto_exp002` | respondio, no_contesto, numero_invalido, na | Resultado de la llamada de EXP-002 (solo ausencias de LB y EXP-001) |
| `causa_ausencia` | olvido, transporte, horario_laboral, comunicacion, ya_no_necesitaba, cuidado_familiar, otro, na | Causa principal declarada |
| `canal_preferido` | whatsapp, llamada, sms, correo, na | Canal declarado en EXP-002 |

**Definiciones operativas**

- *Tasa de ausencia (sin aviso)* = registros con `asistio = no` / total de registros.
- *Cupos perdidos* = ausencias sin aviso + cupos liberados no reasignados + cupos reasignados a los que la persona no asistió.

## Registro de evidencias

| ID | Evidencia | Tipo | Fuente | Hipótesis |
|---|---|---|---|---|
| EV-001 | Línea base de ausentismo | Cuantitativa | CSV, `fase = LB` | H-01, H-02 |
| EV-002 | Resultado global de EXP-001 | Cuantitativa | CSV, `fase = EXP-001` | H-01 |
| EV-003 | Subgrupos de barrera en EXP-001 | Cuantitativa | CSV | H-03 |
| EV-004 | Causas de ausencia | Cuantitativa (codificada) | CSV, `causa_ausencia` | H-02, H-03 |
| EV-005 | Contactabilidad | Cuantitativa | CSV, `contacto_exp002` | — (riesgo R-07) |
| EV-006 | Preferencias de canal | Cuantitativa declarada | CSV, `canal_preferido` | H-05, H-08 |
| EV-007 | Respuestas a la confirmación | Cuantitativa | CSV, `fase = EXP-003` | H-04, H-09 |
| EV-008 | Reasignación de cupos | Cuantitativa | CSV | H-04 |
| EV-009 | Carga administrativa | Autorregistro | [OBS-05](observaciones.md#obs-05--registro-de-tiempo-de-reasignación) | H-07 |
| EV-010 | Observaciones de campo | Cualitativa | [observaciones.md](observaciones.md) | H-02, H-03 |
| EV-011 | Entrevistas con personal | Cualitativa | [entrevistas.md](entrevistas.md) | H-07 |
| EV-012 | Entrevistas con pacientes | Cualitativa | [entrevistas.md](entrevistas.md) | H-03, H-08 |
| EV-013 | Ausencia sin aviso y cupos perdidos en EXP-003 | Cuantitativa | CSV | H-04 |

---

## EV-001 — Línea base de ausentismo

- Semanas 1–2, tres EBAIS, **400 citas, 88 ausencias = 22,0 %**.
- Por EBAIS: Norte 28/140 (20,0 %) · Centro 34/140 (24,3 %) · Sur 26/120 (21,7 %).
- Por barrera: con barrera 36/120 (30,0 %) · sin barrera 52/280 (18,6 %).
- **Interpretación:** la línea base es consistente con la percepción del personal ("una de cada cinco"). Dos semanas no capturan variación estacional.

## EV-002 — Resultado global de EXP-001

- Control 110/500 (22,0 %) · Intervención 82/500 (16,4 %).
- Diferencia 5,6 pp · reducción relativa 25,5 % · z = 2,25 · p = 0,025.
- **Interpretación:** efecto real pero inferior al criterio de 30 % → H-01 parcialmente respaldada.

## EV-003 — Análisis por subgrupos de barrera

| Subgrupo | Control | Intervención | Reducción relativa | p |
|---|---|---|---|---|
| Sin barrera | 65/350 (18,6 %) | 39/350 (11,1 %) | 40,0 % | 0,006 |
| Con barrera | 45/150 (30,0 %) | 43/150 (28,7 %) | 4,4 % | 0,80 |

- **Interpretación:** el efecto se concentra en personas sin barreras. Respalda provisionalmente H-03.

## EV-004 — Causas de ausencia

- 120 respuestas de 280 ausencias contactadas.
- Olvido 32 (26,7 %; IC 95 % 19,6–35,2 %) · transporte 26 (21,7 %) · horario laboral 24 (20,0 %) · comunicación 17 (14,2 %) · ya no necesitaba 10 (8,3 %) · cuidado familiar 7 (5,8 %) · otro 4 (3,3 %).
- **Interpretación:** contradice H-02. Las barreras estructurales (transporte + horario) suman 41,7 %.
- **Coherencia interna:** todas las respuestas "transporte" provienen de registros con `perfil_barrera` transporte o ambas; todas las de "horario_laboral", de horario o ambas.

## EV-005 — Contactabilidad

- De 280 llamadas: respondió 120 (42,9 %) · no contestó 122 (43,6 %) · **número inválido 38 (13,6 %)**.
- **Interpretación:** al menos 13,6 % de las personas ausentes no puede ser contactada por ningún canal telefónico. Motivó [DEC-008](../06-decisiones/registro-decisiones.md#dec-008).

## EV-006 — Preferencias de canal

- General (n = 120): WhatsApp 58 (48,3 %) · llamada 31 (25,8 %) · SMS 22 (18,3 %) · correo 9 (7,5 %).
- 65+ (n = 26): llamada 24 (92,3 %) · WhatsApp 2 (7,7 %).
- **Interpretación:** WhatsApp es el canal más mencionado, pero no alcanza la mayoría (H-05 sin resolver). La preferencia por la llamada en 65+ es muy marcada (indicio para H-08). Preferencia declarada ≠ comportamiento.

## EV-007 — Respuestas a la confirmación anticipada

- EXP-003, n = 240: confirmó 148 (61,7 %) · liberó 36 (15,0 %) · sin respuesta 56 (23,3 %). Tasa de respuesta 76,7 %.
- Ausencia posterior: confirmó 8/148 (5,4 %) · sin respuesta 15/56 (26,8 %).
- **Interpretación:** la respuesta es alta. La diferencia de ausencia entre grupos es un patrón exploratorio (H-09), no una confirmación.

## EV-008 — Reasignación de cupos

- 20 de 36 cupos liberados reasignados: **55,6 %** (IC 95 % Wilson: 39,6–70,5 %).
- 17 de 20 personas reasignadas asistieron (85,0 %).
- **Interpretación:** H-04 no concluyente.

## EV-009 — Carga administrativa

- Horas adicionales registradas: S6 2,0 · S7 2,0 · S8 2,5 (total 6,5 h; ≈ 19,5 min por cupo reasignado).
- **Interpretación:** dentro del umbral de H-07 a este volumen; tendencia creciente.

## EV-010 — Observaciones de campo

Siete observaciones ([OBS-01 a OBS-07](observaciones.md)). Las más influyentes: OBS-02 (detonó EXP-002), OBS-03 (lista de espera informal), OBS-07 (privacidad del mensaje).

## EV-011 — Entrevistas con personal

Cinco entrevistas ([ENT-01 a ENT-05](entrevistas.md#personal)). Temas: carga laboral, límites de autoridad, demanda defensiva, quejas por cambios no comunicados.

## EV-012 — Entrevistas con pacientes

Seis entrevistas ([ENT-06 a ENT-11](entrevistas.md#pacientes)). Temas: barreras estructurales, temor a penalización, brecha digital, mediación de cuidadoras.

## EV-013 — Ausencia sin aviso y cupos perdidos

| Fase | Ausencia sin aviso | Cupos perdidos |
|---|---|---|
| Línea base (n = 400) | 22,0 % | 22,0 % |
| EXP-001 intervención (n = 500) | 16,4 % | 16,4 % |
| EXP-003 (n = 240) | **9,6 %** (23) | **17,5 %** (42 = 23 ausencias + 16 liberados no reasignados + 3 reasignados que no asistieron) |

- **Interpretación:** EXP-003 reduce fuertemente la incertidumbre (ausencias sin aviso) pero no los cupos perdidos respecto del SMS. **Transformación de información ≠ generación de valor**.

---

## Reproducir los cálculos

```python
import pandas as pd
df = pd.read_csv("04-evidencias/datos-simulados.csv")

# EV-002
e1 = df[df.fase == "EXP-001"]
print(e1.groupby("grupo").asistio.apply(lambda s: (s == "no").mean()))

# EV-004
print(df[df.contacto_exp002 == "respondio"].causa_ausencia.value_counts())

# EV-008
e3 = df[df.fase == "EXP-003"]
lib = e3[e3.respuesta_confirmacion == "libero"]
print(lib.cupo_reasignado.value_counts())
```
