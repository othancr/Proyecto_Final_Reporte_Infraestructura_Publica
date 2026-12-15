# Propuesta de valor

> ⚠️ Proyecto ficticio con fines didácticos. Propuesta **vigente en la semana 8**; versiones anteriores se describen al final.

## Propuesta de valor vigente (v2)

> **Para** las personas usuarias de los EBAIS y el personal que administra las agendas,
> **que** enfrentan incertidumbre sobre las citas y pierden cupos que otras personas necesitan,
> **CitaÁgil** es un mecanismo de **confirmación anticipada y reasignación dinámica de citas**
> **que** permite saber con días de anticipación quién asistirá, liberar cupos sin penalización y ofrecerlos a personas en espera,
> **a diferencia de** los recordatorios unidireccionales,
> **nuestra propuesta** convierte la cita en una conversación y la ausencia en una oportunidad de reasignación.

## Valor por actor

| Actor | Dolor principal | Ganancia esperada | Evidencia actual | Estado |
|---|---|---|---|---|
| Paciente ([ACT-01](../02-sistema/actores.md#act-01)) | No sabe a quién avisar; teme perder su lugar | Puede liberar o confirmar con un mensaje | 15,0 % liberó su cupo cuando se le ofreció la opción ([EV-007](../04-evidencias/resultados.md#ev-007--respuestas-a-la-confirmación-anticipada)) | Respaldo inicial |
| Paciente en lista de espera ([ACT-10](../02-sistema/actores.md#act-10)) | Espera semanas por una cita | Recibe un cupo anticipado | 17 cupos reasignados fueron atendidos ([EV-008](../04-evidencias/resultados.md#ev-008--reasignación-de-cupos)) | Respaldo inicial, muestra pequeña |
| Personal de REDES ([ACT-04](../02-sistema/actores.md#act-04)) | Agenda con huecos imprevistos | Agenda previsible | 2,0–2,5 h/semana adicionales ([EV-009](../04-evidencias/resultados.md#ev-009--carga-administrativa)) | **Costo** no resuelto |
| Profesionales de salud ([ACT-05](../02-sistema/actores.md#act-05)) | Tiempo ocioso | Agenda completa | Cupos perdidos 17,5 % vs 22,0 % de línea base ([EV-013](../04-evidencias/resultados.md#ev-013--ausencia-sin-aviso-y-cupos-perdidos)) | No concluyente |
| Dirección del Área ([ACT-07](../02-sistema/actores.md#act-07)) | Indicadores de productividad bajos | Mejor uso de capacidad instalada | Sin análisis de costo ([P-04](../05-seguimiento/backlog.md#preguntas)) | Pendiente |

## Supuestos críticos de la propuesta

Cada supuesto está vinculado con una hipótesis verificable:

1. Las personas responderán a una solicitud de confirmación → 76,7 % respondió en EXP-003 ([H-04](hipotesis.md#h-04)).
2. Existe demanda dispuesta a tomar cupos con poco aviso → 55,6 % de los cupos liberados se reasignó ([H-04](hipotesis.md#h-04), no concluyente).
3. El personal puede absorber la gestión sin sobrecarga → [H-07](hipotesis.md#h-07), en experimentación.
4. Los canales digitales llegan a toda la población → **dudoso** para personas adultas mayores ([H-08](hipotesis.md#h-08)).

## Evolución de la propuesta

| Versión | Semanas | Propuesta | Por qué cambió |
|---|---|---|---|
| v0 | 1–4 | "Recordatorios automáticos por SMS para que las personas no olviden su cita" | — |
| v1 | 5 | "Recordatorios como base + comprensión de barreras" | EXP-001 mostró efecto menor al esperado y nulo en personas con barreras ([DEC-004](../06-decisiones/registro-decisiones.md#dec-004)) |
| v2 | 6–8 | Confirmación anticipada + reasignación dinámica | EXP-002 contradijo que el olvido fuera la causa principal ([DEC-005](../06-decisiones/registro-decisiones.md#dec-005), [DEC-006](../06-decisiones/registro-decisiones.md#dec-006)) |

**Pregunta abierta para estudiantes:** ¿la v2 resuelve las barreras de transporte y horario o solo las hace visibles? Ver [escenario C](../06-decisiones/escenarios.md#esc-c).
