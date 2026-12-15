# Mapa del sistema

```mermaid
flowchart TD
 A["Información dispersa"] -.-> B["Esfuerzo de búsqueda"]
 B -.-> C["Reporte incompleto o mal dirigido"]
 C -.-> D["Reintentos e incertidumbre"]
 D -.-> B
 I["Entrada común"] -.-> J["Datos estructurados"]
 J -.-> K["Revisión de competencia"]
 K -.-> L["Seguimiento verificable"]
 M["Acuerdos y recursos"] -.-> K
 M -.-> L
 N["Privacidad y accesibilidad"] -.-> I
```

Las flechas discontinuas indican mecanismos hipotéticos. El reporte no equivale a reparación. Contrastar con [hipótesis](../01-intencion/hipotesis.md) y [riesgos](../06-decisiones/riesgos.md).
