# Flujo propuesto

**Diseño conceptual**, no proceso institucional aprobado.

```mermaid
flowchart TD
 A["Daño no urgente"] --> B["Formulario común"]
 B --> C["Categoría, ubicación, descripción"]
 C --> D{"Datos suficientes"}
 D -->|No| C
 D -->|Sí| E["Código y estado recibido"]
 E --> F["Orientación y revisión humana"]
 F --> G{"Competencia confirmada"}
 G -->|No| F
 G -->|Sí| H["Remisión y atención"]
 H --> I["Estado actualizado por responsable"]
 I --> J["Cierre verificado"]
```

Intención: separar la interfaz de la responsabilidad institucional. [Prototipo](prototipo.html) reproduce solo registro y seguimiento ficticio, no la remisión real.
