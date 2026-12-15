# Riesgos

> ⚠️ Proyecto ficticio con fines didácticos.

**Escala:** probabilidad (P) y impacto (I) de 1 (bajo) a 5 (alto). **Nivel** = P × I: 1–6 bajo · 8–12 medio · 15–25 alto.

## Matriz

| ID | Categoría | Riesgo | P | I | Nivel | Tendencia | Responsable | Estado |
|---|---|---|---|---|---|---|---|---|
| R-01 | Institucional | La Dirección no tiene autoridad para formalizar la liberación sin penalización fuera del piloto | 4 | 4 | 16 alto | → | ACT-07 | Abierto |
| R-02 | Institucional | Cambio de jefatura patrocinadora interrumpe el proyecto | 2 | 5 | 10 medio | → | Equipo | Abierto |
| R-03 | Tecnológico | Doble registro (agenda institucional + hoja de cálculo) genera errores e inconsistencias; falta aval de TI | 4 | 4 | 16 alto | ↑ | Equipo / ACT-09 | **Sin mitigar** |
| R-04 | Tecnológico | Fin de la prueba gratuita de mensajería (S12) o baja entregabilidad | 4 | 3 | 12 medio | ↑ | Equipo | Abierto |
| R-05 | Operativo | Sobrecarga del personal de REDES al aumentar el volumen | 4 | 4 | 16 alto | ↑ | ACT-04 / ACT-07 | Abierto |
| R-06 | Operativo | Lista de espera desactualizada o agotada | 3 | 3 | 9 medio | ↑ | ACT-04 | Materializado parcialmente (S8) |
| R-07 | Social | Exclusión de personas sin teléfono propio, adultas mayores o en zonas sin cobertura | 4 | 4 | 16 alto | → | Equipo | Abierto |
| R-08 | Social / ético | La reasignación favorece a quienes tienen disponibilidad inmediata (inequidad) | 3 | 4 | 12 medio | nuevo | ACT-05 / Equipo | Abierto |
| R-09 | Privacidad | El mensaje revela información de salud a terceros (pantalla de bloqueo, teléfonos compartidos) | 3 | 5 | 15 alto | ↓ | Equipo | Mitigado parcialmente |
| R-10 | Privacidad | Tratamiento de datos de contacto sin consentimiento informado específico; lista de espera en papel y hoja compartida | 3 | 5 | 15 alto | → | Equipo / ACT-09 | **Sin mitigar** |
| R-11 | Del proyecto | Sesgo de confirmación: presión por mostrar éxito lleva a sobreinterpretar resultados no concluyentes | 3 | 4 | 12 medio | ↑ | Equipo | Abierto |

## Detalle

### R-01

Sin cambio de regla institucional, la solución solo existe mientras dure el piloto. **Mitigación propuesta:** documentar evidencia para elevar la propuesta a niveles superiores ([08-comunicacion/resumen-ejecutivo.md](../08-comunicacion/resumen-ejecutivo.md)).

### R-02

**Mitigación:** documentación completa en este repositorio para que el conocimiento no dependa de personas.

### R-03

La hoja de cálculo de la lista de espera y las respuestas de confirmación no están integradas con la agenda institucional. Se detectaron 2 cupos reasignados que no se registraron en la agenda a tiempo (S7). **Mitigación:** [BL-011](../05-seguimiento/backlog.md#actividades), pendiente desde S6.

### R-04

**Mitigación:** [BL-020](../05-seguimiento/backlog.md#actividades); evaluar alternativas antes de S10.

### R-05

Vinculado a [H-07](../01-intencion/hipotesis.md#h-07) e [INC-01](incertidumbres.md#inc-01). El EBAIS Centro tiene aproximadamente el doble de volumen ([ENT-01](../04-evidencias/entrevistas.md#ent-01)). **Mitigación:** medir carga en EXP-004; explorar automatización de ofertas.

### R-06

En S8 la lista se agotó dos veces ([OBS-05](../04-evidencias/observaciones.md#obs-05--registro-de-tiempo-de-reasignación)). **Mitigación:** depurar la lista semanalmente; permitir inscripción por mensaje.

### R-07

13,6 % de números inválidos; 92,3 % de las personas de 65+ que respondieron prefieren la llamada. **Mitigación:** [EXP-005](../05-seguimiento/backlog.md#experimentos-pendientes), ATAP ([BL-019](../05-seguimiento/backlog.md#actividades)).

### R-08

Detectado a partir de [ENT-10](../04-evidencias/entrevistas.md#ent-10). No se registró quién rechazó un cupo ni por qué. **Mitigación:** criterios de prioridad clínica ([BL-015](../05-seguimiento/backlog.md#actividades)); registrar rechazos en EXP-004.

### R-09

**Mitigación aplicada:** mensajes sin especialidad ([OBS-07](../04-evidencias/observaciones.md#obs-07--especialidad-visible-en-la-pantalla-de-bloqueo)). **Pendiente:** teléfonos compartidos ([OBS-06](../04-evidencias/observaciones.md#obs-06--teléfonos-compartidos)); confirmar identidad sin revelar datos.

### R-10

Contexto normativo: protección de datos personales (Ley 8968 en Costa Rica, mencionada como referencia general). **Mitigación:** consentimiento explícito para el canal; eliminar listas en papel; revisión de TI. **Nota:** en este escenario simulado no se ha hecho ninguna evaluación jurídica real.

### R-11

El equipo tiende a describir EXP-003 como "exitoso". La evidencia lo clasifica como **no concluyente**. **Mitigación:** reglas de [AGENTS.md](../AGENTS.md) (criterios previos, no eliminar evidencias contrarias); revisión por pares en cada PR.

## Mapa de calor

```mermaid
quadrantChart
    title Riesgos por probabilidad e impacto
    x-axis Baja probabilidad --> Alta probabilidad
    y-axis Bajo impacto --> Alto impacto
    quadrant-1 Prioridad alta
    quadrant-2 Vigilar impacto
    quadrant-3 Aceptar
    quadrant-4 Vigilar frecuencia
    R-01: [0.78, 0.75]
    R-02: [0.3, 0.95]
    R-03: [0.8, 0.72]
    R-04: [0.75, 0.55]
    R-05: [0.72, 0.78]
    R-06: [0.55, 0.5]
    R-07: [0.76, 0.8]
    R-08: [0.52, 0.7]
    R-09: [0.5, 0.92]
    R-10: [0.56, 0.9]
    R-11: [0.58, 0.68]
```
