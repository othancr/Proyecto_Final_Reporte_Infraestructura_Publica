# Hipótesis

> ⚠️ Proyecto ficticio con fines didácticos. Las evidencias citadas son **simuladas**.

Cada hipótesis es una afirmación verificable que conecta una acción o condición con un resultado observable. Las hipótesis **no se borran** cuando son contradichas: se cambia su estado y se documenta el aprendizaje (ver [AGENTS.md](../AGENTS.md), regla 11).

## Estados posibles

| Estado | Significado |
|---|---|
| Pendiente de evaluación | No se ha diseñado ni ejecutado un experimento |
| En experimentación | Hay un experimento en curso o evidencia parcial insuficiente para clasificarla |
| Parcialmente respaldada | La dirección del efecto se confirma, pero no alcanza el criterio de éxito o no aplica a toda la población |
| Respaldada provisionalmente | La evidencia cumple el criterio de éxito; se mantiene abierta a nueva evidencia |
| Contradicha | La evidencia contradice la afirmación según el criterio definido antes del experimento |
| No concluyente | La evidencia no permite afirmar ni descartar (muestra pequeña, intervalo amplio, diseño sin control) |

## Tablero de estado (semana 8)

| ID | Hipótesis (resumen) | Estado | Experimento | Evidencia | Decisiones |
|---|---|---|---|---|---|
| [H-01](#h-01) | Recordatorios SMS reducen la ausencia ≥ 30 % | Parcialmente respaldada | [EXP-001](../03-experimentos/EXP-001.md) | EV-002, EV-003 | DEC-002, DEC-004 |
| [H-02](#h-02) | El olvido es la causa de más del 50 % de las ausencias | Contradicha | [EXP-002](../03-experimentos/EXP-002.md) | EV-004 | DEC-005 |
| [H-03](#h-03) | Los recordatorios no reducen la ausencia en personas con barreras de transporte u horario | Respaldada provisionalmente | EXP-001, EXP-002 | EV-003, EV-004, EV-012 | DEC-006 |
| [H-04](#h-04) | Con confirmación anticipada se reasigna ≥ 50 % de los cupos liberados | No concluyente | [EXP-003](../03-experimentos/EXP-003.md) | EV-007, EV-008, EV-013 | DEC-006, DEC-009 |
| [H-05](#h-05) | La mayoría de las personas prefiere WhatsApp como canal | En experimentación | EXP-002 | EV-006 | — |
| [H-06](#h-06) | La reasignación reduce el tiempo de espera para obtener cita | Pendiente de evaluación | — (EXP-004 propuesto) | — | — |
| [H-07](#h-07) | El personal puede gestionar la reasignación con ≤ 3 h/semana adicionales por EBAIS | En experimentación | EXP-003 | EV-009 | DEC-009 |
| [H-08](#h-08) | La llamada telefónica aumenta la respuesta de personas de 65+ | Pendiente de evaluación | — (EXP-005 propuesto) | indicio en EV-006 | — |
| [H-09](#h-09) | No responder la confirmación predice mayor riesgo de ausencia | Pendiente de evaluación (patrón exploratorio) | — | patrón post hoc en EV-007 | — |

Resumen: 1 contradicha · 1 no concluyente · 1 parcialmente respaldada · 1 respaldada provisionalmente · 2 en experimentación · 3 pendientes. Seis hipótesis cuentan con evidencia directa ([IND-A1](../05-seguimiento/indicadores.md#ind-a1) = 6).

---

### H-01

**Enunciado:** Si se envían recordatorios por SMS 72 h y 24 h antes de la cita, la tasa de ausencia se reducirá al menos un **30 % en términos relativos** respecto de un grupo sin recordatorio.

- **Origen:** supuesto inicial del equipo (semana 1), sin evidencia previa ([DEC-001](../06-decisiones/registro-decisiones.md#dec-001)).
- **Criterio definido antes del experimento:** reducción relativa ≥ 30 % y p < 0,05.
- **Resultado:** reducción relativa de **25,5 %** (22,0 % → 16,4 %; p = 0,025) ([EV-002](../04-evidencias/resultados.md#ev-002--resultado-global-de-exp-001)).
- **Estado:** **Parcialmente respaldada.** Hay efecto estadísticamente significativo, pero no alcanza el umbral y es prácticamente nulo en personas con barreras ([EV-003](../04-evidencias/resultados.md#ev-003--análisis-por-subgrupos-de-barrera)).
- **Aprendizaje:** el recordatorio funciona como componente base, no como solución.

### H-02

**Enunciado:** El olvido es la causa principal de las ausencias: explica **más del 50 %** de los casos.

- **Criterio:** proporción de "olvido" como causa principal > 50 % entre personas ausentes contactadas.
- **Resultado:** **26,7 %** (32 de 120; IC 95 %: 19,6 %–35,2 %) ([EV-004](../04-evidencias/resultados.md#ev-004--causas-de-ausencia)).
- **Estado:** **Contradicha.** Incluso el límite superior del intervalo queda lejos del 50 %.
- **Advertencia metodológica:** solo respondió el 42,9 % de las personas ausentes; quienes no responden podrían olvidar con más frecuencia. Esto no basta para revertir la conclusión, pero se documenta como limitación.

### H-03

**Enunciado:** En las personas con barreras de transporte u horario laboral, los recordatorios no producen una reducción relevante de la ausencia.

- **Criterio:** reducción relativa < 10 % en el subgrupo con barreras, frente a ≥ 30 % en el subgrupo sin barreras.
- **Resultado:** con barreras 30,0 % → 28,7 % (reducción 4,4 %, p = 0,80); sin barreras 18,6 % → 11,1 % (reducción 40,0 %, p = 0,006) ([EV-003](../04-evidencias/resultados.md#ev-003--análisis-por-subgrupos-de-barrera)). Las entrevistas coinciden ([ENT-06](../04-evidencias/entrevistas.md#ent-06), [ENT-07](../04-evidencias/entrevistas.md#ent-07)).
- **Estado:** **Respaldada provisionalmente.** Formulada en la semana 4 a partir de [OBS-02](../04-evidencias/observaciones.md#obs-02--no-tienen-cómo-venir); el análisis por subgrupos estaba previsto en el protocolo de EXP-001.
- **Limitación:** el `perfil_barrera` proviene del registro administrativo, que puede estar incompleto.

### H-04

**Enunciado:** Si se solicita confirmación 72 h antes y se ofrece la opción de liberar el cupo sin penalización, se logrará reasignar **al menos el 50 %** de los cupos liberados.

- **Criterio:** proporción reasignada ≥ 50 % con límite inferior del IC 95 % ≥ 40 %.
- **Resultado:** 20 de 36 cupos liberados reasignados (**55,6 %**; IC 95 %: 39,6 %–70,5 %) ([EV-008](../04-evidencias/resultados.md#ev-008--reasignación-de-cupos)).
- **Estado:** **No concluyente.** El valor puntual supera el 50 %, pero el intervalo incluye valores inferiores al 40 %. Muestra pequeña y un solo EBAIS sin grupo de control concurrente.
- **Decisión derivada:** extender el experimento con control concurrente ([DEC-009](../06-decisiones/registro-decisiones.md#dec-009)).

### H-05

**Enunciado:** La mayoría (> 50 %) de las personas usuarias prefiere WhatsApp para comunicarse sobre sus citas.

- **Evidencia parcial:** 48,3 % declaró preferir WhatsApp (58 de 120) ([EV-006](../04-evidencias/resultados.md#ev-006--preferencias-de-canal)).
- **Estado:** **En experimentación.** Es una preferencia *declarada* por personas que sí contestaron el teléfono (sesgo). EXP-003 envió solicitudes por SMS y WhatsApp, pero **no registró por cuál canal llegó la respuesta** — vacío de datos documentado en [BL-014](../05-seguimiento/backlog.md#actividades).

### H-06

**Enunciado:** La reasignación dinámica reduce en al menos 20 % el tiempo promedio entre la solicitud y la obtención de una cita de medicina general.

- **Estado:** **Pendiente de evaluación.** No existe línea base de tiempo de espera. Requiere [EXP-004](../05-seguimiento/backlog.md#experimentos-pendientes).

### H-07

**Enunciado:** El personal de REDES puede gestionar confirmaciones y reasignaciones con **≤ 3 h/semana adicionales** por EBAIS.

- **Evidencia parcial:** 2,0 – 2,0 – 2,5 h/semana durante EXP-003 ([EV-009](../04-evidencias/resultados.md#ev-009--carga-administrativa)).
- **Estado:** **En experimentación.** Cumple el umbral con ~80 citas/semana, pero la tendencia es creciente y el EBAIS Norte es el de menor volumen. La funcionaria entrevistada advierte saturación ([ENT-01](../04-evidencias/entrevistas.md#ent-01)).

### H-08

**Enunciado:** Para personas de 65 años o más, una llamada telefónica (humana o automatizada) aumenta en al menos 20 puntos porcentuales la tasa de respuesta a la confirmación respecto del SMS.

- **Indicio:** 24 de 26 personas de 65+ que respondieron EXP-002 prefieren la llamada ([EV-006](../04-evidencias/resultados.md#ev-006--preferencias-de-canal)).
- **Estado:** **Pendiente de evaluación.** Requiere [EXP-005](../05-seguimiento/backlog.md#experimentos-pendientes).

### H-09

**Enunciado:** Las citas cuya solicitud de confirmación no recibe respuesta tienen al menos el triple de riesgo de ausencia que las citas confirmadas.

- **Patrón observado:** ausencia de 26,8 % en "sin respuesta" frente a 5,4 % en "confirmó" ([EV-007](../04-evidencias/resultados.md#ev-007--respuestas-a-la-confirmación-anticipada)).
- **Estado:** **Pendiente de evaluación (patrón exploratorio).** La hipótesis se formuló *después* de ver los datos de EXP-003; usar los mismos datos para "confirmarla" sería razonamiento circular. Requiere validación en EXP-004.
- **Uso potencial:** priorizar llamadas a citas sin respuesta 24 h antes.

## Relaciones

- Red completa hipótesis → experimentos → evidencias → decisiones: [evolucion-proyecto.md](../07-visualizaciones/evolucion-proyecto.md)
- Plantilla para nuevas hipótesis: [templates/hipotesis.md](../templates/hipotesis.md)
