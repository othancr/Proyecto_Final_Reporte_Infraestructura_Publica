# Mapa de actores y relaciones

> ⚠️ Proyecto ficticio con fines didácticos. Basado en [02-sistema/actores.md](../02-sistema/actores.md).

## Grafo de relaciones

```mermaid
flowchart LR
    P["ACT-01<br/>Pacientes"]
    AM["ACT-02<br/>Personas 65+"]
    CU["ACT-03<br/>Cuidadoras"]
    RE["ACT-04<br/>REDES / ventanilla"]
    MD["ACT-05<br/>Profesionales de salud"]
    AT["ACT-06<br/>ATAP"]
    DI["ACT-07<br/>Dirección del Área"]
    CS["ACT-08<br/>Contraloría de Servicios"]
    TI["ACT-09<br/>TI regional"]
    LE["ACT-10<br/>Lista de espera"]
    EM["ACT-11<br/>Empleadores"]
    TP["ACT-12<br/>Transporte"]
    EQ["ACT-13<br/>Equipo CitaÁgil"]

    RE <-->|cita, confirmación| P
    RE -->|ofrece cupo| LE
    DI -->|reglas de agenda| RE
    MD -->|prioridad clínica| LE
    CU <-->|media| AM
    AM --> P
    AT -.->|visitas, oportunidad| AM
    P -->|quejas| CS
    CS -.->|datos no usados| DI
    EM -->|restringe| P
    TP -->|restringe| P
    TI -->|veto / aval| RE
    EQ --> RE
    EQ --> DI
    EQ -.->|sin contacto| TI
    EQ -.->|sin contacto| CU

    classDef involucrado fill:#d1e7dd,stroke:#0f5132,color:#1b1b1b
    classDef noinv fill:#f8d7da,stroke:#842029,color:#1b1b1b
    class P,AM,RE,MD,AT,DI,CS,LE,EQ involucrado
    class CU,TI,EM,TP noinv
```

Verde = involucrado en el rediseño (9 actores, [IND-T3](../05-seguimiento/indicadores.md#ind-t3)). Rojo = no involucrado. Línea punteada = relación débil u oportunidad no aprovechada.

## Influencia vs. afectación

```mermaid
quadrantChart
    title Actores por influencia y afectación
    x-axis Baja afectación --> Alta afectación
    y-axis Baja influencia --> Alta influencia
    quadrant-1 Gestionar de cerca
    quadrant-2 Mantener satisfechos
    quadrant-3 Monitorear
    quadrant-4 Mantener informados y empoderar
    Pacientes: [0.9, 0.2]
    Personas 65+: [0.85, 0.12]
    Cuidadoras: [0.55, 0.15]
    REDES: [0.85, 0.5]
    Profesionales: [0.55, 0.55]
    ATAP: [0.5, 0.45]
    Direccion: [0.5, 0.9]
    Contraloria: [0.25, 0.5]
    TI regional: [0.2, 0.88]
    Lista de espera: [0.8, 0.1]
    Empleadores: [0.3, 0.6]
    Transporte: [0.28, 0.58]
```

**Observación crítica:** TI regional está en el cuadrante "mantener satisfechos" (alta influencia, baja afectación) y **no ha sido contactado**. Es el principal riesgo de relación del proyecto ([R-03](../06-decisiones/riesgos.md#r-03)).
