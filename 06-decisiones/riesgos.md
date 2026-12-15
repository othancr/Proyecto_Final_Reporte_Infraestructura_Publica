# Riesgos

Priorización cualitativa propuesta; no probabilidades medidas.

| ID | Riesgo | Prioridad | Mitigación propuesta |
|---|---|---|---|
| R-01 | Remisión incorrecta por competencia incierta | Crítica | Catálogo validado, revisión humana y trazabilidad |
| R-02 | Exposición de ubicación o información personal | Crítica | Minimización, permisos, no datos reales en demo |
| R-03 | Exclusión digital | Alta | Teclado, lenguaje claro, alternativa no digital |
| R-04 | Estados desactualizados o falsas expectativas | Alta | Responsable y fecha de actualización; no prometer reparación |
| R-05 | Duplicidad o abuso | Alta | Revisión, detección de duplicados y moderación |
| R-06 | Falta de recursos o acuerdo institucional | Crítica | Validar capacidades antes de integrar |
| R-07 | Reporte de urgencia por un canal inadecuado | Crítica | Advertir que no atiende emergencias; redirigir a canales oficiales |

Todos abiertos; medidas de demo no prueban seguridad en producción.

## Riesgos adicionales de 2.0

| ID | Riesgo | Prioridad | Mitigación propuesta |
|---|---|---|---|
| R-08 | Exponer denuncias o ubicaciones sensibles en mapa público | Crítica | Excluir sensibles; minimizar y controlar acceso. En 2.0 reclasificar el tipo podía eludir el filtro; también había subcategorías de seguridad fuera de su categoría. La corrección 2.1 y sus pruebas se documentan en restricciones. |
| R-09 | Prioridad sesgada o subestimación de riesgo | Crítica | Reglas explicables, revisión humana, canal oficial para urgencias |
| R-10 | Incentivos perversos y sesgo de datos | Alta | Reputación y predicción futuras; no privilegiar por volumen ni puntuación |

Riesgos abiertos, no incidentes observados.

## Riesgos identificados en la revisión 2.1

| ID | Riesgo | Prioridad | Mitigación propuesta |
|---|---|---|---|
| R-11 | Ampliar de cuatro a diez categorías sin evidencia nueva de demanda | Alta | Validar primero cuatro casos originales, reconsiderar alcance con BL-13 y OBS-02 |
| R-12 | Circularidad de revisión IA-IA, falsa independencia | Alta | Conservar crítica como insumo, buscar revisión humana externa y fuentes independientes |
| R-13 | Sesgo de quien diseña, facilita y evalúa tareas | Alta | Congelar protocolos, contrabalancear tareas, separar roles y documentar falta de independencia |

El riesgo residual de privacidad permanece abierto incluso con pruebas técnicas de la demo.
