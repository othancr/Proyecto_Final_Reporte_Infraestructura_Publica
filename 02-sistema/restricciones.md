# Restricciones

> ⚠️ Proyecto ficticio con fines didácticos. Las referencias normativas se mencionan solo como **contexto general**; no constituyen asesoría legal ni describen la situación jurídica de una iniciativa real.

Las restricciones son condiciones que el proyecto no puede cambiar en el corto plazo y que delimitan el espacio de soluciones.

## Institucionales

| ID | Restricción | Implicación para el diseño |
|---|---|---|
| RES-01 | La agenda institucional y el expediente digital son sistemas centrales; un área de salud no puede modificarlos | Las soluciones deben operar **alrededor** de la agenda (exportaciones, registros paralelos), lo que genera doble registro ([R-03](../06-decisiones/riesgos.md#r-03)) |
| RES-02 | Las reglas de asignación de cupos son definidas por niveles superiores | La liberación sin penalización solo está autorizada para el piloto ([DEP-01](dependencias.md)) |
| RES-03 | Contratación de servicios externos sujeta a procesos de compra pública | El proveedor de mensajería es una prueba gratuita limitada ([DEP-03](dependencias.md)) |
| RES-04 | Jornada laboral del personal de REDES definida | El trabajo adicional se cubre con horas extra no sostenibles |

## Tecnológicas

| ID | Restricción | Implicación |
|---|---|---|
| RES-05 | No se puede desarrollar ni publicar software que se integre con sistemas institucionales sin aval de TI | Se descartó una app propia ([DEC-007](../06-decisiones/registro-decisiones.md#dec-007)) |
| RES-06 | Cobertura celular irregular en zonas rurales del área ficticia | Los mensajes pueden no llegar; se requiere canal alternativo |
| RES-07 | 13,6 % de los números registrados son inválidos | Ningún canal digital alcanza a toda la población ([EV-005](../04-evidencias/resultados.md#ev-005--contactabilidad)) |

## Legales y éticas

| ID | Restricción | Implicación |
|---|---|---|
| RES-08 | La normativa costarricense de protección de datos personales (Ley 8968) exige consentimiento informado y finalidad específica para el tratamiento de datos | Los mensajes no deben revelar información de salud; se requiere consentimiento para el canal ([R-09](../06-decisiones/riesgos.md#r-09), [R-10](../06-decisiones/riesgos.md#r-10)) |
| RES-09 | Principios de universalidad y equidad del seguro social | No se puede condicionar la atención a la respuesta digital; la reasignación no puede discriminar ([R-08](../06-decisiones/riesgos.md#r-08)) |
| RES-10 | Los experimentos con personas requieren protocolo y consentimiento | En el escenario simulado, los experimentos se consideran mejoras de servicio con aval de la Dirección; en un contexto real deberían pasar por revisión ética |

## Sociales

| ID | Restricción | Implicación |
|---|---|---|
| RES-11 | Brecha digital en personas adultas mayores | Canal de voz necesario ([H-08](../01-intencion/hipotesis.md#h-08)) |
| RES-12 | Dependencia del transporte público con horarios limitados | Recordar no resuelve la imposibilidad de llegar ([H-03](../01-intencion/hipotesis.md#h-03)) |
| RES-13 | Empleos informales sin permisos para citas médicas | La oferta diurna excluye ([ENT-06](../04-evidencias/entrevistas.md#ent-06)) |

## Oportunidades que surgen de las restricciones

- RES-07 → la verificación del teléfono en ventanilla es barata y no requiere tecnología ([DEC-008](../06-decisiones/registro-decisiones.md#dec-008)).
- RES-11 → las ATAP ([ACT-06](actores.md#act-06)) ya visitan hogares y podrían confirmar citas de personas adultas mayores. **No explorado.**
- RES-12, RES-13 → franjas vespertinas o agrupación de citas por comunidad ([DEC-010](../06-decisiones/registro-decisiones.md#dec-010)). **Sin evidencia.**
