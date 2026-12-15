# Mapa del sistema

```mermaid
flowchart TD
 A["Información dispersa"] -.-> B["Esfuerzo de búsqueda"]
 B -.-> C["Solicitud incompleta o duplicada"]
 C -.-> D["Reintentos e incertidumbre"]
 D -.-> B
 I["Entrada común"] -.-> J["Clasificación y datos estructurados"]
 J -.-> K["Orientación y prioridad sugerida"]
 K -.-> L["Revisión y seguimiento"]
 M["Acuerdos y recursos"] -.-> L
 N["Privacidad y accesibilidad"] -.-> I
 L -.-> P["Datos agregados de recurrencias"]
 P -.-> Q["Planificación preventiva futura"]
 Q -.-> R["Menor recurrencia esperada"]
```

Flechas discontinuas: mecanismos hipotéticos. El último tramo no está implementado ni validado. [Hipótesis](../01-intencion/hipotesis.md) · [Hoja de ruta](../05-seguimiento/hoja-de-ruta.md).
