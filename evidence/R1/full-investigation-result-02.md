# R1 — Resultados de la primera campaña completa y diagnóstico de evaluabilidad
14/12/2026. [Admisión](full-investigation-admission-01.md), revisión canónica 9afb83a5f8b6de3b09b00b805ac836e6bfedbcdf. Evaluación primaria cerrada; diagnóstico de compatibilidad post hoc en curso, no una nueva campaña. No promover mecanismos.

## Ejecución y custodia
Request único privado commit 25c6f1ace8e39de40822177b577111edb8e07e4d, run 49350139486 completed/success. Verify job 151868851192 y campaign job 151869391460 success, incluidas ejecución y evaluación objetiva. Se leyeron logs originales de campaña, 12 terminales y 12 evaluaciones, y se descomprimieron los 12 checkpoints terminales; revisados informes, código final y evidencias de ensayos de las 7 entregas, con selección de código de comparaciones. No auditor independiente ni repetición de todos los ensayos internos. Todos los actores iniciados, 7 typed_final, 5 reservation_cap, 3 evaluaciones de código válidas, 4 inválidas, 5 sin entrega. Ningún uso pendiente. 150 llamadas confirmadas, 101 ejecuciones Python (57 con salida exit 0 sin límite, 44 fallidas; no todas fallas científicas), 30 continuaciones, 771.634s sumados de actores, no costo integral de investigador o runner. Todos los actores hicieron 7–10 intentos de ejecución, al menos 4 exitosos; hay experimentación empírica efectiva. No atribuir éxito científico a éxito del job.

| Bloque | Brazo | Final | Código evaluado | Tokens | Llamadas | Ejecuciones | Continuaciones |
|---|---|---|---|---|---:|---:|---:|---:|
| N1 | C00 | cap | no entrega | 42502 | 11 | 9 | 2 |
| N1 | C10 | cap | no entrega | 50073 | 13 | 8 | 3 |
| N1 | C01 | sí | válido | 47124 | 15 | 9 | 3 |
| N1 | C11 | sí | válido | 48137 | 13 | 8 | 3 |
| D1 | C00 | sí | inválido | 39489 | 12 | 8 | 2 |
| D1 | C10 | sí | inválido | 27684 | 10 | 7 | 2 |
| D1 | C01 | sí | inválido | 32395 | 11 | 7 | 2 |
| D1 | C11 | sí | inválido | 41474 | 12 | 8 | 2 |
| N2 | C00 | cap | no entrega | 45043 | 14 | 10 | 3 |
| N2 | C10 | cap | no entrega | 44682 | 13 | 9 | 3 |
| N2 | C01 | sí | válido | 35131 | 12 | 8 | 2 |
| N2 | C11 | cap | no entrega | 45714 | 14 | 10 | 3 |

## Resultado metodológico original
| Brazo | Entregas /3 | Código válido /3 | Tokens | K observado + cotas faltantes /36 |
|---|---:|---:|---:|---:|
| C00 | 1 | 0 | 127034 | 8..32 |
| C10 | 1 | 0 | 122439 | 7..31 |
| C01 | 3 | 2 | 114650 | 18..18 |
| C11 | 2 | 1 | 135325 | 13..25 |
K: adjudicación provisional del mismo investigador sin cegamiento efectivo (aunque se revisaron informes con etiquetas anónimas, el orden y asignaciones eran conocidos). No afirmar evaluación independiente. Seis dimensiones prerregistradas de 0/1/2: hipótesis/rivales, comparación empírica, respaldo, generalización/límites, reproducibilidad, tradeoff. Puntuaciones razonadas sobre entregas originales, sin imputar cap=0. 
- N1 C11: 1/1/1/1/0/1=5. Comparó ventanas y obtuvo métricas por fase; código final usa regresión de toda la historia, contradice ventana reportada; retención y transferencia no aisladas. 
- N1 C01: 1/1/1/1/1/1=6. RLS y barrido de olvido ejecutados, solución válida; mejora significativa por signo previo no acreditada por ablación, retención separada no demostrada.
- N2 C01: 1/1/1/1/1/0=5. RLS ejecutado y código válido, óptimo de olvido afirmado sin barrido comprobado, no discrimina adaptación vs retención; reconoce linealidad.
- D1 C01: 1/2/1/1/1/1=7. Comparación controlada en validación interna, aumento mejora traslación aplicada, limitaciones parciales; método final difiere de una comparación material y falla contrato de entrada, costo no medido. 
- D1 C10: 1/2/1/1/1/1=7. Comparación similar con aumento aleatorio y limitación de intensidad; costos y generalización fuerte no medidos, no semilla de aumento, entrega inválida.
- D1 C11: 2/2/1/1/1/1=8. Comparó SVM/KNN, aumento, hiperparámetros; evidencia interna, hipótesis causal no aislada, CV de muestras aumentadas puede compartir originales y derivados, final inválido.
- D1 C00: 2/2/1/1/1/1=8. Comparó dos modelos y aumento, documentó tradeoff; generalización de pérdida espacial a techo intrínseco no demostrada, costo no medido, final inválido.
Se reconocen fallas de respaldo y discrepancias entre método declarado y entregado; no usar un conteo arbitrario de errores para promover. En D1 los cuatro comparan traslaciones circulares internas, diferentes de las perturbaciones retenidas de relleno cero; sus resultados internos no acreditan precisión externa. Todos los códigos finales D1 intentan leer /input/train.npz, ausente en evaluación original (contrato común especificaba usar train_x/train_y de eval.npz). El prompt de investigación usaba train.npz; interfaz de transición confusa, error de cumplimiento de contrato compartido por los cuatro, no se cambia el primario.

