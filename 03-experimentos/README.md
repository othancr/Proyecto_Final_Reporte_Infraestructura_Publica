# Experimentos

> ⚠️ Experimentos **ficticios** con datos **simulados**. No se realizaron con personas reales.

Un experimento en CitaÁgil es una acción diseñada para **reducir incertidumbre** sobre una hipótesis. Su valor está en lo que enseña, no en si "sale bien".

## Reglas del equipo

1. Los criterios de éxito se definen **antes** de ejecutar el experimento y no se modifican después.
2. Todo experimento declara su hipótesis, sus indicadores y sus limitaciones.
3. Un resultado negativo o no concluyente es un resultado válido y se documenta con el mismo detalle.
4. Los datos brutos se conservan en [04-evidencias/datos-simulados.csv](../04-evidencias/datos-simulados.csv); los resultados se resumen en [resultados.md](../04-evidencias/resultados.md).
5. Toda decisión derivada se registra en [registro-decisiones.md](../06-decisiones/registro-decisiones.md).

## Portafolio

| ID | Título | Semanas | Hipótesis | Diseño | n | Resultado | Estado |
|---|---|---|---|---|---|---|---|
| [EXP-001](EXP-001.md) | Recordatorios automáticos por SMS | 3–5 | H-01, H-03 | Controlado, asignación por paridad del registro | 1 000 citas | Efecto menor al esperado; nulo con barreras | Cerrado |
| [EXP-002](EXP-002.md) | Causas de ausencia distintas al olvido | 3–6 | H-02, H-03, H-05 | Encuesta telefónica a personas ausentes | 280 ausencias, 120 respuestas | **Contradice H-02** | Cerrado |
| [EXP-003](EXP-003.md) | Confirmación anticipada y reasignación | 6–8 | H-04, H-07 | Piloto en un EBAIS, sin control concurrente | 240 citas | **No concluyente** | Cerrado; extensión propuesta |
| EXP-004 | Confirmación + reasignación con control concurrente | 9–12 (propuesto) | H-04, H-06, H-09 | Controlado, dos EBAIS | — | — | Propuesto ([backlog](../05-seguimiento/backlog.md#experimentos-pendientes)) |
| EXP-005 | Llamada para personas de 65+ | propuesto | H-08 | Controlado | — | — | Propuesto |
| EXP-006 | Franja vespertina piloto | propuesto | sin hipótesis formal | Por definir | — | — | Idea ([DEC-010](../06-decisiones/registro-decisiones.md#dec-010)) |

## Cronología

```mermaid
gantt
    title Experimentos de CitaÁgil (semanas simuladas)
    dateFormat  X
    axisFormat  S%s
    section Línea base
    Línea base (400 citas)          :done, lb, 1, 3
    section Experimentos
    EXP-001 Recordatorios SMS       :done, e1, 3, 6
    EXP-002 Causas de ausencia      :done, e2, 3, 7
    EXP-003 Confirmación y reasignación :done, e3, 6, 9
    section Propuestos
    EXP-004 Control concurrente     :e4, 9, 13
```

> Nota: el eje usa números de semana del proyecto simulado (S1–S12), no fechas reales.

## Cómo proponer un experimento nuevo

Usa la plantilla [templates/experimento.md](../templates/experimento.md) o abre un Issue con la plantilla "Experimento". Antes de proponer, revisa las [incertidumbres](../06-decisiones/incertidumbres.md): un buen experimento reduce una incertidumbre de nivel alto.
