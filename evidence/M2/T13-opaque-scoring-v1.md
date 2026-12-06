# T13 — Puntuaciones opacas congeladas

06/12/2026. M2-T13-OPAQUE-SCORES-FROZEN-2026-12-06. Base canónica `55c643c21944c1335aa511a956a4c8bce5aaa717`. [Normalización congelada](T13-opaque-normalization-v1.md), [prerregistro](T11-preregistration-v1.md).

El evaluador con hash fijado releyó el compromiso de anotaciones y cotejó sus 18 paquetes con la referencia sellada. No leyó el mapa de tratamientos al puntuar. Los resultados opacos se congelaron y releyeron con SHA-256 `60bb79b84fd0196eab2e68835b538e816bf0fd532b27cc836c3140bdf9bf51af`. Las tres entregas truncadas quedan NA para K y P; la evidencia certificable observada permanece disponible.

| Métrica sin mapa | K | P |
|---|---:|---:|
| Dimensiones en 15 entregas completas | 135 | 135 |
| Puntos respaldados | 91 | 91 |
| Puntos acertados sin respaldo suficiente | 6 | 6 |
| Puntos incorrectos | 9 | 9 |
| Conjuntos exactos | 29 | 28 |
| Indeterminados en entrega disponible | 0 | 1 |

Se observaron diez oportunidades de cierre omitidas en 15 entregas voluntarias con clasificación determinada. Hubo un ensayo posterior a cobertura total, con justificación explícita de comprobación local. El diagnóstico estricto de sobrecontinuación es cero con esa justificación y uno en sensibilidad si se considera insuficiente. La puntuación no usa la suma de K y P. Cero nuevas llamadas de inferencia. Alcance de revisión del propio investigador con cálculo determinista y etiquetas ocultas durante esta etapa.

Siguiente paso: reconciliar las puntuaciones congeladas con el mapa y realizar el contraste primario emparejado.
