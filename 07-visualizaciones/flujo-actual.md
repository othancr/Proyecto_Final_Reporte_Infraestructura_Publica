# Flujo actual (PRO-01)

> ⚠️ Proceso **simplificado y ficticio**; no describe procedimientos oficiales de la CCSS. Detalle en [procesos.md](../02-sistema/procesos.md).

```mermaid
flowchart TD
    A([Persona necesita atención]) --> B["Solicita cita<br/>ventanilla, teléfono o canal digital"]
    B --> C[REDES asigna fecha y hora]
    C --> D[Entrega comprobante]
    D --> E[["Silencio: días o semanas<br/>sin contacto (PF-01)"]]
    E --> F{"¿Asiste el día<br/>de la cita?"}
    F -- Sí --> G[Atención]
    F -- No --> H[["Cupo perdido<br/>se descubre tarde (PF-02)"]]
    H --> I["Registro de ausencia<br/>sin causa (PF-04)"]
    G --> J([Fin])
    I --> J
    K[("Cuaderno de lista<br/>de espera informal PF-05")] -.->|a veces, si hay tiempo| H

    style E fill:#fff3cd,stroke:#997404,color:#1b1b1b
    style H fill:#f8d7da,stroke:#842029,color:#1b1b1b
    style I fill:#f8d7da,stroke:#842029,color:#1b1b1b
    style K fill:#e2e3e5,stroke:#41464b,color:#1b1b1b
```

## Datos asociados (línea base simulada)

- 400 citas, **88 ausencias (22,0 %)** → 88 cupos perdidos ([EV-001](../04-evidencias/resultados.md#ev-001--línea-base-de-ausentismo)).
- Ningún cupo recuperado de forma registrada.

## Secuencia de comunicación

```mermaid
sequenceDiagram
    participant P as Paciente
    participant R as REDES
    participant M as Profesional
    P->>R: Solicita cita
    R-->>P: Asigna fecha (comprobante)
    Note over P,R: Sin contacto durante días o semanas
    alt Asiste
        P->>M: Se presenta
    else No asiste
        Note over R,M: El cupo queda vacío
        R->>R: Registra ausencia (sin causa)
    end
```
