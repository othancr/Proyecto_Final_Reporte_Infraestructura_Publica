# Flujo propuesto

Diseño conceptual, no proceso institucional aprobado.

```mermaid
flowchart TD
 A["Situación no urgente"] --> B["Tipo, categoría y ubicación"]
 B --> C["Revisar coincidencias"]
 C --> D["Código y estado recibido"]
 D --> E{"¿Solicitud sensible?"}
 E -->|Sí| F["Consulta restringida"]
 E -->|No| G["Mapa colectivo minimizado"]
 D --> H["Prioridad sugerida y orientación"]
 H --> I["Revisión humana de competencia"]
 I --> J["Atención o evaluación de propuesta"]
 J --> K["Estado y cierre verificables"]
 K -.-> L["Análisis agregado futuro"]
```

El mapa, los estados y la prioridad se demuestran con datos ficticios. No se efectúa remisión institucional. Ver [prototipo](prototipo.html).
