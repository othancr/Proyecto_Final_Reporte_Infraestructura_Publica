# Mapa del sistema

> ⚠️ Proyecto ficticio con fines didácticos. Mapa causal **interpretativo**: las relaciones marcadas con línea punteada no han sido verificadas con datos.

## Diagrama causal

Signos: **(+)** las variables cambian en la misma dirección · **(−)** cambian en direcciones opuestas.

```mermaid
flowchart TD
    subgraph Barreras["Barreras estructurales"]
        TR["Transporte limitado<br/>21,7 % de causas"]
        HL["Horario laboral rígido<br/>20,0 % de causas"]
        CU["Cuidado de familiares<br/>5,8 %"]
    end
    subgraph Informacion["Información y comunicación"]
        OL["Olvido<br/>26,7 %"]
        DC["Datos de contacto inválidos<br/>13,6 %"]
        CO["Comunicación unidireccional"]
        RC["Recordatorio SMS"]
        CF["Confirmación anticipada"]
    end
    subgraph Agenda["Agenda y capacidad"]
        AU["Ausencia sin aviso"]
        LB["Cupo liberado con anticipación"]
        RA["Reasignación"]
        CP["Cupos perdidos"]
        LE["Lista de espera"]
        CR["Carga de REDES"]
        TE["Tiempo de espera para cita"]
    end
    subgraph Confianza["Confianza"]
        DD["Demanda defensiva<br/>'pedir cita por si acaso'"]
        TP["Temor a perder el lugar"]
    end

    TR -->|+| AU
    HL -->|+| AU
    CU -->|+| AU
    OL -->|+| AU
    RC -->|− solo sin barreras| OL
    DC -->|+| CO
    CO -->|+| AU
    CF -->|+| LB
    CF -->|−| AU
    TP -->|−| LB
    LB -->|+| RA
    LE -->|+| RA
    RA -->|−| CP
    AU -->|+| CP
    RA -->|+| CR
    CR -->|−| RA
    CP -->|+| TE
    TE -.->|+ no verificado| DD
    DD -.->|+ no verificado| AU
    RA -.->|−| TE

    classDef verificado fill:#d1e7dd,stroke:#0f5132,color:#1b1b1b
    classDef parcial fill:#fff3cd,stroke:#997404,color:#1b1b1b
    classDef hipotesis fill:#f8d7da,stroke:#842029,color:#1b1b1b
    class TR,HL,OL,DC,AU,CP verificado
    class RC,CF,LB,RA,CR parcial
    class DD,TP,TE hipotesis
```

**Leyenda de colores:** verde = respaldado por evidencia simulada (EV-001 a EV-005) · amarillo = evidencia parcial (EXP-001, EXP-003) · rojo = hipótesis de sistema sin datos.

## Bucles de retroalimentación

```mermaid
flowchart LR
    subgraph B1["B1 · Desconfianza (refuerzo)"]
        a1[Cupos perdidos] --> a2[Mayor espera] --> a3[Demanda defensiva] --> a4[Más ausencias] --> a1
    end
    subgraph B2["B2 · Información (equilibrio)"]
        b1[Confirmación] --> b2[Liberación anticipada] --> b3[Reasignación] --> b4[Menor espera] --> b5[Más confianza para liberar] --> b2
    end
    subgraph B3["B3 · Carga (limitante)"]
        c1[Más reasignaciones] --> c2[Más carga de REDES] --> c3[Menos capacidad de llamar] --> c4[Menos reasignaciones]
        c4 -.-> c1
    end
```

## Lectura del sistema

1. **Puntos de apalancamiento comprobados:** recordatorio (sobre el olvido) y confirmación (sobre la ausencia sin aviso).
2. **Punto de apalancamiento limitado:** la reasignación depende de la lista de espera y de la carga de REDES (B3).
3. **Fuera del alcance actual:** transporte y horario laboral, que generan el 41,7 % de las ausencias declaradas.
4. **Hipótesis de sistema más importante sin verificar:** la demanda defensiva (B1). Si existe, reducir los cupos perdidos podría reducir también las solicitudes "por si acaso". Ver [ENT-02](../04-evidencias/entrevistas.md#ent-02).

Fuentes: [procesos.md](../02-sistema/procesos.md#bucles-de-retroalimentación-del-sistema), [resultados.md](../04-evidencias/resultados.md).
