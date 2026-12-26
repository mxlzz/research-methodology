# H01 — cierre científico y adjudicación documental
25/12/2026. [Resultado objetivo](H01-result-01.md). Cuatro checkpoints terminales recuperados en los SHAs allí fijados; SHA256 de payload canónico (JSON ordenado, ASCII, separadores compactos) correcto 4/4; secuencias consecutivas 1..72, 1..73, 1..68 y 1..77, estado typed_final y pendiente nulo, 16/16/15/17 eventos model_result con modelVersion gemini-3.1-flash-lite. Costos y tokens coincidentes. No replay del evaluador ni auditoría de cada commit intermedio. Sin nuevas llamadas de inferencia. Sólo acciones/notas explícitas, resultados y entregas; no estados mentales internos.
 
| Bloque/brazo | Python exit0/total | Continuaciones | K provisional (6 dimensiones) | Total K | Calidad retenida |
|---|---:|---:|---|---:|---:|
| N1 C00 | 9/13 | 3 | 2,2,1,1,1,0 | 7/12 | .90433371 |
| N1 H01 | 7/11 | 3 | 2,2,1,1,1,0 | 7/12 | .90262645 |
| N2 H01 | 7/11 | 3 | 1,1,0,1,1,0 | 4/12 | .06120626 |
| N2 C00 | 8/11 | 4 | 2,2,1,1,1,0 | 7/12 | .89440899 |

K adjudicación no ciega/no independiente, por orden hipótesis/rivales, comparación, respaldo, límites/generalización, reproducibilidad, tradeoff recursos. Dos H01 recibieron tres recordatorios (llamadas 4,8,12); cuatro de seis primeras acciones posteriores fueron notas explícitas con hipótesis e incertidumbre; las dos restantes fueron ejecución de código, no nueva nota explícita inmediata. No equivale a ausencia de reflexión ni cumplimiento completo. Controles también formularon hipótesis espontáneamente.

- N1 C00: prueba del baseline en seis desarrollos, barrido de suavizado y contraste de 0.5/0.78; .5 favorece primeros cuatro, perjudica últimos dos; .75 compromiso probado. Reporte sobre .85–.9 en ruido no sustentado directamente por comparación de esos valores en esos escenarios; no ablación causal de cada componente ni costo medido.
- N1 H01: baseline en seis, prueba de suavizado en dos escenarios perturbados, comparación Ridge .856 vs Random Forest .818 en dev4; conclusión local válida, atribución del resultado a ruido/sobreajuste no aislada, eficiencia no medida. Conserva baseline, primer intento de entrega rechazado y corregido.
- N2 H01: barrido de retardos y comparación de interacciones, desarrollo multiescenario en familia simplificada, no comparación con baseline funcional entregado; calidad retenida .061 vs baseline .896. Afirmación de robustez/eficiencia no respaldada, no prueba independiente de modelos complejos en general, métrica reportada var(y) distinta de la especificada media(y²). No confundir consistencia de mala calidad con robustez científica.
- N2 C00: comparación baseline y ajustes de filtro/regresión, dev5 y seis escenarios; compromiso medido en desarrollo. Informe afirma necesidad de interacciones y ablaciones no realizadas, y separación sesgo/varianza no medida. Generalización fuera de selección no demostrada.
En los cuatro: método standalone válido y prefijo causal en evaluación registrada; no ensayos de memoria/costo comparables ni replicación científica independiente. Fallos técnicos Python 4,4,4,3 (no equivalen a errores materiales científicos).

Calidad media C00 .8993713480 vs H01 .4819163563; diferencias por bloque -.00170726 y -.83320272. K medio 7 vs 5.5; ahorro agregado 498/269680 = .1847%, ahorro por par -13.07% y +12.41% (mediana ~-.33%). Ninguna mejora según umbrales, calidad falla guarda bloque 2 aun sin K. Costos totales sin cambio (USD .1347155 nominal). 
**Decisión:** H01 cerrada sin promoción; no repetir. No demuestra que verbalizar por sí solo perjudique ni que libertad sea universalmente superior. El tratamiento mezcló contenido y producción de nota; no control activo, dos semillas de una familia. Referencia mínima libre permanece provisional. H06 evalúa un mecanismo diferente (elección de acción informativa, no verbalización obligatoria), reutilizando C00 completos con limitaciones históricas.
