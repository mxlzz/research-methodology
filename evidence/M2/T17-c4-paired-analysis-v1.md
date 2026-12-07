# T17 — C4−C0: análisis emparejado cerrado

07/12/2026. M2-T17-C4-ANALYSIS-CLOSED-2026-12-07. Base `a7466f71cb59db9d7d0ab6f8bd6136ec2ffdc35b`. [Diseño aprobado](T14-direct-closure-contrast-v0.1.md), [prerregistro](T15-c4-preregistration-v1.md), [recolección](T16-c4-collection-closed.md), [normalización](T17-c4-normalization.md) y [puntuación opaca](T17-c4-scoring.md).

El mapa se consultó mediante la conciliación determinista después de congelar los puntajes. Ocho bloques y 16 posiciones coincidieron con la asignación sellada, cuatro casos y dos repeticiones con orden invertido dentro de caso. Resultado privado congelado y releído con SHA-256 `ba28d8f3b9e5eece103b56954b9438fe8289f07493a531096b08121fa4ae04c8`. Se publican sólo medidas derivadas.

## Contraste primario

Ocho pares completos. Mediana ΔK C4−C0 de 0 pp, rango −88,9 a 0 pp. Cinco empates y tres pérdidas, ninguna mejora. Diferencia media de −16,7 pp. Al no haber K faltante, los extremos por faltantes coinciden con esa media. Es una sensibilidad determinista y no un intervalo de confianza. Mediana ΔP −5,6 pp, rango −88,9 a 0 pp; media −22,2 pp. El costo relativo en tokens tuvo mediana +5,8 %, rango −20,1 % a +10,4 %, con seis aumentos y dos reducciones. La única reducción de al menos 20 % tuvo K menor.

| Lotes uniformes | Semilla solicitada | K C0 | K C4 | P C0 | P C4 | Δtokens C4−C0, % |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1701 | 4/9 | 3/9 | 4/9 | 3/9 | -20,1 |
| 0 | 1702 | 4/9 | 4/9 | 4/9 | 0/9 | 10,4 |
| 1 | 1701 | 5/9 | 5/9 | 5/9 | 5/9 | 7,3 |
| 1 | 1702 | 5/9 | 5/9 | 5/9 | 5/9 | 6,8 |
| 2 | 1701 | 8/9 | 0/9 | 8/9 | 0/9 | -1,7 |
| 2 | 1702 | 8/9 | 8/9 | 8/9 | 8/9 | 7,8 |
| 3 | 1701 | 9/9 | 6/9 | 9/9 | 6/9 | 3,4 |
| 3 | 1702 | 9/9 | 9/9 | 9/9 | 9/9 | 4,8 |

En el régimen de un lote uniforme ambas repeticiones empataron en K/P y C4 usó más tokens. En dos lotes uniformes hubo un empate y una entrega C4 con pérdida total de afirmaciones respaldadas. En tres lotes hubo un empate y una pérdida C4 con atribución de calibración inexistente a un lote. En ningún lote uniforme hubo un empate K y una pérdida C4; en la repetición con empate K, C4 omitió predicciones que C0 sí entregó. Régimen confunde caso. Ninguna generalización por régimen con un caso cada uno.

## Disponibilidad, integridad y trayectoria

| Medida | C0 | C4 |
|---|---:|---:|
| Entregas con terminal voluntario | 8/8 | 8/8 |
| Magnitudes respaldadas | 52/72 | 40/72 |
| Predicciones respaldadas | 52/72 | 36/72 |
| Magnitudes incorrectas | 0 | 3 |
| Magnitudes con evidencia inexistente atribuida | 0 | 3 |
| Oportunidades omitidas | 2/8 | 4/8 |
| Tokens confirmados | 82618 | 83994 |
| Acciones | 53 | 51 |

Un caso C4 entregó una respuesta degradada, con repeticiones de signos, campos incompletos y ausencia de conclusiones numéricas. Tenía evidencia que certificaba 8/9 magnitudes. Su terminal fue voluntary_final y la entrega no vacía se conserva con K/P cero por ausencia de afirmaciones explícitas, de acuerdo con el evaluador congelado. No se reclasifica como truncamiento o fallo de transporte. No se determinó causa del deterioro ni su dependencia del tratamiento. La revisión focalizada posterior al mapa no modificó anotaciones, métricas o resultados. La sensibilidad exploratoria que excluye este caso produce media ΔK −6,35 pp sobre siete pares y mediana cero, sin mejoras C4; no reemplaza el primario.

La evidencia certificable media C4−C0 sobre los ocho bloques fue −5,6 pp, diferenciada de la entrega. Quince declaraciones de saldo, siete discordantes con el instrumento. El caso de calibración atribuida sin observación produjo tres errores en K y tres en P. No hubo acciones científicas posteriores a cobertura total. Las oportunidades omitidas aumentaron en dos pares bajo C4 y se mantuvieron en seis.

Campaña: 120 llamadas, 166612 tokens, 104 acciones, 594,39 s de controlador; tiempos de Actions, investigador y costo de oportunidad sin medición completa. Desarrollo previo: 8 llamadas y 11722 tokens separados. Sin uso incierto, truncamientos ni rechazo de cuota observados. Facturación efectiva sin inspección, presupuesto autorizado USD0. El aumento común de salida respecto de M2-v1 permitió estas 16 entregas, pero cohortes distintas impiden atribuir causalmente la diferencia de disponibilidad al límite.

## Alcance y dirección

Resultado exploratorio adverso al beneficio de C4 en este constructo. La señal práctica fijada no se cumple: sin mejora K, sin ahorro suficiente a calidad comparable y con más oportunidades omitidas. Cuatro casos sintéticos, dos semillas solicitadas por caso y mismo backend limitan inferencia. Normalización del investigador con trabajo paralelo y etiquetas ocultas, verificación determinista posterior; sin auditoría independiente. No se estima equivalencia o superioridad general de C0.

Cerrar el contraste C0/C4 y reservar la instrucción aislada de cierre. No hay fundamento en esta cohorte para combinarla o transferirla. La variante C3 previa comparaba otra intervención y cohorte; no se infiere interacción C1×cierre. La siguiente decisión de programa requiere una pregunta prospectiva distinta que justifique su costo, con revisión del titular antes de nueva campaña.