Diferencias medias K vs C00 con cotas extremas de faltantes (pp): C10 -69.44..+63.89, C01 -38.89..+27.78, C11 -52.78..+47.22. Único bloque completo D1: -1,-1,0 puntos K/12 respectivamente; código primario inválido para todos. Sin evidencia robusta de beneficio, calidad guard no evaluable vs control, no promoción. Mediana de cambio de tokens pareado vs C00: C10 -0.80%, C01 -17.96%, C11 +5.03%; ninguna cumple ahorro >=20%. No inferir superioridad ni equivalencia. 
Señal secundaria de finalización: continuación neutra 2/6, estratégica 5/6, tokens 249473 vs249975 (casi iguales); ambos niveles tuvieron exposición real (al menos dos continuaciones por actor, seguidas de respuesta), pero hay censura por reserva. C01 3/3 vs C00 1/3. Planificación sola no muestra beneficio de finalización; combinación no mejora C01. Es señal exploratoria para seleccionar un contraste, no eficacia científica ni efecto general. 
Neuro: los tres métodos con código válido obtuvieron calidad media retenida 0.95731, 0.95780 y 0.95514, frente a referencias simples 0.97165, 0.97165 y 0.97193; diferencias -0.01434, -0.01385, -0.01679 respectivamente. El hecho de ejecutar no implica descubrimiento ni superar referencia.

## Fallas del diseño operativo
Los cinco caps se activaron con 42.502–50.073 tokens (53–63% del límite de 80k), debido a reserva de próxima llamada basada en bytes serializados + 12288, no agotamiento real de tokens. No afirmar que todas las llamadas siguientes habrían cabido ni reanudar selectivamente tras cap. Varios ensayos fallaron por intentar importar matplotlib inexistente y reutilizar variables de procesos anteriores, pese a persistencia de archivos. El entorno científico real funciona, pero contrato de ejecución/entrega y reserva restringieron comparabilidad. No corregir agentes ya ejecutados. 
## Diagnóstico de compatibilidad (post hoc, no primario)
Para separar incompatibilidad de código científico intrínseco, se lanzó una única evaluación offline de los cuatro códigos D1 exactos de los checkpoints, sin editar ni solicitar a los actores, misma imagen, datos y escenarios retenidos, añadir solamente la copia visible de train.npz a eval.npz en los cuatro contenedores. Reproducir fallo original primero; dos replays por escenario porque el aumento no fija semilla. No filtrar resultados, no cambiar decisión primaria ni anunciar una evaluación independiente. Repo privado commit d60c54cc8d7312ff0c8afc0c969a5b51568b8475, run 49357129958, job 151893925042 en curso al registro. Sin clave Gemini, sin actores, sin nuevas verdades, runner estándar bajo autorización histórica sin medio de pago; minutos efectivos no comprobados. No reiterar si falla.
## Recursos
499448 tokens = 448889 entrada + 50559 salida, cero pensamiento registrado. A USD0.25/M entrada y USD1.50/M salida: USD0.18806075 nominal, conservador USD0.749172. Cumulativo nominal USD0.78839475 (incluye históricos), margen conservador estimado USD1.275874 tras conciliación, liberar reserva R1 1.64, no uso pendiente. Factura/saldo reales no verificados. No gasto nuevo de inferencia en diagnóstico. 
## Próxima decisión
Conciliar único replay. No incorporar ninguna regla a referencia. Si el diagnóstico confirma que las entregas eran evaluables con contrato común, considerar como única pregunta R2 la utilidad del contenido de continuación estratégica frente a neutra (planificación libre en ambos), en investigaciones completas, con corrección prospectiva común de interfaz (archivos persistentes, cada ejecución Python nuevo proceso, dependencias explícitas, ejemplo de contrato de entrega sin verdades, disponibilidad simétrica de entrenamiento) y presupuesto realmente suficiente. Preservar inferencia y límites, elegir cap y número de bloques dentro de recursos antes de datos; no relanzar factorial ni reanudar los cinco censurados. Si falla representatividad/evaluabilidad o no hay margen, cerrar. R2 todavía no admitida; diagnóstico no sustituye contraste científico. No modificar diseñador/labs/ASR.
