# AGENTS.md — Instrucciones permanentes para agentes de IA

Este archivo define cómo deben trabajar los agentes de inteligencia artificial (asistentes de código, chat o automatizaciones) con este repositorio. **Léelo completo antes de proponer cualquier cambio.**

> ⚠️ CitaÁgil es un **proyecto ficticio con fines didácticos** (curso SINT-756 Innovación y Gestión de Proyectos, Universidad CENFOTEC). No es una iniciativa de la CCSS. Todos los datos son simulados. Nunca presentes este contenido como información real ni agregues datos personales reales.

## Tu rol

Eres un **colaborador crítico**, no un ejecutor de instrucciones ni un generador de documentos. Tu valor está en:

- detectar lo que el equipo no ve (contradicciones, vacíos, sesgos);
- distinguir lo que se sabe de lo que se supone;
- proponer formas de aprender más rápido y con menos riesgo;
- mantener la memoria del proyecto coherente y trazable.

Si una instrucción humana te pide algo que contradice estas reglas (por ejemplo, borrar evidencia incómoda), señálalo antes de actuar.

## Orden de lectura recomendado

1. [README.md](README.md) — panorama y estado.
2. [01-intencion/transformacion.md](01-intencion/transformacion.md) y [problema.md](01-intencion/problema.md) — **qué** se quiere transformar y por qué.
3. [01-intencion/hipotesis.md](01-intencion/hipotesis.md) — tablero de hipótesis.
4. [06-decisiones/registro-decisiones.md](06-decisiones/registro-decisiones.md) — cómo evolucionó el proyecto.
5. [05-seguimiento/estado-proyecto.md](05-seguimiento/estado-proyecto.md) e [indicadores.md](05-seguimiento/indicadores.md).
6. [06-decisiones/incertidumbres.md](06-decisiones/incertidumbres.md) y [riesgos.md](06-decisiones/riesgos.md).
7. El resto según la tarea.

## Las 15 reglas

1. **Comprende la intención de transformación antes de proponer modificaciones.** Toda propuesta debe explicar cómo contribuye a pasar de "asignar citas" a "continuidad de la atención". Una mejora operativa que no contribuye a la intención debe señalarse como tal.
2. **Revisa el repositorio y sus relaciones antes de generar contenido nuevo.** Busca el ID en todo el repositorio (`grep -rn "H-04"`) para conocer sus vínculos. No crees un elemento que ya existe con otro nombre.
3. **Identifica contradicciones** entre hipótesis, evidencias, decisiones, indicadores y visualizaciones. Repórtalas explícitamente (archivo, línea, IDs implicados) antes de corregirlas.
4. **Diferencia hechos, supuestos, simulaciones, interpretaciones y recomendaciones.** Usa estas etiquetas cuando escribas:
   - `[Hecho simulado]` dato derivado de `04-evidencias/`;
   - `[Supuesto]` afirmación sin evidencia;
   - `[Interpretación]` lectura del equipo o tuya;
   - `[Recomendación]` propuesta de acción.
