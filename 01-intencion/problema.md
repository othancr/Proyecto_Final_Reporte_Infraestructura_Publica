# Problema

> ⚠️ **Proyecto ficticio con fines didácticos.** CitaÁgil no es una iniciativa oficial de la Caja Costarricense de Seguro Social (CCSS). El "Área de Salud Los Robles" y sus EBAIS Norte, Centro y Sur son inventados. Todas las cifras provienen de [datos simulados](../04-evidencias/datos-simulados.csv).

**Tipo de contenido:** hechos simulados (marcados con `EV-`), interpretaciones del equipo y supuestos (marcados como tales).
**Última revisión:** semana 8 del proyecto simulado.

## 1. Situación problemática

En el Área de Salud Los Robles (ficticia), aproximadamente **una de cada cinco citas programadas no se utiliza**. Durante la línea base (semanas 1–2) se registraron **88 ausencias en 400 citas (22,0 %)** ([EV-001](../04-evidencias/resultados.md#ev-001--línea-base-de-ausentismo)).

Cada cupo no utilizado tiene un doble costo:

1. **Para la institución:** tiempo profesional ocioso que no se puede recuperar porque la ausencia se conoce cuando ya es demasiado tarde para reasignar el cupo.
2. **Para otras personas usuarias:** quienes esperan una cita no pueden aprovechar ese espacio, aunque exista demanda insatisfecha ([OBS-04](../04-evidencias/observaciones.md#obs-04--cupos-vacíos-visibles-al-mediodía)).

Para la persona paciente, el problema se vive como **incertidumbre**: no sabe con certeza si su cita sigue vigente, no tiene un canal sencillo para avisar que no podrá asistir y teme perder su lugar si lo hace ([ENT-07](../04-evidencias/entrevistas.md#ent-07), [ENT-08](../04-evidencias/entrevistas.md#ent-08)).

## 2. Cómo se formuló el problema al inicio (semana 1)

El planteamiento inicial del equipo fue:

> *"Los pacientes olvidan sus citas. Si les recordamos, asistirán."*

Ese planteamiento llevó a la hipótesis [H-01](hipotesis.md#h-01) (recordatorios) y al supuesto [H-02](hipotesis.md#h-02) (el olvido es la causa principal). Se conserva aquí porque forma parte del historial de aprendizaje del proyecto.

## 3. Cómo entendemos el problema ahora (semana 8)

La evidencia simulada acumulada cambió la formulación:

| Aspecto | Formulación inicial | Formulación actual | Evidencia |
|---|---|---|---|
| Causa | Olvido | Múltiples causas: olvido (26,7 %), transporte (21,7 %), horario laboral (20,0 %), comunicación (14,2 %), otras | [EV-004](../04-evidencias/resultados.md#ev-004--causas-de-ausencia) |
| Naturaleza | Comportamiento individual | Resultado de un **sistema**: reglas de agenda, canales, transporte, empleo y calidad de datos | [mapa del sistema](../07-visualizaciones/mapa-sistema.md) |
| Momento crítico | El día de la cita | Los días previos: cuando todavía se puede liberar y reasignar el cupo | [EV-007](../04-evidencias/resultados.md#ev-007--respuestas-a-la-confirmación-anticipada) |
| Indicador relevante | Tasa de asistencia | Cupos perdidos y ausencias **sin aviso** | [indicadores](../05-seguimiento/indicadores.md) |

**Formulación vigente del problema:**

> *El sistema de citas del Área de Salud trata la cita como un evento aislado que se asigna y se olvida. No dispone de mecanismos para conocer con anticipación si la persona podrá asistir, ni para reaprovechar el cupo cuando no puede. Las barreras de transporte, horario laboral y comunicación hacen que algunas personas no puedan asistir aunque recuerden su cita.*

## 4. Patrones que se desean modificar

| ID | Patrón actual | Por qué importa |
|---|---|---|
| PAT-01 | La ausencia se descubre cuando el cupo ya está perdido | Impide cualquier reasignación |
| PAT-02 | La comunicación es unidireccional (la institución informa; la persona no puede responder) | La persona no tiene cómo avisar ([ENT-07](../04-evidencias/entrevistas.md#ent-07)) |
| PAT-03 | Liberar una cita se percibe como "perder el lugar" | Desincentiva avisar ([ENT-09](../04-evidencias/entrevistas.md#ent-09)) |
| PAT-04 | Los datos de contacto no se verifican | 13,6 % de números inválidos ([EV-005](../04-evidencias/resultados.md#ev-005--contactabilidad)) |
| PAT-05 | La oferta horaria asume disponibilidad diurna | Afecta a población trabajadora ([EV-004](../04-evidencias/resultados.md#ev-004--causas-de-ausencia)) |
| PAT-06 | El seguimiento se mide en citas asignadas, no en atención efectiva | Oculta la pérdida de capacidad |

## 5. Lo que *no* sabemos todavía

- El costo real de un cupo perdido ([P-04](../05-seguimiento/backlog.md#preguntas)).
- Por qué casi una cuarta parte de las personas no responde la solicitud de confirmación ([INC-04](../06-decisiones/incertidumbres.md#inc-04)).
- Si el mecanismo de reasignación escala más allá de un EBAIS ([INC-01](../06-decisiones/incertidumbres.md#inc-01)).

Ver [incertidumbres](../06-decisiones/incertidumbres.md) para la lista completa.

## Relaciones

- Transformación buscada: [transformacion.md](transformacion.md)
- Hipótesis derivadas: [hipotesis.md](hipotesis.md)
- Sistema: [02-sistema/actores.md](../02-sistema/actores.md), [02-sistema/procesos.md](../02-sistema/procesos.md)
