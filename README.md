# CitaÁgil · Repositorio de innovación evolutiva

> ⚠️ **Proyecto ficticio con fines didácticos** para el curso **SINT-756 Innovación y Gestión de Proyectos** (Universidad CENFOTEC). CitaÁgil **no es una iniciativa oficial de la Caja Costarricense de Seguro Social (CCSS)**. El "Área de Salud Los Robles", sus EBAIS, las personas entrevistadas, los experimentos y todos los datos son **simulados**, aunque se diseñaron para ser realistas y consistentes entre sí.

Este repositorio es la **memoria evolutiva** de un proyecto de innovación, para el curso de Innovación del CCECR. No es una carpeta de entregables ni un gestor de tareas: es una base de conocimiento que personas y agentes de inteligencia artificial pueden leer, cuestionar, evaluar y modificar. Cada afirmación se conecta con una evidencia, cada evidencia con una hipótesis y cada hipótesis con las decisiones que motivó.

| 🎯 Ver rápido | |
|---|---|
| Dashboard interactivo | [07-visualizaciones/dashboard.html](07-visualizaciones/dashboard.html) · [versión publicada](https://universidad-cenfotec.github.io/cita-agil-innovacion/07-visualizaciones/dashboard.html) |
| Presentación | [08-comunicacion/presentacion.html](08-comunicacion/presentacion.html) · [versión publicada](https://universidad-cenfotec.github.io/cita-agil-innovacion/08-comunicacion/presentacion.html) |
| Resumen ejecutivo | [08-comunicacion/resumen-ejecutivo.md](08-comunicacion/resumen-ejecutivo.md) |
| Reglas para agentes de IA | [AGENTS.md](AGENTS.md) |

## Descripción del proyecto

CitaÁgil explora cómo mejorar el acceso y el seguimiento de citas médicas en atención primaria. Empezó como una idea sencilla (enviar recordatorios) y, tras ocho semanas de experimentación simulada, evolucionó hacia un mecanismo de **confirmación anticipada y reasignación dinámica de citas**, con preguntas abiertas sobre barreras estructurales como el transporte y los horarios laborales.

## Intención de transformación

> **Pasar de un sistema centrado en _asignar citas_ a un sistema orientado a la _continuidad de la atención_, que reduzca la incertidumbre de las personas pacientes y aproveche mejor los recursos institucionales.**

Detalle: [problema](01-intencion/problema.md) · [transformación](01-intencion/transformacion.md) · [propuesta de valor](01-intencion/propuesta-valor.md).

## Estado actual (semana 8 de 8)

| Dimensión | Estado | Síntesis |
|---|---|---|
| Ejecución | 🟠 | 3 experimentos cerrados; 70 % de actividades completadas en S8 |
| Aprendizaje | 🟢 | 6 de 9 hipótesis con evidencia; el problema fue reformulado |
| Transformación | 🟠 | Nuevo proceso en un EBAIS; reglas institucionales sin cambio |
| Valor | 🟠 | 17 cupos recuperados; mejora de cupos perdidos no concluyente |
| Riesgos | 🔴 | Revisión de privacidad con TI pendiente |

**Fase:** cierre del piloto EXP-003 y decisión pendiente sobre EXP-004. Ver [estado del proyecto](05-seguimiento/estado-proyecto.md).

## Principales hipótesis

| ID | Hipótesis | Estado |
|---|---|---|
| [H-01](01-intencion/hipotesis.md#h-01) | Los recordatorios SMS reducen la ausencia ≥ 30 % | Parcialmente respaldada (−25,5 %) |
| [H-02](01-intencion/hipotesis.md#h-02) | El olvido explica más del 50 % de las ausencias | **Contradicha** (26,7 %) |
| [H-03](01-intencion/hipotesis.md#h-03) | Los recordatorios no funcionan con barreras de transporte u horario | Respaldada provisionalmente |
| [H-04](01-intencion/hipotesis.md#h-04) | Con confirmación anticipada se reasigna ≥ 50 % de los cupos liberados | **No concluyente** (55,6 %, IC 39,6–70,5 %) |
| [H-07](01-intencion/hipotesis.md#h-07) | El personal gestiona la reasignación con ≤ 3 h/semana | En experimentación |

Tablero completo con las 9 hipótesis: [hipotesis.md](01-intencion/hipotesis.md).

## Aprendizajes relevantes

1. **El problema estaba mal formulado.** "Las personas olvidan" contenía la solución (recordar). El olvido explica una de cada cuatro ausencias.
2. **El promedio ocultaba dos poblaciones.** El SMS reduce 40 % la ausencia sin barreras y casi nada con barreras.
3. **Preguntar en vez de recordar genera información.** La ausencia sin aviso bajó de 22,0 % a 9,6 % con confirmación anticipada.
4. **Información no es valor.** Si no hay a quién reasignar el cupo, se sigue perdiendo.

Ver [registro de aprendizaje](05-seguimiento/aprendizaje.md).

## Indicadores principales

| Indicador | Base | Meta | Actual |
|---|---|---|---|
| [IND-T2](05-seguimiento/indicadores.md#ind-t2) Ausencias sin aviso | 22,0 % | ≤ 10 % | 9,6 % (S6–S8, EBAIS Norte) |
| [IND-V1](05-seguimiento/indicadores.md#ind-v1) Cupos perdidos | 22,0 % | ≤ 15 % | 16,2 % (S8) |
| [IND-V2](05-seguimiento/indicadores.md#ind-v2) Cupos recuperados (acum.) | 0 | 30 a la S12 | 17 |
| [IND-V3](05-seguimiento/indicadores.md#ind-v3) Horas adicionales de personal | 0 | ≤ 3 h/sem | 2,5 h/sem |
| [IND-A2](05-seguimiento/indicadores.md#ind-a2) Decisiones con evidencia | — | ≥ 80 % | 70 % |

Serie semanal: [metricas.csv](05-seguimiento/metricas.csv) · sistema completo: [indicadores.md](05-seguimiento/indicadores.md).

## Decisiones recientes

| ID | Semana | Decisión | Estado |
|---|---|---|---|
| [DEC-006](06-decisiones/registro-decisiones.md#dec-006) | S6 | Pivote hacia confirmación anticipada y reasignación | Implementada (discutible: sin control) |
| [DEC-007](06-decisiones/registro-decisiones.md#dec-007) | S6 | Descartar una app móvil propia | Vigente (sin evidencia) |
| [DEC-008](06-decisiones/registro-decisiones.md#dec-008) | S7 | Verificar teléfonos en ventanilla | Implementada en EBAIS Norte |
| [DEC-009](06-decisiones/registro-decisiones.md#dec-009) | S8 | Extender a EXP-004 con control concurrente | ⏳ Requiere revisión humana |
| [DEC-010](06-decisiones/registro-decisiones.md#dec-010) | S8 | Explorar franjas vespertinas | ⏳ Requiere revisión humana |

## Incertidumbres pendientes

- [INC-01](06-decisiones/incertidumbres.md#inc-01) ¿Escala la reasignación con más volumen?
- [INC-02](06-decisiones/incertidumbres.md#inc-02) ¿Cómo llegar a personas de 65+?
- [INC-04](06-decisiones/incertidumbres.md#inc-04) ¿Por qué el 23,3 % no responde la confirmación?
- [INC-06](06-decisiones/incertidumbres.md#inc-06) ¿Resolvería un cambio de oferta horaria las barreras estructurales?

## Mapa de navegación

```mermaid
flowchart LR
    I["01 Intención<br/>¿qué y por qué?"] --> S["02 Sistema<br/>actores, procesos"]
    S --> X["03 Experimentos"]
    X --> V["04 Evidencias<br/>datos simulados"]
    V --> F["05 Seguimiento<br/>indicadores, backlog"]
    F --> D["06 Decisiones<br/>riesgos, escenarios"]
    D -->|nuevas hipótesis| I
    V --> G["07 Visualizaciones"]
    D --> C["08 Comunicación"]
```

| Carpeta | Contenido | Tema del curso |
|---|---|---|
| [01-intencion/](01-intencion/) | [problema](01-intencion/problema.md), [transformación](01-intencion/transformacion.md), [propuesta de valor](01-intencion/propuesta-valor.md), [hipótesis](01-intencion/hipotesis.md) | 1 · Diseño de proyectos innovadores |
| [02-sistema/](02-sistema/) | [actores](02-sistema/actores.md), [procesos](02-sistema/procesos.md), [dependencias](02-sistema/dependencias.md), [restricciones](02-sistema/restricciones.md) | 1 · Diseño |
| [03-experimentos/](03-experimentos/) | [portafolio](03-experimentos/README.md), [EXP-001](03-experimentos/EXP-001.md), [EXP-002](03-experimentos/EXP-002.md), [EXP-003](03-experimentos/EXP-003.md) | 1 · Diseño / 3 · Seguimiento |
| [04-evidencias/](04-evidencias/) | [observaciones](04-evidencias/observaciones.md), [entrevistas](04-evidencias/entrevistas.md), [datos-simulados.csv](04-evidencias/datos-simulados.csv), [resultados](04-evidencias/resultados.md) | 3 · Seguimiento y evaluación |
| [05-seguimiento/](05-seguimiento/) | [indicadores](05-seguimiento/indicadores.md), [metricas.csv](05-seguimiento/metricas.csv), [backlog](05-seguimiento/backlog.md), [estado](05-seguimiento/estado-proyecto.md), [aprendizaje](05-seguimiento/aprendizaje.md) | 3 · Seguimiento ágil |
| [06-decisiones/](06-decisiones/) | [decisiones](06-decisiones/registro-decisiones.md), [riesgos](06-decisiones/riesgos.md), [incertidumbres](06-decisiones/incertidumbres.md), [escenarios](06-decisiones/escenarios.md) | 3 · Seguimiento / 1 · Diseño |
| [07-visualizaciones/](07-visualizaciones/) | [mapa del sistema](07-visualizaciones/mapa-sistema.md), [actores](07-visualizaciones/mapa-actores.md), [flujo actual](07-visualizaciones/flujo-actual.md), [flujo propuesto](07-visualizaciones/flujo-propuesto.md), [evolución](07-visualizaciones/evolucion-proyecto.md), [dashboard](07-visualizaciones/dashboard.html) | 2 · Herramientas visuales |
| [08-comunicacion/](08-comunicacion/) | [resumen ejecutivo](08-comunicacion/resumen-ejecutivo.md), [narrativa](08-comunicacion/narrativa-transformacion.md), [presentación](08-comunicacion/presentacion.html), [retroalimentación](08-comunicacion/retroalimentacion.md) | 4 · Comunicación efectiva |
| [templates/](templates/) | Plantillas de [hipótesis](templates/hipotesis.md), [experimento](templates/experimento.md), [evidencia](templates/evidencia.md), [decisión](templates/decision.md), [revisión](templates/revision-proyecto.md) | Reutilización |
| [scripts/](scripts/) | [generar_datos.py](scripts/generar_datos.py), [actualizar_dashboard.py](scripts/actualizar_dashboard.py), [verificar_consistencia.py](scripts/verificar_consistencia.py) | Trazabilidad |

**Identificadores.** Todo elemento tiene un ID único (`H-`, `EXP-`, `EV-`, `IND-`, `DEC-`, `R-`, `INC-`, `ACT-`…). La tabla completa de prefijos está en [AGENTS.md](AGENTS.md#convenciones-de-identificadores). Para seguir un elemento por todo el repositorio, busca su ID.

## Trabajar con agentes de IA

1. Pide al agente que lea [AGENTS.md](AGENTS.md) **antes** de cualquier tarea. Herramientas como Claude Code, Codex o Copilot reconocen este archivo automáticamente.
2. Ejemplos de solicitudes útiles:
   - *"Analiza el estado del proyecto en las cuatro dimensiones y señala contradicciones entre hipótesis, evidencias y decisiones."*
   - *"¿Qué decisión de `06-decisiones/registro-decisiones.md` está peor justificada? Propón cómo obtener evidencia."*
   - *"Diseña EXP-005 usando `templates/experimento.md` para reducir INC-02."*
   - *"Usa `04-evidencias/datos-simulados.csv` para verificar las cifras de EXP-003 y busca patrones no documentados."*
   - *"Propón la siguiente evolución del proyecto considerando los cuatro escenarios."*
3. Exige que el agente etiquete hechos simulados, supuestos, interpretaciones y recomendaciones.
4. Revisa los cambios mediante Pull Request ([plantilla](.github/pull_request_template.md)) y ejecuta:

```bash
python3 scripts/verificar_consistencia.py   # cifras, enlaces e identificadores
python3 scripts/actualizar_dashboard.py     # regenera los datos del dashboard
```

Las decisiones estratégicas siempre requieren revisión humana.

## Reutilizar este repositorio para otro proyecto

Este repositorio está configurado como **plantilla** de GitHub ("Use this template").

1. Crea un repositorio nuevo desde la plantilla.
2. Conserva la estructura de carpetas, `AGENTS.md`, `templates/`, `.github/` y `scripts/verificar_consistencia.py`.
3. Reemplaza el contenido de CitaÁgil empezando por `01-intencion/`: primero el problema y la intención, después las hipótesis. **No empieces por la solución.**
4. Borra `04-evidencias/datos-simulados.csv`, `05-seguimiento/metricas.csv` y `scripts/generar_datos.py`, o reemplázalos por tus propios datos (y ajusta las cifras esperadas en `verificar_consistencia.py`).
5. Ajusta los indicadores manteniendo las cuatro dimensiones.
6. Actualiza `AGENTS.md` con la intención de tu proyecto y cualquier regla adicional.
7. Crea etiquetas, milestones e Issues siguiendo [.github/CONFIGURACION-GITHUB.md](.github/CONFIGURACION-GITHUB.md).

## Para docentes y estudiantes: ejercicios sugeridos

- **Diseño:** ¿la propuesta de valor v2 resuelve las barreras estructurales o solo las hace visibles?
- **Visual:** actualicen el mapa del sistema incorporando a las personas cuidadoras (ACT-03).
- **Seguimiento:** recalculen IND-V1 excluyendo las semanas no comparables. ¿Cambia la lectura?
- **Comunicación:** reescriban el resumen ejecutivo para el equipo de TI, actor aún no involucrado.
- **Crítica:** encuentren al menos tres inconsistencias o debilidades deliberadas del proyecto (pista: DEC-006, DEC-007, OBS-07, IND-T2).

## Historial

Ver [CHANGELOG.md](CHANGELOG.md). El historial de commits reconstruye la evolución **simulada** del proyecto con fines didácticos; las fechas de los commits son las fechas reales de construcción del repositorio y **no** representan actividades reales.
