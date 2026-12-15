# InfraReporte — Sistema digital para reportar daños en infraestructura pública

**Soy Jonathan Alvarado y desarrollo este proyecto de manera individual.**  
**Curso:** SINT-756 Innovación y Gestión de Proyectos · Universidad CENFOTEC  
**Contexto:** Costa Rica · **Estado:** propuesta académica y prototipo demostrativo

> **No es un servicio oficial.** No recibe reportes reales, no consulta GPS ni envía información a instituciones. No usar para emergencias ni introducir datos personales.

## ¿Qué quiero transformar?

En mi proyecto planteo que, ante un bache, daño en un edificio público, luminaria averiada o fuga de agua, puede resultar difícil identificar el canal de reporte y consultar el estado. La magnitud y las causas deben validarse: no afirmo que no existan canales oficiales.

Propongo una entrada digital común con categoría, ubicación y descripción, orientación inicial, código y seguimiento. El objetivo es pasar de reportes dispersos a una gestión orientada y trazable, sin sustituir competencias institucionales. El prototipo utiliza una ubicación ficticia y estados simulados.

## Demostración

- [Prototipo interactivo](07-visualizaciones/prototipo.html): cargar un ejemplo, generar un código, consultar y simular estados.
- [Presentación del proyecto](08-comunicacion/presentacion.html): ocho diapositivas navegables.
- [Tablero de seguimiento](07-visualizaciones/dashboard.html): alcance documental e indicadores pendientes.

**Para abrir los HTML:** en GitHub abre cada archivo y utiliza Download raw file (o descarga el repositorio como ZIP desde Code y extrae su contenido). Abre el archivo local en el navegador. GitHub muestra el código; no es un sitio web desplegado. Conservar la estructura de carpetas para que funcionen los enlaces locales.

## Hipótesis y trazabilidad

| Hipótesis | Umbral propuesto | Experimento | Indicador |
|---|---|---|---|
| H-01: valor | ≥30% menos tiempo, sin menor finalización | [EXP-001](03-experimentos/EXP-001.md) | IND-01 |
| H-02: adopción inicial | ≥80% completa sin ayuda | [EXP-002](03-experimentos/EXP-002.md) | IND-02 |
| H-03: viabilidad | ≥90% clasificación y orientación correctas | [EXP-003](03-experimentos/EXP-003.md) | IND-03 |

**Todos los umbrales son criterios académicos propuestos, no resultados.** Los tres experimentos están diseñados y ninguno ejecutado. No hay entrevistas, líneas base operativas ni acuerdos institucionales. La demo no acredita la viabilidad de integración ni reducción de tiempos de reparación.

## Navegación

| Sección | Documentos principales |
|---|---|
| 01 Intención | [Problema](01-intencion/problema.md) · [Transformación](01-intencion/transformacion.md) · [Valor](01-intencion/propuesta-valor.md) · [Hipótesis](01-intencion/hipotesis.md) |
| 02 Sistema | [Actores](02-sistema/actores.md) · [Procesos](02-sistema/procesos.md) · [Dependencias](02-sistema/dependencias.md) · [Restricciones](02-sistema/restricciones.md) |
| 03 Experimentos | [Portafolio](03-experimentos/README.md) |
| 04 Evidencias | [Observaciones y fuentes](04-evidencias/observaciones.md) · [Entrevistas](04-evidencias/entrevistas.md) · [Resultados](04-evidencias/resultados.md) |
| 05 Seguimiento | [Indicadores](05-seguimiento/indicadores.md) · [Backlog](05-seguimiento/backlog.md) · [Aprendizaje](05-seguimiento/aprendizaje.md) · [Estado](05-seguimiento/estado-proyecto.md) |
| 06 Decisiones | [Decisiones](06-decisiones/registro-decisiones.md) · [Riesgos](06-decisiones/riesgos.md) · [Incertidumbres](06-decisiones/incertidumbres.md) · [Escenarios](06-decisiones/escenarios.md) |
| 07 Visualizaciones | [Actual](07-visualizaciones/flujo-actual.md) · [Propuesto](07-visualizaciones/flujo-propuesto.md) · [Actores](07-visualizaciones/mapa-actores.md) · [Sistema](07-visualizaciones/mapa-sistema.md) · [Evolución](07-visualizaciones/evolucion-proyecto.md) |
| 08 Comunicación | [Resumen](08-comunicacion/resumen-ejecutivo.md) · [Narrativa](08-comunicacion/narrativa-transformacion.md) · [Presentación](08-comunicacion/presentacion.html) · [Revisión crítica](08-comunicacion/retroalimentacion.md) |

## Aplicación de los cuatro temas

| Tema | Evidencia |
|---|---|
| Diseño innovador | Intención, valor, hipótesis falsables |
| Visualización | Flujos actual y propuesto, mapa sistémico y prototipo |
| Seguimiento y evaluación | Experimentos, indicadores, incertidumbres, decisiones |
| Comunicación | Resumen, narrativa y presentación; revisión crítica documentada |

## Cómo continuar

Validar canales y competencias mediante fuentes oficiales; ratificar criterios; ejecutar pruebas con datos ficticios y voluntarios autorizados; revisar resultados y decidir si procede un piloto institucional. Mantener privacidad, accesibilidad y alternativa no digital.

[AGENTS.md](AGENTS.md) explica la colaboración crítica con IA. [CHANGELOG.md](CHANGELOG.md) conserva la evolución. Verificar estructura y enlaces con `python3 scripts/verificar_consistencia.py`.

**Origen:** arquitectura académica de [CitaÁgil](https://github.com/Universidad-Cenfotec/cita-agil-innovacion). Los ejemplos médicos de la plantilla no son evidencia de InfraReporte; el historial Git preserva su origen.
