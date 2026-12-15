# Mapa de actores

```mermaid
flowchart LR
 C["Ciudadanía"] -->|Reporte| P["Entrada común"]
 P -->|Código y estado| C
 P --> R["Recepción y revisión"]
 R --> E["Entidad competente por confirmar"]
 E --> M["Mantenimiento"]
 M -->|Estado verificable| E
 E -->|Actualización| P
 G["Gestión y privacidad"] -.-> P
 G -.-> R
```

Relaciones propuestas, no acuerdos comprobados. Ver [actores](../02-sistema/actores.md).
