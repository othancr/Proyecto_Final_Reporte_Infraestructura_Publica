# Retroalimentación recibida

> ⚠️ Retroalimentación **ficticia** con fines didácticos.

Registro de comentarios recibidos al comunicar el proyecto y de **qué hicimos con ellos**. Un comentario no atendido también se registra, con su razón.

| ID | Semana | Fuente | Comentario | Respuesta del equipo | Estado |
|---|---|---|---|---|---|
| RET-01 | S5 | Dirección ([ENT-04](../04-evidencias/entrevistas.md#ent-04)) | "Me interesan los cupos recuperados, no los mensajes enviados" | Se creó IND-V2 y se priorizó el indicador de cupos perdidos (IND-V1) | Atendido |
| RET-02 | S5 | Contraloría de Servicios | "Las quejas son por cambios de cita no avisados" | Se incorporó la causa "comunicación" en la codificación de EXP-002 | Atendido |
| RET-03 | S6 | Persona del equipo | "Esperemos a cerrar EXP-002 antes de pivotear" | No se atendió por calendario; registrado en DEC-006 como decisión discutible | No atendido (con razón) |
| RET-04 | S7 | Profesional de medicina ([ACT-05](../02-sistema/actores.md#act-05)) | "La lista de espera debe tener criterios clínicos, no solo orden de llegada" | BL-015 en curso | En curso |
| RET-05 | S7 | Revisión interna | "El mensaje mostraba la especialidad en pantalla" | Se retiró la especialidad (OBS-07); falta registrar formalmente (BL-016) | Parcial |
| RET-06 | S8 | Docente del curso (simulado) | "El resumen ejecutivo suena más exitoso que la evidencia" | Se añadió la sección "Lo que no recomendamos todavía" | Atendido |
| RET-07 | S8 | Funcionaria de REDES ([ENT-01](../04-evidencias/entrevistas.md#ent-01)) | "Con el Centro no doy abasto" | Se incluyó medición de carga en EXP-004 | En curso |
| RET-08 | S8 | Revisión de pares (estudiantes) | "No hay ninguna persona cuidadora entrevistada, aunque ENT-11 lo sugiere" | BL-018 creado | Pendiente |

## Patrones en la retroalimentación

1. La retroalimentación institucional se concentra en **valor** (cupos) y **riesgo** (privacidad).
2. La retroalimentación del personal se concentra en **carga**.
3. Nadie ha dado retroalimentación desde la perspectiva de **TI** porque no se le ha comunicado el proyecto.

## Cómo registrar nueva retroalimentación

Abre un Issue con la etiqueta `retroalimentacion` o agrega una fila a esta tabla en un Pull Request, indicando qué archivo o decisión se ve afectado.
