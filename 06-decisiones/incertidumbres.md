# Incertidumbres

> ⚠️ Proyecto ficticio con fines didácticos.

Una incertidumbre es algo que **no sabemos** y que afecta decisiones importantes. A diferencia de un riesgo (evento posible con consecuencias), una incertidumbre se **reduce aprendiendo**. Cada incertidumbre indica qué evidencia la reduciría.

**Nivel** (combinación de cuánto ignoramos y cuánto importa para decidir): alto · medio · bajo.

## Resumen

| ID | Incertidumbre | Nivel S5 | Nivel S8 | Bloquea | Experimento que la reduce |
|---|---|---|---|---|---|
| INC-01 | Escalabilidad de la reasignación | medio | **alto** | Escalamiento | EXP-004 |
| INC-02 | Cómo llegar a personas de 65+ | alto | **alto** | Equidad | EXP-005 |
| INC-03 | Transferibilidad a otros EBAIS | alto | medio | Escalamiento | EXP-004 |
| INC-04 | Por qué no responde casi una cuarta parte | — | **alto** | Diseño del mensaje | EXP-007, entrevistas |
| INC-05 | Efecto de liberar cupos en la confianza | medio | medio | Sostenibilidad | BL-017 |
| INC-06 | Efecto de cambios en la oferta horaria | — | **alto** | Barreras estructurales | EXP-006 |
| INC-07 | Costo y sostenibilidad financiera | medio | medio | Decisión de la Dirección | BL-013 |
| INC-08 | Calidad real de los datos de contacto | alto | bajo | Toda solución digital | Indicador de DEC-008 |

Nivel de incertidumbre global (promedio con alto = 3, medio = 2, bajo = 1): **S5 = 2,50** (6 incertidumbres identificadas) → **S8 = 2,38** (8 identificadas). El promedio bajó poco, pero el número de incertidumbres aumentó: aprender más **reveló** incertidumbres nuevas (INC-04, INC-06). Es una señal sana, no un fracaso.

---

### INC-01

- **Qué no sabemos:** si la capacidad de REDES para reasignar cupos se mantiene con el doble de volumen.
- **Por qué importa:** el valor del sistema depende de reasignar, no solo de liberar ([EV-013](../04-evidencias/resultados.md#ev-013--ausencia-sin-aviso-y-cupos-perdidos)).
- **Qué la reduciría:** EXP-004 con medición de carga en un EBAIS de mayor volumen.
- **Relacionada con:** H-07, R-05, bucle B3.

### INC-02

- **Qué no sabemos:** si una llamada (humana o automatizada) aumenta la respuesta de personas de 65+, y a qué costo.
- **Por qué importa:** 21,7 % de quienes respondieron EXP-002 tienen 65+; riesgo de exclusión (R-07).
- **Qué la reduciría:** EXP-005.

### INC-03

- **Qué no sabemos:** si los resultados del EBAIS Norte (menor ausencia de base, 20,0 %) se replican en otros contextos.
- **Bajó de alto a medio** porque EXP-001 mostró efectos similares en dos EBAIS.

### INC-04

- **Qué no sabemos:** por qué el 23,3 % no responde la confirmación. Posibilidades: no recibe el mensaje, no lo entiende, no confía, número de otra persona, no le interesa.
- **Por qué importa:** es el grupo con mayor ausencia (26,8 %).
- **Qué la reduciría:** llamadas a una muestra de no respondientes; EXP-007.

### INC-05

- **Qué no sabemos:** si las personas que liberaron su cupo consiguieron nueva cita y si confían en el sistema.
- **Qué la reduciría:** BL-017 (entrevistas).

### INC-06

- **Qué no sabemos:** si cambiar la oferta (horario vespertino, agrupación por comunidad, atención remota) reduce las ausencias por barreras estructurales.
- **Por qué importa:** transporte y horario explican 41,7 % de las causas declaradas.
- **Qué la reduciría:** EXP-006 (requiere aprobación, DEC-010).

### INC-07

- **Qué no sabemos:** el costo de un cupo perdido y el costo de operar el sistema a escala.
- **Qué la reduciría:** BL-013.

### INC-08

- **Qué no sabemos:** cuántos números siguen siendo inválidos tras DEC-008.
- **Bajó a bajo** porque ya se conoce la magnitud (13,6 %) y existe una acción en curso, aunque sin indicador.
