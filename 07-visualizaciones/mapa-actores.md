# Mapa de actores

```mermaid
flowchart LR
 C["Ciudadanía"] -->|Reporte| P["Entrada común"]
 P -->|Código y estado| C
 P --> R["Recepción y revisión"]
 R -->|Competencia y prioridad por validar| E["Entidad competente por confirmar"]
 E --> M["Mantenimiento"]
 M -->|Estado verificable| E
 E -->|Actualización| P
 G["Gestión y privacidad"] -.-> P
 G -.-> R
 P -.-> V["Mapa no sensible"]
 E -.-> A["Planificación preventiva futura"]
```

Relaciones propuestas, no acuerdos comprobados. Ver [actores](../02-sistema/actores.md).
