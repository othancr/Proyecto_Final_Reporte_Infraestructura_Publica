# Flujo actual

**Modelo hipotético**, basado en mi planteamiento inicial. No representa una observación de campo.

```mermaid
flowchart LR
 A["Situación o mejora identificada"] --> B["Buscar canal"]
 B --> C{"¿Canal identificado?"}
 C -->|Sí| D["Completar reporte"]
 C -->|No| E["Reintentar o desistir"]
 D --> F["Esperar respuesta"]
 F --> G{"¿Estado disponible?"}
 G -->|No| B
 G -->|Sí| H["Consultar estado"]
```

Intención: mostrar posibles puntos de fricción sin afirmar su frecuencia. Ver [problema](../01-intencion/problema.md).
