# Procesos

> ⚠️ Proyecto ficticio con fines didácticos. Los procesos describen un funcionamiento **plausible y simplificado**, no los procedimientos oficiales de la CCSS.

## PRO-01 · Proceso actual de gestión de citas (antes del proyecto)

1. La persona solicita la cita (ventanilla presencial, teléfono o canal digital institucional).
2. REDES asigna fecha y hora según disponibilidad de agenda.
3. Se entrega comprobante (papel o mensaje en el canal digital, si la persona lo usa).
4. **No existe contacto posterior** hasta el día de la cita.
5. El día de la cita: la persona asiste → atención; o no asiste → el cupo se pierde.
6. Al final del día se registra la ausencia. No hay análisis de causas.

**Puntos de falla identificados**

| ID | Punto de falla | Evidencia |
|---|---|---|
| PF-01 | Paso 4: silencio de días o semanas entre asignación y cita | [ENT-09](../04-evidencias/entrevistas.md#ent-09) |
| PF-02 | Paso 5: la ausencia se conoce cuando ya no es posible reasignar | [OBS-04](../04-evidencias/observaciones.md#obs-04--cupos-vacíos-visibles-al-mediodía) |
| PF-03 | Paso 3: el teléfono registrado no se verifica | [EV-005](../04-evidencias/resultados.md#ev-005--contactabilidad) |
| PF-04 | Paso 6: la causa de ausencia nunca se registra | [EV-004](../04-evidencias/resultados.md#ev-004--causas-de-ausencia) se obtuvo solo mediante EXP-002 |
| PF-05 | Existe una lista de espera informal en papel | [OBS-03](../04-evidencias/observaciones.md#obs-03--lista-de-espera-paralela-en-papel) |

Diagrama: [flujo-actual.md](../07-visualizaciones/flujo-actual.md).

## PRO-02 · Proceso probado en EXP-001 (semanas 3–5)

Igual a PRO-01 más el envío de SMS 72 h y 24 h antes de la cita al grupo de intervención. La comunicación sigue siendo unidireccional: el mensaje decía "No responda a este mensaje".

## PRO-03 · Proceso propuesto en EXP-003 (semanas 6–8, EBAIS Norte)

1. Asignación de cita (igual a PRO-01) **+ verificación del teléfono** (añadido en la semana 7 por [DEC-008](../06-decisiones/registro-decisiones.md#dec-008)).
2. **T − 72 h:** mensaje por SMS y WhatsApp: "Responda 1 para confirmar, 2 para liberar su cita sin perder su lugar en la atención".
3. Si **confirma** → recordatorio a T − 24 h.
4. Si **libera** → REDES ofrece el cupo a la primera persona de la lista de espera digitalizada (máximo 3 intentos, ventana de 4 h por intento). La persona que liberó recibe opción de reprogramación prioritaria.
5. Si **no responde** → recordatorio a T − 24 h (sin llamada; la llamada a no respondientes es una mejora propuesta, ver [H-09](../01-intencion/hipotesis.md#h-09)).
6. Día de la cita: atención; registro de asistencia y, si se reasignó, de la asistencia de la persona reasignada.

**Reglas nuevas que el proceso requiere** (ninguna está formalizada todavía):

- Liberar una cita no implica penalización.
- La lista de espera se ordena por fecha de solicitud y prioridad clínica definida por medicina general.
- El personal puede contactar a personas en espera por teléfono para ofrecer cupos.

Diagrama: [flujo-propuesto.md](../07-visualizaciones/flujo-propuesto.md).

## Bucles de retroalimentación del sistema

El problema no es lineal. Se identifican tres bucles (ver [mapa-sistema.md](../07-visualizaciones/mapa-sistema.md)):

- **B1 — Bucle de desconfianza (refuerzo, negativo):** cupos perdidos → mayor tiempo de espera → personas solicitan citas "por si acaso" → más citas que no se usan → más cupos perdidos.
- **B2 — Bucle de información (equilibrio, positivo):** confirmación anticipada → ausencias conocidas antes → reasignación → menos cupos perdidos → menor espera → mayor confianza para liberar.
- **B3 — Bucle de carga (equilibrio, limitante):** más reasignaciones → más carga para REDES → menor capacidad de contactar a la lista de espera → menos reasignaciones. Es el principal límite al escalamiento ([INC-01](../06-decisiones/incertidumbres.md#inc-01)).

**Nota:** el bucle B1 es una **hipótesis de sistema** no verificada; se apoya en testimonios ([ENT-02](../04-evidencias/entrevistas.md#ent-02)) pero no en datos.
