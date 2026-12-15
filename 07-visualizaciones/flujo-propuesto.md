# Flujo propuesto (PRO-03, en prueba)

> ⚠️ Proceso **ficticio** probado en EXP-003 (EBAIS Norte, semanas 6–8 simuladas). No es un procedimiento aprobado. Detalle en [procesos.md](../02-sistema/procesos.md#pro-03--proceso-propuesto-en-exp-003-semanas-68-ebais-norte).

```mermaid
flowchart TD
    A([Persona necesita atención]) --> B[Solicita cita]
    B --> C[REDES asigna cita<br/>+ verifica teléfono DEC-008]
    C --> D["T − 72 h: mensaje SMS/WhatsApp<br/>1 = confirmar · 2 = liberar"]
    D --> E{Respuesta}
    E -- "Confirma 61,7 %" --> F[Recordatorio T − 24 h]
    E -- "Libera 15,0 %" --> G[Cupo disponible]
    E -- "Sin respuesta 23,3 %" --> H[Recordatorio T − 24 h]
    H -.->|propuesto: llamada H-09| H2[Llamada de verificación]
    G --> I[Ofrecer a lista de espera<br/>máx. 3 intentos, 4 h c/u]
    I --> J{¿Reasignado?}
    J -- "Sí 55,6 %" --> K[Persona en espera asiste<br/>17 de 20]
    J -- "No 44,4 %" --> L[["Cupo perdido<br/>pero conocido con anticipación"]]
    G --> R[Paciente que liberó:<br/>reprogramación prioritaria]
    F --> M{¿Asiste?}
    H --> M
    M -- Sí --> N[Atención]
    M -- No --> O[["Ausencia sin aviso<br/>9,6 % del total"]]

    style D fill:#cfe2ff,stroke:#084298,color:#1b1b1b
    style G fill:#d1e7dd,stroke:#0f5132,color:#1b1b1b
    style K fill:#d1e7dd,stroke:#0f5132,color:#1b1b1b
    style L fill:#fff3cd,stroke:#997404,color:#1b1b1b
    style O fill:#f8d7da,stroke:#842029,color:#1b1b1b
    style H2 fill:#e2e3e5,stroke:#41464b,stroke-dasharray: 5 5,color:#1b1b1b
```

## Comparación con el flujo actual

| Aspecto | Actual (PRO-01) | Propuesto (PRO-03) |
|---|---|---|
| Momento en que se conoce la ausencia | Día de la cita | 72 h antes (para 15,0 % que libera) |
| Comunicación | Unidireccional | Bidireccional |
| Ausencia sin aviso | 22,0 % | 9,6 % |
| Cupos perdidos | 22,0 % | 17,5 % |
| Carga adicional | 0 | 2,0–2,5 h/semana |
| Reglas formales | Existentes | **No formalizadas** |

Evidencia: [EV-007](../04-evidencias/resultados.md#ev-007--respuestas-a-la-confirmación-anticipada), [EV-008](../04-evidencias/resultados.md#ev-008--reasignación-de-cupos), [EV-013](../04-evidencias/resultados.md#ev-013--ausencia-sin-aviso-y-cupos-perdidos).

## Puntos débiles del flujo propuesto (para discusión)

1. ¿Qué pasa con las personas sin teléfono válido? El flujo no tiene rama para ellas.
2. La rama "sin respuesta" no tiene acción diferenciada, aunque concentra el mayor riesgo.
3. La reprogramación prioritaria de quien libera no se midió ([INC-05](../06-decisiones/incertidumbres.md#inc-05)).
4. El orden de la lista de espera no tiene criterios clínicos aprobados ([R-08](../06-decisiones/riesgos.md#r-08)).
