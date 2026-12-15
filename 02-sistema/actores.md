# Actores del sistema

> ⚠️ Proyecto ficticio con fines didácticos. Los actores describen **roles genéricos**; no se identifica a ninguna persona real.

El problema de las citas no pertenece a un solo actor. Cada actor tiene intereses, poder de decisión y restricciones distintas. La columna **Involucrado** indica si el actor ha participado activamente en el rediseño (base del indicador [IND-T3](../05-seguimiento/indicadores.md#ind-t3) = 9 en la semana 8).

## Inventario

| ID | Actor | Interés principal | Influencia | Afectación | Involucrado (semana) |
|---|---|---|---|---|---|
| <a id="act-01"></a>ACT-01 | Personas pacientes | Recibir atención oportuna con certeza | Baja | Alta | Sí (S3) — entrevistas y EXP-003 |
| <a id="act-02"></a>ACT-02 | Personas adultas mayores (65+) | Comunicación accesible, preferentemente por voz | Baja | Alta | Sí (S7) — [ENT-08](../04-evidencias/entrevistas.md#ent-08) |
| <a id="act-03"></a>ACT-03 | Personas cuidadoras y familiares | Coordinar citas de terceros | Baja | Media | **No** — vacío identificado |
| <a id="act-04"></a>ACT-04 | Personal de REDES (Registros y Estadísticas de Salud) / ventanilla | Agenda ordenada y carga manejable | Media | Alta | Sí (S1) |
| <a id="act-05"></a>ACT-05 | Profesionales de medicina y odontología | Agenda completa, menos tiempo ocioso | Media | Media | Sí (S2) |
| <a id="act-06"></a>ACT-06 | ATAP (Asistentes Técnicos de Atención Primaria) | Seguimiento comunitario | Media | Media | Sí (S4) |
| <a id="act-07"></a>ACT-07 | Dirección del Área de Salud (ficticia) | Productividad, cumplimiento normativo | **Alta** | Media | Sí (S1) |
| <a id="act-08"></a>ACT-08 | Contraloría de Servicios | Derechos de las personas usuarias, quejas | Media | Baja | Sí (S5) |
| <a id="act-09"></a>ACT-09 | Equipo regional de Tecnologías de Información | Seguridad e integración de sistemas | **Alta** | Baja | **No** — riesgo [R-03](../06-decisiones/riesgos.md#r-03) |
| <a id="act-10"></a>ACT-10 | Personas en lista de espera | Obtener cupo lo antes posible | Baja | Alta | Sí (S6) — EXP-003 |
| <a id="act-11"></a>ACT-11 | Empleadores | Minimizar ausencias laborales | Media | Baja | **No** — vacío relacionado con [P-15](../05-seguimiento/backlog.md#preguntas) |
| <a id="act-12"></a>ACT-12 | Transporte público y municipalidad | Rutas y horarios | Media | Baja | **No** |
| <a id="act-13"></a>ACT-13 | Equipo del proyecto CitaÁgil | Aprender y transformar el sistema | Media | Baja | Sí (S1) |

Involucrados acumulados por semana: S1 = 3 (ACT-04, ACT-07, ACT-13) · S2 = 4 · S3 = 5 · S4 = 6 · S5 = 7 · S6 = 8 · S7 = 9 · S8 = 9.

## Relaciones clave

| Relación | Tipo | Observación |
|---|---|---|
| ACT-01 ↔ ACT-04 | Información (cita, contacto) | Canal principal; unidireccional antes del proyecto |
| ACT-04 → ACT-10 | Reasignación | Nueva relación creada por EXP-003 |
| ACT-07 → ACT-04 | Autoridad (reglas de agenda) | Cualquier cambio de regla requiere a ACT-07 |
| ACT-09 → canales digitales | Permiso / veto | No ha sido consultado; posible bloqueo |
| ACT-11 → ACT-01 | Restricción (permisos laborales) | Causa de 20,0 % de ausencias ([EV-004](../04-evidencias/resultados.md#ev-004--causas-de-ausencia)) |
| ACT-12 → ACT-01 | Restricción (acceso físico) | Causa de 21,7 % de ausencias |
| ACT-03 ↔ ACT-02 | Mediación | Muchos adultos mayores dependen de terceros ([ENT-11](../04-evidencias/entrevistas.md#ent-11)) |
| ACT-08 → ACT-07 | Retroalimentación (quejas) | Fuente de datos no aprovechada |

Visualización: [mapa-actores.md](../07-visualizaciones/mapa-actores.md).

## Vacíos y preguntas para estudiantes

1. ¿Por qué el equipo de TI (ACT-09), con poder de veto, no ha sido involucrado? ¿Qué riesgo implica llegar a la fase de escalamiento sin su participación?
2. Las personas cuidadoras (ACT-03) median la comunicación con muchas personas adultas mayores, pero el sistema solo registra un teléfono por paciente.
3. Empleadores (ACT-11) y transporte (ACT-12) explican más del 40 % de las ausencias de quienes respondieron, pero están fuera del alcance de la Dirección. ¿Puede un proyecto de innovación modificar relaciones que no controla?
