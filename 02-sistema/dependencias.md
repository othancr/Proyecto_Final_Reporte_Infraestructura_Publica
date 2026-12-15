# Dependencias

> ⚠️ Proyecto ficticio con fines didácticos.

Una dependencia es una condición externa al equipo de la que depende el avance del proyecto. Se clasifican por tipo y por grado de control.

| ID | Dependencia | Tipo | Depende de | Control del equipo | Estado (S8) | Afecta a |
|---|---|---|---|---|---|---|
| DEP-01 | Aprobación de la Dirección para modificar reglas de agenda (liberación sin penalización) | Institucional | [ACT-07](actores.md#act-07) | Bajo | Aprobación provisional solo para el piloto | EXP-003, [DEC-009](../06-decisiones/registro-decisiones.md#dec-009) |
| DEP-02 | Acceso a datos de agenda y asistencia (exportaciones semanales) | Datos | [ACT-04](actores.md#act-04) | Medio | Funciona de forma manual | Todos los indicadores |
| DEP-03 | Proveedor de mensajería SMS/WhatsApp con respuesta bidireccional | Tecnológica | Proveedor externo (ficticio) | Bajo | Contrato de prueba vence en la semana 12 | EXP-003, EXP-004 |
| DEP-04 | Lista de espera digitalizada | Operativa | ACT-04 | Medio | Hoja de cálculo compartida (provisional) | Reasignación |
| DEP-05 | Validación de seguridad y privacidad por TI | Tecnológica / legal | [ACT-09](actores.md#act-09) | Bajo | **No iniciada** | Escalamiento ([R-03](../06-decisiones/riesgos.md#r-03), [R-10](../06-decisiones/riesgos.md#r-10)) |
| DEP-06 | Disponibilidad de personal de REDES para llamadas | Operativa | ACT-04, ACT-07 | Bajo | 2,5 h/semana cubiertas con horas extra | [H-07](../01-intencion/hipotesis.md#h-07) |
| DEP-07 | Criterios de prioridad clínica para la lista de espera | Clínica | [ACT-05](actores.md#act-05) | Bajo | Borrador | Equidad ([R-08](../06-decisiones/riesgos.md#r-08)) |
| DEP-08 | Decisiones sobre oferta horaria (franjas vespertinas) | Institucional | ACT-07, sindicatos (no mapeados) | Muy bajo | Sin discutir | [DEC-010](../06-decisiones/registro-decisiones.md#dec-010) |

## Dependencias críticas

```mermaid
flowchart LR
    DEP01[DEP-01 Aprobación Dirección] --> EXP3[EXP-003 / EXP-004]
    DEP03[DEP-03 Mensajería bidireccional] --> EXP3
    DEP04[DEP-04 Lista de espera] --> EXP3
    DEP06[DEP-06 Horas de REDES] --> EXP3
    DEP05[DEP-05 Validación TI] --> ESC[Escalamiento a otros EBAIS]
    EXP3 --> ESC
    DEP07[DEP-07 Prioridad clínica] --> ESC
    style DEP05 fill:#f8d7da,stroke:#b02a37,color:#1b1b1b
    style DEP03 fill:#fff3cd,stroke:#997404,color:#1b1b1b
```

**Lectura:** el escalamiento depende de DEP-05, que no ha iniciado y no está bajo control del equipo. DEP-03 vence en la semana 12, lo que limita la extensión de EXP-003 propuesta en [DEC-009](../06-decisiones/registro-decisiones.md#dec-009).

## Pregunta para análisis

¿Debería el equipo invertir las semanas 9–10 en experimentar (EXP-004) o en resolver DEP-05? Ver [escenarios](../06-decisiones/escenarios.md).
