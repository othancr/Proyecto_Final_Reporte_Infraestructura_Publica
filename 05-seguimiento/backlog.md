# Backlog evolutivo

> ⚠️ Proyecto ficticio con fines didácticos.

El backlog no es solo una lista de tareas: contiene **actividades, preguntas, incertidumbres y experimentos**. Se prioriza por *reducción de incertidumbre* y *valor esperado*, no solo por urgencia. Los elementos cerrados no se borran: se marcan y conservan como historial.

**Prioridad:** 🔴 alta · 🟠 media · ⚪ baja. **Estados:** pendiente · en curso · hecho · descartado · bloqueado.

## Actividades

| ID | Actividad | Tipo | Vinculado a | Prioridad | Estado |
|---|---|---|---|---|---|
| BL-001 | Medir línea base de ausentismo en tres EBAIS | Medición | EV-001 | — | hecho (S2) |
| BL-002 | Diseñar protocolo de EXP-001 | Diseño | DEC-002 | — | hecho (S2) |
| BL-003 | Contratar prueba gratuita de mensajería | Operativa | DEP-03 | — | hecho (S2) |
| BL-004 | Ejecutar EXP-001 | Experimento | EXP-001 | — | hecho (S5) |
| BL-005 | Llamadas de EXP-002 | Experimento | EXP-002 | — | hecho (S6) |
| BL-006 | Desarrollar prototipo de app móvil de citas | Desarrollo | — | — | **descartado** (S6, [DEC-007](../06-decisiones/registro-decisiones.md#dec-007)) |
| BL-007 | Digitalizar lista de espera en hoja de cálculo | Operativa | DEP-04 | — | hecho (S6) |
| BL-008 | Ejecutar EXP-003 | Experimento | EXP-003 | — | hecho (S8) |
| BL-009 | Verificar teléfono en ventanilla en cada visita | Operativa | [DEC-008](../06-decisiones/registro-decisiones.md#dec-008) | 🟠 | en curso (solo EBAIS Norte) |
| BL-010 | Presentar resultados a la Dirección y solicitar aprobación de EXP-004 | Comunicación | DEC-009 | 🔴 | pendiente (S9) |
| BL-011 | Solicitar revisión de privacidad y seguridad a TI | Riesgo | [R-03](../06-decisiones/riesgos.md#r-03), [R-10](../06-decisiones/riesgos.md#r-10), DEP-05 | 🔴 | **pendiente desde S6** |
| BL-012 | Obtener reporte de entrega de SMS de EXP-001 | Datos | Limitación 2 de EXP-001 | 🟠 | pendiente |
| BL-013 | Estimar costo de un cupo perdido | Análisis | [P-04](#preguntas) | 🟠 | pendiente |
| BL-014 | Registrar canal de respuesta en EXP-004 | Datos | [H-05](../01-intencion/hipotesis.md#h-05) | 🔴 | pendiente |
| BL-015 | Definir criterios de prioridad clínica para la lista de espera | Diseño | DEP-07, [R-08](../06-decisiones/riesgos.md#r-08) | 🔴 | en curso |
| BL-016 | Registrar formalmente la decisión de retirar la especialidad del mensaje (OBS-07) | Documentación | [OBS-07](../04-evidencias/observaciones.md#obs-07--especialidad-visible-en-la-pantalla-de-bloqueo) | ⚪ | pendiente |
| BL-017 | Entrevistar a personas que liberaron su cupo | Investigación | P-11, INC-05 | 🟠 | pendiente |
| BL-018 | Involucrar a personas cuidadoras (ACT-03) | Investigación | [ACT-03](../02-sistema/actores.md#act-03) | 🟠 | pendiente |
| BL-019 | Explorar con ATAP confirmación en visitas domiciliarias | Exploración | [ENT-03](../04-evidencias/entrevistas.md#ent-03) | ⚪ | pendiente |
| BL-020 | Renovar o reemplazar el proveedor de mensajería antes de la S12 | Operativa | DEP-03 | 🔴 | pendiente |

## Preguntas

| ID | Pregunta | Semana | Estado | Respuesta / evidencia |
|---|---|---|---|---|
| P-01 | ¿Cuál es la tasa real de ausencia? | S1 | respondida | 22,0 % ([EV-001](../04-evidencias/resultados.md#ev-001--línea-base-de-ausentismo)) |
| P-02 | ¿Reducen los recordatorios la ausencia? ¿Se mantiene el efecto en el tiempo? | S1 | parcialmente | Sí, 25,5 %; efecto a largo plazo desconocido |
| P-03 | ¿Qué canales usan las personas usuarias? | S1 | parcialmente | Preferencia declarada ([EV-006](../04-evidencias/resultados.md#ev-006--preferencias-de-canal)) |
| P-04 | ¿Cuánto cuesta un cupo perdido? | S1 | **abierta** | — |
| P-05 | ¿Por qué faltan las personas, además del olvido? | S2 | respondida | [EV-004](../04-evidencias/resultados.md#ev-004--causas-de-ausencia) |
| P-06 | ¿Están actualizados los teléfonos? | S2 | respondida | 13,6 % inválidos ([EV-005](../04-evidencias/resultados.md#ev-005--contactabilidad)) |
| P-07 | ¿Hay personas dispuestas a tomar cupos con poco aviso? | S3 | parcialmente | Sí, pero la lista se agota ([EV-008](../04-evidencias/resultados.md#ev-008--reasignación-de-cupos)) |
| P-08 | ¿Qué necesitaría una persona con barrera de transporte para asistir? | S4 | **abierta** | Indicios en ENT-07 |
| P-09 | ¿Cómo prefieren comunicarse las personas de 65+? | S4 | parcialmente | Llamada (EV-006) |
| P-10 | ¿Puede el personal gestionar reasignaciones sin sobrecarga? | S5 | parcialmente | A bajo volumen sí ([EV-009](../04-evidencias/resultados.md#ev-009--carga-administrativa)) |
| P-11 | ¿Genera desconfianza liberar una cita? | S5 | **abierta** | — |
| P-12 | ¿Es 72 h la anticipación adecuada para confirmar? | S6 | **abierta** | — |
| P-13 | ¿Por qué el 23,3 % no responde la confirmación? | S6 | **abierta** | — |
| P-14 | ¿Quiénes obtienen los cupos reasignados? ¿Es equitativo? | S7 | **abierta** | — |
| P-15 | ¿Qué efecto tendría una franja vespertina? | S8 | **abierta** | — |

Abiertas: 7 · parcialmente respondidas: 5 · respondidas: 3. Total formuladas: 15 ([IND-A3](indicadores.md#ind-a3)).

## Incertidumbres

Las incertidumbres se gestionan en [06-decisiones/incertidumbres.md](../06-decisiones/incertidumbres.md). Las de nivel alto que el backlog debe atender primero: [INC-01](../06-decisiones/incertidumbres.md#inc-01) (escalabilidad), [INC-02](../06-decisiones/incertidumbres.md#inc-02) (personas mayores), [INC-04](../06-decisiones/incertidumbres.md#inc-04) (no respuesta), [INC-06](../06-decisiones/incertidumbres.md#inc-06) (oferta horaria).

## Experimentos pendientes

| ID | Propuesta | Hipótesis | Reduce | Prioridad | Estado |
|---|---|---|---|---|---|
| EXP-004 | Confirmación + reasignación en EBAIS Norte vs. solo SMS en EBAIS Centro, 4 semanas; registrar canal de respuesta y tiempo de espera | H-04, H-06, H-09, H-05 | INC-01, INC-03 | 🔴 | Propuesto; **requiere aprobación de la Dirección** ([DEC-009](../06-decisiones/registro-decisiones.md#dec-009)) |
| EXP-005 | Llamada (humana o automatizada) vs. SMS para personas de 65+ | H-08 | INC-02 | 🔴 | Idea; falta diseño |
| EXP-006 | Franja vespertina piloto (16:00–19:00) una vez por semana | por formular | INC-06 | 🟠 | Idea ([DEC-010](../06-decisiones/registro-decisiones.md#dec-010)); sin hipótesis formal |
| EXP-007 | Llamada 24 h antes a citas sin respuesta | H-09 | INC-04 | 🟠 | Idea |

## Reglas de priorización

1. Primero lo que reduce una incertidumbre **alta** que bloquea una decisión estratégica.
2. Luego lo que reduce riesgos de privacidad o equidad (no negociables).
3. Después lo que aumenta valor con evidencia existente.
4. Las ideas sin hipótesis formal no se ejecutan hasta tener una.
