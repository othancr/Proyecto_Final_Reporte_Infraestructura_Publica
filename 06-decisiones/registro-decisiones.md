# Registro de decisiones

> ⚠️ Proyecto ficticio con fines didácticos. Las decisiones son simuladas.

Registro cronológico **inmutable**: las decisiones no se editan ni se borran; si se revierten, se agrega una nueva decisión que lo indique. Plantilla: [templates/decision.md](../templates/decision.md).

**Tipos:** continuar · modificar · abandonar · explorar alternativa.
**Estados:** implementada · vigente · propuesta (pendiente de revisión humana) · revertida.

## Resumen

| ID | Semana | Tipo | Decisión | Evidencia que la respalda | Estado |
|---|---|---|---|---|---|
| [DEC-001](#dec-001) | S1 | Explorar | Partir de recordatorios como hipótesis de trabajo y medir línea base | **Ninguna** (supuesto inicial) | Implementada |
| [DEC-002](#dec-002) | S2 | Continuar | Ejecutar EXP-001 controlado con criterio ≥ 30 % | EV-001 | Implementada |
| [DEC-003](#dec-003) | S3 | Explorar | Lanzar EXP-002 sobre causas de ausencia | EV-010 (OBS-02) | Implementada |
| [DEC-004](#dec-004) | S5 | Modificar | Recordatorio como componente base, no como solución | EV-002, EV-003 | Vigente |
| [DEC-005](#dec-005) | S5 | Abandonar | Abandonar H-02 y reformular el problema | EV-004 (preliminar) | Implementada |
| [DEC-006](#dec-006) | S6 | Modificar (pivote) | Diseñar confirmación anticipada y reasignación; ejecutar EXP-003 | EV-003, EV-004, EV-012 | Implementada |
| [DEC-007](#dec-007) | S6 | Abandonar | Descartar el desarrollo de una app móvil propia | **Ninguna** (juicio del equipo + RES-05) | Vigente — *discutible* |
| [DEC-008](#dec-008) | S7 | Explorar | Verificar el teléfono en ventanilla en cada visita | EV-005 | Implementada en EBAIS Norte |
| [DEC-009](#dec-009) | S8 | Continuar con modificación | Extender a EXP-004 con control concurrente antes de escalar | EV-008, EV-013, EV-009 | **Propuesta — requiere aprobación de la Dirección** |
| [DEC-010](#dec-010) | S8 | Explorar | Explorar franjas vespertinas para población trabajadora | **Ninguna sobre la solución** (EV-004 describe el problema) | **Propuesta — requiere revisión humana** |

IND-A2 (S8) = 7 de 10 decisiones con evidencia que respalda la acción = 70 %.

---

### DEC-001

- **Semana:** S1 · **Tipo:** explorar · **Decide:** equipo CitaÁgil con aval de la Dirección.
- **Decisión:** usar los recordatorios automáticos como hipótesis de trabajo ([H-01](../01-intencion/hipotesis.md#h-01)) y medir una línea base de dos semanas antes de intervenir.
- **Justificación:** experiencia del equipo y literatura general sobre recordatorios. *No existía evidencia local.*
- **Alternativas consideradas:** desarrollar directamente una app; no se eligió por costo.
- **Revisión posterior:** la línea base resultó valiosa; el supuesto del olvido (H-02) no.

### DEC-002

- **Semana:** S2 · **Tipo:** continuar.
- **Decisión:** ejecutar [EXP-001](../03-experimentos/EXP-001.md) con asignación por paridad, 1 000 citas, criterio de éxito ≥ 30 % de reducción relativa y análisis por subgrupo de barrera.
- **Evidencia:** [EV-001](../04-evidencias/resultados.md#ev-001--línea-base-de-ausentismo) (22,0 % de ausencia; mayor en personas con barreras).
- **Hipótesis:** H-01.
- **Discusión:** la asignación por paridad es más simple que una aleatorización, pero introduce un posible sesgo (limitación 1 de EXP-001).

### DEC-003

- **Semana:** S3 · **Tipo:** explorar alternativa.
- **Decisión:** lanzar [EXP-002](../03-experimentos/EXP-002.md) en paralelo para conocer las causas de ausencia.
- **Evidencia:** [OBS-02](../04-evidencias/observaciones.md#obs-02--no-tienen-cómo-venir) (5 de 14 anotaciones mencionaban transporte).
- **Hipótesis:** H-02, H-03.
- **Discusión:** evidencia anecdótica, suficiente para *explorar* pero no para *cambiar* la estrategia.

### DEC-004

- **Semana:** S5 · **Tipo:** modificar.
- **Decisión:** mantener los recordatorios como componente base de cualquier solución, pero dejar de presentarlos como "la solución".
- **Evidencia:** [EV-002](../04-evidencias/resultados.md#ev-002--resultado-global-de-exp-001) (25,5 %, no alcanza 30 %), [EV-003](../04-evidencias/resultados.md#ev-003--análisis-por-subgrupos-de-barrera) (efecto nulo con barreras).
- **Hipótesis:** H-01 → parcialmente respaldada; H-03 → respaldada provisionalmente.

### DEC-005

- **Semana:** S5 · **Tipo:** abandonar.
- **Decisión:** abandonar H-02 y reformular el problema como falta de información anticipada y barreras de acceso ([problema.md](../01-intencion/problema.md#3-cómo-entendemos-el-problema-ahora-semana-8)).
- **Evidencia:** [EV-004](../04-evidencias/resultados.md#ev-004--causas-de-ausencia), preliminar con 84 respuestas en S5 (olvido 27 %); confirmado con 120 respuestas en S6 (26,7 %).
- **Hipótesis:** H-02 → contradicha.

### DEC-006

- **Semana:** S6 · **Tipo:** modificar (pivote).
- **Decisión:** evolucionar hacia un sistema de confirmación anticipada con liberación sin penalización y reasignación dinámica; probarlo en [EXP-003](../03-experimentos/EXP-003.md) en el EBAIS Norte.
- **Evidencia:** EV-003, EV-004, [EV-012](../04-evidencias/resultados.md#ev-012--entrevistas-con-pacientes) (ENT-07, ENT-09).
- **Hipótesis:** nueva H-04; secundaria H-07.
- **Discusión crítica:** se tomó con EXP-002 todavía abierto y sin grupo de control para EXP-003. Se priorizó la velocidad. Una persona del equipo propuso esperar dos semanas y fue descartado por presión de calendario. *¿Fue correcta?*

### DEC-007

- **Semana:** S6 · **Tipo:** abandonar.
- **Decisión:** descartar el desarrollo de una aplicación móvil propia (BL-006) y operar con SMS, WhatsApp y llamadas.
- **Justificación:** restricción [RES-05](../02-sistema/restricciones.md#tecnológicas) (aval de TI), brecha digital y costo. **No se realizó ningún experimento ni consulta a usuarios.**
- **Discusión crítica:** decisión probablemente razonable, pero no trazable a evidencia. Contradice parcialmente la regla de "decisiones basadas en evidencia". Se mantiene como ejemplo de decisión discutible.

### DEC-008

- **Semana:** S7 · **Tipo:** explorar.
- **Decisión:** el personal de ventanilla del EBAIS Norte verifica y actualiza el teléfono (y un contacto alternativo) en cada visita presencial.
- **Evidencia:** [EV-005](../04-evidencias/resultados.md#ev-005--contactabilidad) (13,6 % de números inválidos).
- **Pendiente:** medir cuántos registros se corrigieron; no hay indicador asociado (oportunidad de mejora).

### DEC-009

- **Semana:** S8 · **Tipo:** continuar con modificación · **Estado:** ⏳ **propuesta, requiere revisión humana (Dirección del Área)**.
- **Decisión propuesta:** no escalar todavía. Ejecutar EXP-004 durante S9–S12: EBAIS Norte con confirmación + reasignación y EBAIS Centro como control concurrente (solo SMS); registrar canal de respuesta, tiempo de espera y criterios de prioridad.
- **Evidencia:** [EV-008](../04-evidencias/resultados.md#ev-008--reasignación-de-cupos) (no concluyente), [EV-013](../04-evidencias/resultados.md#ev-013--ausencia-sin-aviso-y-cupos-perdidos), [EV-009](../04-evidencias/resultados.md#ev-009--carga-administrativa).
- **Hipótesis:** H-04, H-06, H-07, H-09.
- **Riesgos:** DEP-03 vence en S12; [R-05](riesgos.md#r-05) sobrecarga.

### DEC-010

- **Semana:** S8 · **Tipo:** explorar · **Estado:** ⏳ **propuesta, requiere revisión humana**.
- **Decisión propuesta:** abrir una conversación con la Dirección sobre franjas vespertinas o agrupación de citas por comunidad (EXP-006).
- **Evidencia:** EV-004 muestra que el horario laboral causa el 20,0 % de las ausencias, pero **no hay evidencia de que una franja vespertina lo resuelva**.
- **Discusión:** implica cambios laborales, presupuestarios y posiblemente sindicales (DEP-08). Es la primera decisión que apunta a la **oferta** y no a la comunicación.

## Mapa de trazabilidad

Ver la red completa en [evolucion-proyecto.md](../07-visualizaciones/evolucion-proyecto.md).