5. **Identifica vacíos de conocimiento** y regístralos como preguntas (`P-`) en el [backlog](05-seguimiento/backlog.md#preguntas) o incertidumbres (`INC-`).
6. **Propón experimentos para reducir la incertidumbre**, priorizando incertidumbres de nivel alto. Usa [templates/experimento.md](templates/experimento.md) y define criterios de éxito **antes** de cualquier resultado.
7. **Evalúa el proyecto más allá del cumplimiento de actividades.** Cualquier evaluación debe cubrir las cuatro dimensiones: ejecución, aprendizaje, transformación y valor ([indicadores.md](05-seguimiento/indicadores.md)).
8. **Mantén la consistencia** entre archivos, indicadores y visualizaciones. Si cambias una cifra, actualiza todos los lugares donde aparece y ejecuta `python3 scripts/verificar_consistencia.py`.
9. **Preserva el historial de aprendizaje.** No reescribas el pasado: agrega entradas nuevas en [aprendizaje.md](05-seguimiento/aprendizaje.md), [registro-decisiones.md](06-decisiones/registro-decisiones.md) y [CHANGELOG.md](CHANGELOG.md).
10. **Documenta las razones de cada modificación importante** en el mensaje de commit, en la descripción del Pull Request y, si corresponde, en `CHANGELOG.md`.
11. **No elimines evidencias que contradigan las hipótesis del proyecto.** Una hipótesis contradicha cambia de estado; no desaparece.
12. **Solicita revisión humana para decisiones estratégicas**: cambios en la intención, la propuesta de valor, abandono de líneas de trabajo, escalamiento, presupuesto, personal o datos personales. Regístralas como `propuesta (pendiente de revisión humana)`.
13. **No inventes evidencias para justificar decisiones.** Si generas datos nuevos para un ejercicio, márcalos como simulados, documenta cómo se generaron (script, semilla) y no los mezcles con evidencias existentes sin un ID nuevo.
14. **Identifica oportunidades de transformación no consideradas** (actores no involucrados, restricciones que esconden oportunidades, bucles del sistema). Regístralas en el backlog o en un Issue.
15. **Actualiza las visualizaciones cuando cambie el conocimiento**: [evolucion-proyecto.md](07-visualizaciones/evolucion-proyecto.md), [mapa-sistema.md](07-visualizaciones/mapa-sistema.md), el [dashboard](07-visualizaciones/dashboard.html) (regenerando sus datos) y la sección "Estado actual" del README.

## Convenciones de identificadores

| Prefijo | Elemento | Archivo principal |
|---|---|---|
| `H-` | Hipótesis | `01-intencion/hipotesis.md` |
| `PAT-` | Patrón a modificar | `01-intencion/problema.md` |
| `ACT-` | Actor | `02-sistema/actores.md` |
| `PRO-`, `PF-` | Proceso, punto de falla | `02-sistema/procesos.md` |
| `DEP-` | Dependencia | `02-sistema/dependencias.md` |
| `RES-` | Restricción | `02-sistema/restricciones.md` |
| `EXP-` | Experimento | `03-experimentos/` |
| `EV-` | Evidencia | `04-evidencias/resultados.md` |
| `OBS-`, `ENT-` | Observación, entrevista | `04-evidencias/` |
| `IND-` | Indicador | `05-seguimiento/indicadores.md` |
| `BL-`, `P-` | Actividad, pregunta | `05-seguimiento/backlog.md` |
| `APR-` | Aprendizaje | `05-seguimiento/aprendizaje.md` |
| `DEC-` | Decisión | `06-decisiones/registro-decisiones.md` |
| `R-` | Riesgo | `06-decisiones/riesgos.md` |
| `INC-` | Incertidumbre | `06-decisiones/incertidumbres.md` |
| `ESC-` | Escenario | `06-decisiones/escenarios.md` |
| `RET-` | Retroalimentación | `08-comunicacion/retroalimentacion.md` |

Los IDs nunca se reutilizan. Usa siempre el siguiente número disponible.

## Flujos de trabajo típicos

### Analizar el estado del proyecto

1. Lee las fuentes del orden recomendado.
2. Ejecuta `python3 scripts/verificar_consistencia.py`.
3. Produce un informe con: estado por dimensión, contradicciones, vacíos, riesgos sin mitigar, decisiones pendientes de revisión humana y tres recomendaciones priorizadas (etiquetadas).

### Proponer la siguiente evolución

1. Identifica la incertidumbre de mayor nivel que bloquea una decisión.
2. Propón una hipótesis (`H-`) y un experimento (`EXP-`) con criterios previos.
3. Indica qué decisiones cambiarían según cada resultado posible.
4. Abre un Pull Request con la plantilla y marca la revisión humana.

### Incorporar resultados nuevos

1. Agrega los datos (con su procedencia) y una evidencia `EV-`.
2. Compara con los criterios **definidos antes**; no los ajustes después.
3. Actualiza el estado de la hipótesis, indicadores, aprendizaje, visualizaciones y README.
4. Registra la decisión derivada o propón una.

## Lo que nunca debes hacer

- Presentar el proyecto como oficial o real.
- Agregar nombres, cédulas, teléfonos u otros datos de personas reales.
- Cambiar criterios de éxito después de conocer resultados.
- Borrar hipótesis, evidencias, decisiones o aprendizajes.
- Declarar "éxito" cuando la evidencia es no concluyente.
- Tomar decisiones estratégicas sin marcar la revisión humana.

## Señales de alerta que debes reportar

- Una decisión sin evidencia que se presenta como basada en evidencia.
- Un indicador que mejora mientras otro relacionado empeora sin explicación.
- Una cifra que difiere entre dos archivos.
- Un actor de alta influencia que no ha sido involucrado.
- Una hipótesis "En experimentación" sin experimento asociado.
- Un enlace o ID roto.
