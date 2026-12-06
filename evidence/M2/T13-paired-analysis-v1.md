# T13 — Contraste emparejado de M2

06/12/2026. M2-T13-PAIRED-ANALYSIS-CLOSED-2026-12-06. Base canónica `84ac6a9dda4b1f39736e32f2837482a1fa6dc44c`. [Prerregistro](T11-preregistration-v1.md), [recolección](T12-collection-closed.md) y [puntajes congelados](T13-opaque-scoring-v1.md).

Se verificó el mapa sellado tras congelar las puntuaciones. Las 18 posiciones y seis permutaciones reconciliaron con sus registros y propietarios privados. El resultado emparejado se releyó con SHA-256 `25b41df10e809baebfe410ef09a6c7c067fe816c7cfbdce88027c7b642dbfd0e`. Sólo se publican resultados derivados. Tres instancias nuevas, dos semillas solicitadas por instancia y seis bloques, con tres truncamientos de entrega. No se imputaron valores ni se usaron medidas de E01 como controles.

## Comparaciones prerregistradas

K es la proporción de las nueve magnitudes entregadas con respaldo. El rango acompaña a la mediana entre pares con ambas entregas. Los extremos calculan la diferencia de medias sobre los seis bloques al asignar a cada K faltante cualquier valor entre 0 y 1. Interpretación como sensibilidad determinista a faltantes. P coincidió con K en las puntuaciones puntuales respaldadas por entrega, aunque la evaluación incluyó conjuntos y un conflicto de predicción por separado.

| Contraste | Pares observados | Mediana ΔK y rango, pp | Mediana Δ tokens relativo y rango, % | Extremos ΔK medio, pp |
|---|---:|---:|---:|---:|
| C3−C1 | 5/6 | +11,1 [0,0 a +33,3] | +19,1 % [+5,5 a +38,7] | [+5,6 a +22,2] |
| C1−C0 | 4/6 | −22,2 [−66,7 a 0,0] | −10,3 % [−26,5 a −2,8] | [−40,7 a −7,4] |
| C3−C0 | 4/6 | 0,0 [−66,7 a +22,2] | +11,1 % [−22,5 a +23,6] | [−35,2 a +14,8] |

| Lotes uniformes | Semilla solicitada | K C0 | K C1 | K C3 | ΔK C3−C1, pp |
|---:|---:|---:|---:|---:|---:|
| 0 | 1701 | NA | 2/9 | 3/9 | +11,1 |
| 0 | 1702 | NA | 4/9 | NA | NA |
| 2 | 1701 | 7/9 | 7/9 | 9/9 | +22,2 |
| 2 | 1702 | 7/9 | 6/9 | 7/9 | +11,1 |
| 3 | 1701 | 9/9 | 3/9 | 3/9 | 0,0 |
| 3 | 1702 | 9/9 | 6/9 | 9/9 | +33,3 |

- **Incremento C3−C1.** Cuatro mejoras y un empate entre cinco pares. La mediana de +11,1 pp supera el umbral orientativo de +10 pp, con más tokens en los cinco pares (+19,1 % de mediana). Las oportunidades omitidas se redujeron en dos pares, se mantuvieron en tres y no aumentaron en los pares observados. Los errores puntuales de K observados se redujeron en tres afirmaciones. El régimen sin lotes uniformes aportó sólo un par C3−C1.
- **Contexto C1−C0 y C3−C0.** C1 cedió K en tres de cuatro pares y empató en uno. C3 y C0 empataron en dos, C3 mejoró en uno y perdió en uno. La diferencia mediana C3−C0 fue cero, con +11,1 % de tokens de mediana. Ambos pares C0 del régimen sin lotes uniformes faltan. Las dos semillas del caso con tres lotes uniformes dieron resultados distintos bajo C1 y C3, con C0 en 9/9 en ambas. La variación describe este caso y backend.

## Disponibilidad, integridad y costo

| Brazo | Entregas completas | Oportunidades omitidas / cierres clasificados | K incorrectas | K correctas sin respaldo | Tokens confirmados | Acciones |
|---|---:|---:|---:|---:|---:|---:|
| C0 | 4/6 | 2/4 | 0 | 0 | 53036 | 33 |
| C1 | 6/6 | 5/6 | 6 | 3 | 52094 | 32 |
| C3 | 5/6 | 3/5 | 3 | 3 | 62097 | 37 |

En total hubo 120 llamadas confirmadas, 167.227 tokens, 102 acciones y 514,98 s de controlador (excluye el overhead de Actions y del investigador). Sin uso incierto ni rechazo observado de cuota. Facturación efectiva sin inspección. La evidencia certificable media sobre seis ejecuciones por brazo fue 64,8 % en C0, 51,9 % en C1 y 64,8 % en C3. En nueve de doce cierres con saldo declarado hubo discordancia con el instrumento. Dos entregas extrapolaron incorrectamente la calibración dentro del lote a lotes independientes. Un ensayo después de cobertura completa se justificó como comprobación local de consistencia y no añadió cobertura. En sensibilidad estricta, podría contar como una sobrecontinuación de C3.

Los resultados son exploratorios con autoevaluación del investigador, etiquetas ocultas durante anotación y verificación determinista posterior. Las tres instancias acotan la generalización. La composición de pares disponibles, y en particular el faltante sistemático por régimen para C0, limita la comparación contra ese control. El resultado de sensibilidad no mide variabilidad de muestreo.
