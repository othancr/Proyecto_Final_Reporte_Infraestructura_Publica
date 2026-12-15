# Evolución del proyecto y red de conocimiento

> ⚠️ Proyecto ficticio con fines didácticos. Esta página debe actualizarse cada vez que cambie el estado de una hipótesis, se cierre un experimento o se registre una decisión ([AGENTS.md](../AGENTS.md), regla 15).

## Red hipótesis → experimentos → evidencias → decisiones

```mermaid
flowchart LR
    subgraph H["Hipótesis"]
        H01["H-01 Recordatorios ≥30 %<br/>Parcialmente respaldada"]
        H02["H-02 Olvido >50 %<br/>Contradicha"]
        H03["H-03 Sin efecto con barreras<br/>Respaldada provisionalmente"]
        H04["H-04 Reasignación ≥50 %<br/>No concluyente"]
        H05["H-05 Preferencia WhatsApp<br/>En experimentación"]
        H06["H-06 Menor tiempo de espera<br/>Pendiente"]
        H07["H-07 Carga ≤3 h<br/>En experimentación"]
        H08["H-08 Llamada para 65+<br/>Pendiente"]
        H09["H-09 No respuesta predice ausencia<br/>Pendiente (exploratoria)"]
    end
    subgraph X["Experimentos"]
        E1[EXP-001]
        E2[EXP-002]
        E3[EXP-003]
        E4["EXP-004 propuesto"]
        E5["EXP-005 propuesto"]
    end
    subgraph V["Evidencias"]
        V1[EV-001]
        V2[EV-002]
        V3[EV-003]
        V4[EV-004]
        V5[EV-005]
        V6[EV-006]
        V7[EV-007]
        V8[EV-008]
        V9[EV-009]
        V10[EV-010]
        V12[EV-012]
        V13[EV-013]
    end
    subgraph D["Decisiones"]
        D2[DEC-002]
        D3[DEC-003]
        D4[DEC-004]
        D5[DEC-005]
        D6[DEC-006]
        D8[DEC-008]
        D9["DEC-009 propuesta"]
    end

    H01 --> E1
    H03 --> E1
    H02 --> E2
    H03 --> E2
    H05 --> E2
    H04 --> E3
    H07 --> E3
    H04 --> E4
    H06 --> E4
    H09 --> E4
    H08 --> E5
    E1 --> V2
    E1 --> V3
    E2 --> V4
    E2 --> V5
    E2 --> V6
    E3 --> V7
    E3 --> V8
    E3 --> V9
    E3 --> V13
    V1 --> D2
    V10 --> D3
    V2 --> D4
    V3 --> D4
    V4 --> D5
    V3 --> D6
    V4 --> D6
    V12 --> D6
    V5 --> D8
    V8 --> D9
    V9 --> D9
    V13 --> D9
    D3 --> E2
    D6 --> E3
    D9 --> E4

    classDef contra fill:#f8d7da,stroke:#842029,color:#1b1b1b
    classDef parcial fill:#fff3cd,stroke:#997404,color:#1b1b1b
    classDef resp fill:#d1e7dd,stroke:#0f5132,color:#1b1b1b
    classDef nc fill:#e2e3e5,stroke:#41464b,color:#1b1b1b
    classDef pend fill:#ffffff,stroke:#6c757d,stroke-dasharray: 4 4,color:#1b1b1b
    class H02 contra
    class H01 parcial
    class H03 resp
    class H04 nc
    class H05,H07 parcial
    class H06,H08,H09 pend
```

**Decisiones sin evidencia** (no aparecen conectadas a EV en la red): DEC-001, DEC-007, DEC-010. Su aislamiento visual es intencional.

## Línea de tiempo del proyecto

```mermaid
timeline
    title CitaÁgil · 8 semanas simuladas
    S1 : Formulación inicial "olvido"
       : DEC-001 · Línea base
    S2 : Línea base 22,0 %
       : DEC-002 · Diseño EXP-001
    S3 : Inicio EXP-001 y EXP-002
       : DEC-003 tras OBS-02
    S4 : Formulación de H-03
    S5 : Cierre EXP-001 25,5 %
       : DEC-004 · DEC-005 · H-02 contradicha
    S6 : Pivote DEC-006
       : DEC-007 app descartada
       : Inicio EXP-003
    S7 : DEC-008 verificación de teléfonos
    S8 : Cierre EXP-003 no concluyente
       : DEC-009 y DEC-010 propuestas
```

## Evolución de la propuesta de valor

```mermaid
gitGraph
    commit id: "v0 recordatorios"
    commit id: "EXP-001 diseño"
    branch exploracion-causas
    checkout exploracion-causas
    commit id: "EXP-002 causas"
    checkout main
    commit id: "EXP-001 resultado"
    merge exploracion-causas id: "v1 recordatorio como base"
    branch app-movil
    checkout app-movil
    commit id: "idea app (descartada)"
    checkout main
    commit id: "v2 confirmación + reasignación"
    commit id: "EXP-003 piloto"
    branch oferta-horaria
    checkout oferta-horaria
    commit id: "DEC-010 franja vespertina (propuesta)"
    checkout main
    commit id: "DEC-009 EXP-004 (propuesta)"
```

> Este diagrama es una **metáfora** de la evolución conceptual; no corresponde al historial real de commits.

## Trayectorias alternativas

```mermaid
flowchart LR
    hoy((S8)) --> a["ESC-A<br/>Escalamiento gradual"]
    hoy --> b["ESC-B<br/>Confirmación sin reglas"]
    hoy --> c["ESC-C<br/>Rediseño de la oferta"]
    hoy --> d["ESC-D<br/>Estancamiento"]
    a --> a2["S16: 3 EBAIS con reasignación"]
    b --> b2["S16: menos ausencias sin aviso,<br/>mismos cupos perdidos"]
    c --> c2["S16: piloto vespertino<br/>+ ATAP para 65+"]
    d --> d2["S12: cierre del piloto,<br/>conocimiento documentado"]
```

Detalle: [escenarios.md](../06-decisiones/escenarios.md).
