# Escenarios y trayectorias de evolución

> ⚠️ Proyecto ficticio con fines didácticos. Los escenarios son **exploratorios**: no son predicciones ni recomendaciones.

Los escenarios ayudan a decidir **qué observar** en las próximas semanas. Cada uno se basa en cómo se resuelvan dos incertidumbres críticas:

- **Eje 1 — Capacidad de reasignación** ([INC-01](incertidumbres.md#inc-01)): ¿escala o se satura?
- **Eje 2 — Apertura institucional** (R-01, DEP-01, DEP-05): ¿la Dirección y TI habilitan cambios de reglas y oferta?

|  | Capacidad de reasignación **escala** | Capacidad de reasignación **se satura** |
|---|---|---|
| **Apertura institucional alta** | [ESC-A](#esc-a) Escalamiento gradual | [ESC-C](#esc-c) Rediseño de la oferta |
| **Apertura institucional baja** | [ESC-B](#esc-b) Confirmación sin reglas nuevas | [ESC-D](#esc-d) Estancamiento |

## Trayectorias

```mermaid
flowchart LR
    S8([Semana 8<br/>EXP-003 no concluyente]) --> D9{DEC-009<br/>¿Se aprueba EXP-004?}
    D9 -- Sí --> E4[EXP-004<br/>S9–S12]
    D9 -- No --> D[ESC-D<br/>Estancamiento]
    E4 --> R4{Reasignación ≥ 50 %<br/>y carga ≤ 3 h?}
    R4 -- Sí --> TI{¿Aval de TI<br/>y reglas formales?}
    R4 -- No --> C[ESC-C<br/>Rediseño de oferta]
    TI -- Sí --> A[ESC-A<br/>Escalamiento gradual]
    TI -- No --> B[ESC-B<br/>Confirmación sin reasignación formal]
    B -.->|si cambia la jefatura| D
    C -.->|nuevas hipótesis| E6[EXP-006 franja vespertina]
```

---

### ESC-A

**Escalamiento gradual**

- **Narrativa:** EXP-004 muestra reasignación ≥ 50 % con IC aceptable y carga manejable. TI valida el flujo y la Dirección formaliza la liberación sin penalización. Se extiende al EBAIS Centro y luego al Sur.
- **Señales tempranas:** aprobación de DEC-009 en S9; respuesta de TI a BL-011; IND-V2 crece > 8 cupos/semana.
- **Riesgos dominantes:** R-05 (sobrecarga) y R-08 (equidad) al crecer.
- **Lo que se perdería:** foco en barreras estructurales; las personas con barreras seguirían faltando.

### ESC-B

**Confirmación sin reglas nuevas**

- **Narrativa:** la confirmación funciona, pero sin reglas formales ni integración tecnológica la reasignación sigue siendo informal. La institución gana información (menos ausencias sin aviso) pero poco valor.
- **Señales tempranas:** BL-011 sin respuesta en S10; DEP-03 no renovada.
- **Valor:** IND-T2 mejora, IND-V1 se estanca.

### ESC-C

**Rediseño de la oferta**

- **Narrativa:** la reasignación se satura; el equipo concluye que el cuello de botella no es la información sino la oferta y las barreras. Con apoyo de la Dirección se prueban franjas vespertinas, agrupación de citas por comunidad y confirmación vía ATAP.
- **Señales tempranas:** lista de espera agotada repetidamente; carga > 3 h; apertura de la Dirección a DEC-010.
- **Pregunta crítica:** ¿sigue siendo CitaÁgil un proyecto de "citas" o se convierte en un proyecto de "acceso"?

### ESC-D

**Estancamiento**

- **Narrativa:** DEC-009 no se aprueba o la prueba de mensajería termina sin reemplazo. El piloto se cierra; el conocimiento queda documentado pero el sistema vuelve a PRO-01.
- **Señales tempranas:** sin respuesta de la Dirección en S9; cambio de jefatura (R-02).
- **Valor residual:** el aprendizaje documentado en este repositorio y la verificación de teléfonos (DEC-008), que no requiere tecnología.

## Indicadores de vigilancia por escenario

| Señal | Fuente | A | B | C | D |
|---|---|---|---|---|---|
| Aprobación de DEC-009 | registro-decisiones | ✔ | ✔ | ✔ | ✘ |
| Reasignación ≥ 50 % en EXP-004 | datos | ✔ | ✔ | ✘ | — |
| Respuesta de TI (BL-011) | backlog | ✔ | ✘ | ? | ✘ |
| IND-V3 > 3 h | metricas.csv | ✘ | ? | ✔ | — |

## Preguntas para estudiantes

1. ¿Qué escenario les parece más probable con la evidencia actual? Justifiquen con IDs.
2. ¿Existe un quinto escenario no considerado (por ejemplo, una solución institucional nacional que vuelva irrelevante el piloto)?
3. ¿Qué experimento de bajo costo permitiría distinguir entre ESC-A y ESC-C antes de la semana 12?
