# Sistema de indicadores

> ⚠️ Indicadores calculados sobre **datos simulados**. La serie semanal completa está en [metricas.csv](metricas.csv) y se visualiza en el [dashboard](../07-visualizaciones/dashboard.html).

El seguimiento evalúa cuatro dimensiones. La premisa es que **cumplir actividades no equivale a transformar**: un proyecto puede tener 100 % de ejecución y 0 % de aprendizaje.

```mermaid
flowchart LR
    E[Ejecución<br/>¿hicimos lo planeado?] --> A[Aprendizaje<br/>¿redujimos incertidumbre?]
    A --> T[Transformación<br/>¿cambió el sistema?]
    T --> V[Valor<br/>¿mejoró para las personas y la institución?]
    V -. retroalimenta .-> E
```

## Tablero (semana 8)

| ID | Dimensión | Indicador | Línea base | Meta | Actual (S8) | Tendencia | Lectura |
|---|---|---|---|---|---|---|---|
| IND-E1 | Ejecución | % de actividades planificadas completadas en la semana | — | ≥ 80 % | 70 % | ↓ | Alerta |
| IND-E2 | Ejecución | Experimentos iniciados (acumulado) | 0 | 4 a la S10 | 3 | → | En ruta, EXP-004 depende de DEC-009 |
| IND-A1 | Aprendizaje | Hipótesis con evidencia directa (acumulado) | 0 | 7 a la S12 | 6 de 9 | ↑ | Bien |
| IND-A2 | Aprendizaje | % de decisiones que citan evidencia que respalda la acción | — | ≥ 80 % | 70 % (7/10) | ↓ | Alerta |
| IND-A3 | Aprendizaje | Preguntas de investigación formuladas (acumulado) | 0 | — (descriptivo) | 15 | ↑ | 7 siguen abiertas |
| IND-T1 | Transformación | % de citas con respuesta a confirmación anticipada | 0 % | ≥ 70 % | 72,5 % (S8, solo EBAIS Norte) | → | Cumple en piloto |
| IND-T2 | Transformación | % de ausencias sin aviso | 22,0 % | ≤ 10 % | 11,3 % (S8); 9,6 % (S6–S8) | ↓ | Cerca de la meta |
| IND-T3 | Transformación | Actores involucrados en el rediseño (acumulado) | 0 | 11 de 13 | 9 | → | TI y empleadores ausentes |
| IND-V1 | Valor | % de cupos perdidos | 22,0 % | ≤ 15 % | 16,2 % (S8) | ↓ | Mejora lenta, no concluyente |
| IND-V2 | Valor | Cupos recuperados y atendidos (acumulado) | 0 | 30 a la S12 | 17 | ↑ | En ruta |
| IND-V3 | Valor (costo) | Horas adicionales de personal por semana | 0 | ≤ 3 h | 2,5 h | ↑ | Vigilar |

> Nota: [metricas.csv](metricas.csv) almacena valores con un decimal; 11,25 % aparece como 11,2.

## Fichas de indicadores

### IND-E1

- **Fórmula:** actividades completadas / actividades planificadas en la semana × 100.
- **Fuente:** historial semanal en [estado-proyecto.md](estado-proyecto.md#historial-de-ejecución).
- **Interpretación:** una caída puede indicar sobrecarga **o** replanificación por aprendizaje. En S6–S8 la caída se debe a actividades que se volvieron irrelevantes tras el pivote (no se cancelaron formalmente). *Problema abierto:* ¿debería medirse el % de actividades relevantes?

### IND-E2

- **Fórmula:** número de experimentos con al menos un registro de datos.
- **Fuente:** [03-experimentos/README.md](../03-experimentos/README.md).

### IND-A1

- **Fórmula:** hipótesis con al menos una evidencia directa (estado distinto de "Pendiente de evaluación").
- **Fuente:** [hipotesis.md](../01-intencion/hipotesis.md). H-09 no se cuenta: su patrón es post hoc.

### IND-A2

- **Fórmula:** decisiones que citan una evidencia (EV-) que respalda la acción tomada / total de decisiones × 100.
- **Fuente:** [registro-decisiones.md](../06-decisiones/registro-decisiones.md). Sin evidencia: DEC-001, DEC-007, DEC-010.
- **Interpretación:** no toda decisión puede tener evidencia (la primera nunca la tiene), pero la caída a 70 % refleja que las decisiones de la fase de pivote fueron más rápidas que la evidencia.

### IND-A3

- **Fórmula:** preguntas registradas en el [backlog](backlog.md#preguntas).
- **Interpretación:** un proyecto que aprende genera preguntas nuevas; un número estancado puede indicar complacencia.

### IND-T1

- **Fórmula:** citas con `respuesta_confirmacion` ∈ {confirmo, libero} / citas de la semana.
- **Fuente:** [datos-simulados.csv](../04-evidencias/datos-simulados.csv). Es 0 en S1–S5 porque el mecanismo no existía.

### IND-T2

- **Fórmula:** citas con `asistio = no` / citas de la semana.
- **Advertencia:** en S3–S5 la serie mezcla los brazos control e intervención de EXP-001; en S6–S8 incluye solo el EBAIS Norte. **No es una serie homogénea**: no debe leerse como tendencia causal.

### IND-T3

- **Fórmula:** actores de [actores.md](../02-sistema/actores.md) con participación activa.

### IND-V1

- **Fórmula:** (ausencias sin aviso + liberados no reasignados + reasignados que no asistieron) / citas de la semana.
- **Serie:** 22,0 · 22,0 · 18,3 · 18,9 · 20,5 · 18,8 · 17,5 · 16,2.
- **Advertencia:** misma heterogeneidad que IND-T2.

### IND-V2

- **Fórmula:** suma acumulada de `asistio_reasignado = si`. Serie S6–S8: 3 · 11 · 17.

### IND-V3

- **Fórmula:** horas adicionales autorregistradas ([OBS-05](../04-evidencias/observaciones.md#obs-05--registro-de-tiempo-de-reasignación)).
- **Limitación:** autorregistro; no hay validación independiente.

## Criterios generales de interpretación

1. **Ningún indicador se interpreta aislado.** IND-T2 mejora mucho y IND-V1 poco: la información mejora más rápido que el valor.
2. **Las series no homogéneas no prueban causalidad.** Para atribuir efectos se usan los experimentos, no las tendencias semanales.
3. **Un indicador de costo (IND-V3) siempre acompaña a uno de valor (IND-V2).**
4. **Las metas son hipótesis** y pueden revisarse con justificación registrada en [registro-decisiones.md](../06-decisiones/registro-decisiones.md).
