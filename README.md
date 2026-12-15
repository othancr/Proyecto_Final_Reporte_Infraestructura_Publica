# InfraReporte 2.1 — Participación ciudadana y gestión de servicios públicos

**Realizado por Jonathan Alvarado. Desarrollo este proyecto de manera individual.**  
**Curso:** Innovación y Gestión de Proyectos · Universidad CENFOTEC  
**Contexto:** Costa Rica · **Estado:** propuesta académica y prototipo demostrativo 2.1

> **No es un servicio oficial.** No recibe reportes reales, no consulta GPS ni envía información a instituciones. No usar para emergencias ni introducir datos personales.

## ¿Qué quiero transformar?

En mi proyecto planteo que puede resultar difícil identificar el canal para reportar incidencias, presentar denuncias no urgentes, solicitar mejoras y consultar su estado. La magnitud y las causas deben validarse: no afirmo que no existan canales oficiales.

Propongo una plataforma digital unificada con diez categorías, 49 subcategorías y tres tipos de solicitud: incidencias, denuncias y propuestas ciudadanas. Mi objetivo es fortalecer la participación, la transparencia y una gestión progresivamente preventiva, sin sustituir competencias institucionales.

## Alcance 2.1

| Nivel | Demostración | Futuro condicionado |
|---|---|---|
| Reportar | Catálogo, ubicación ficticia y código | GPS con permiso y foto opcional |
| Gestionar | Prioridad por reglas, mapa, coincidencias y estados simulados | Integración, responsables y estados en tiempo real |
| Prevenir | Estadísticas ficticias de sesión | Reputación responsable, análisis predictivo y planificación preventiva |

La prioridad es orientativa; el mapa y estadísticas colectivas excluyen por defecto denuncias y subcategorías no autorizadas, aunque se cambie el tipo. El filtro no analiza texto libre ni certifica privacidad de producción. No se registran peligros inmediatos. Consultar [catálogo](01-intencion/catalogo-reportes.md), [reglas de prioridad](02-sistema/priorizacion.md) y [hoja de ruta](05-seguimiento/hoja-de-ruta.md).

## Demostración

- [Prototipo interactivo](07-visualizaciones/prototipo.html): cargar un ejemplo, elegir subcategoría, revisar prioridad y coincidencias, generar código, consultar, simular estados y explorar mapa y estadísticas.
- [Presentación del proyecto](08-comunicacion/presentacion.html): ocho diapositivas navegables.
- [Tablero de seguimiento](07-visualizaciones/dashboard.html): alcance documental e indicadores pendientes.

**Para abrir los HTML:** en GitHub abre cada archivo y utiliza Download raw file (o descarga el repositorio como ZIP desde Code y extrae su contenido). Abre el archivo local en el navegador. GitHub muestra el código; no es un sitio web desplegado. Conservar la estructura de carpetas para que funcionen los enlaces locales.

## Hipótesis y trazabilidad

| Hipótesis | Umbral propuesto | Experimento | Indicador |
|---|---|---|---|
| H-01: valor | ≥30% menos tiempo; tolerancia 0 puntos porcentuales de caída observada en finalización | [EXP-001](03-experimentos/EXP-001.md) | IND-01 |
| H-02: usabilidad inicial | ≥80% completa sin ayuda | [EXP-002](03-experimentos/EXP-002.md) | IND-02 |
| H-03: exactitud de clasificación y orientación | ≥90% clasificación y orientación correctas | [EXP-003](03-experimentos/EXP-003.md) | IND-03 |

**Todos los umbrales son criterios académicos propuestos, no resultados.** Los tres experimentos están diseñados y ninguno ejecutado. No hay entrevistas, líneas base operativas ni acuerdos institucionales. La demo no acredita la viabilidad de integración ni reducción de tiempos de reparación. Las tres hipótesis evalúan interfaz y orientación; IND-06 es un indicador institucional propuesto sin hipótesis formal. La prevención carece todavía de hipótesis e indicador específico. El problema y los beneficios no están validados. La revisión 2.1 precisa estas limitaciones y conserva el cierre histórico de 2.0.

## Navegación

| Sección | Documentos principales |
|---|---|
| 01 Intención | [Problema](01-intencion/problema.md) · [Transformación](01-intencion/transformacion.md) · [Valor](01-intencion/propuesta-valor.md) · [Hipótesis](01-intencion/hipotesis.md) · [Catálogo](01-intencion/catalogo-reportes.md) |
| 02 Sistema | [Actores](02-sistema/actores.md) · [Procesos](02-sistema/procesos.md) · [Dependencias](02-sistema/dependencias.md) · [Restricciones](02-sistema/restricciones.md) · [Priorización](02-sistema/priorizacion.md) |
| 03 Experimentos | [Portafolio](03-experimentos/README.md) |
| 04 Evidencias | [Observaciones y fuentes](04-evidencias/observaciones.md) · [Entrevistas](04-evidencias/entrevistas.md) · [Resultados](04-evidencias/resultados.md) |
| 05 Seguimiento | [Indicadores](05-seguimiento/indicadores.md) · [Backlog](05-seguimiento/backlog.md) · [Aprendizaje](05-seguimiento/aprendizaje.md) · [Estado](05-seguimiento/estado-proyecto.md) · [Hoja de ruta](05-seguimiento/hoja-de-ruta.md) |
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

Priorizar BL-13 y BL-04: investigar si encontrar el canal es el cuello de botella y validar canales y competencias con fuentes oficiales. Luego ratificar criterios, ejecutar pruebas con datos ficticios y voluntarios autorizados y decidir si conviene reutilizar o integrar canales, reformular o considerar un piloto institucional. Mantener privacidad, accesibilidad y alternativa no digital.

[AGENTS.md](AGENTS.md) explica la colaboración crítica con IA. [CHANGELOG.md](CHANGELOG.md) conserva la evolución. Verificar estructura y enlaces con `python3 scripts/verificar_consistencia.py` y regresión de visibilidad con `node scripts/pruebas_visibilidad.cjs`.

**Origen:** arquitectura académica de [CitaÁgil](https://github.com/Universidad-Cenfotec/cita-agil-innovacion). Los ejemplos médicos de la plantilla no son evidencia de InfraReporte; el historial Git preserva su origen.
