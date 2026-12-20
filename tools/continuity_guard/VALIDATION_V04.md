# Piloto v0.4 — ensayo en sombra, 20/12/2026

[Protocolo fijado antes de ejecutar](https://github.com/mxlzz/research-methodology/blob/98a26e40f2bbc1bc7caa14495736a163bf99e247/tools/continuity_guard/SHADOW_PLAN.md).
[Resultados íntegros de ambas ejecuciones](shadow_results.json).

Se realizó una microinvestigación computacional nueva en repositorios Git
locales descartables, con tres tamaños de lista y dos algoritmos, usando
recibos JSON con digest en vez de la custodia comprimida longitudinal.
No se creó un repositorio persistente ni se ejecutaron Actions o modelos.
El fixture escribió y ejecutó el trabajo con independencia del dictamen;
el lector era de sólo lectura. No se aplicó a agentes ni labs vigentes.

## Resultado científico de prueba (no investigación novedosa)
Cada consulta en las tres listas produjo la pertenencia correcta, verificada
contra la pertenencia de Python. Los conteos observados de comparaciones:
| Tamaño | Consultas | Lineal | Binaria |
|---:|---:|---:|---:|
| 16 | 18 | 168 | 63 |
| 64 | 66 | 2208 | 341 |
| 256 | 258 | 33408 | 1819 |

Una comparación de clave binaria se cuenta como una operación de orden
trivaluada conceptual; no representa instrucciones CPU ni tiempo real.

## Resultados operativos iniciales
| Métrica | Regla comparativa | Guard + lector |
|---|---:|---:|
| Observaciones normales correctas | 15/15 | 15/15 |
| Fallas controladas detectadas | 2/8 | 8/8 |
| Falsos bloqueos en observaciones normales | 0 | 0 |
| Lecturas Git medianas por observación | 5 | 14 |
| Tiempo mediano local | 5.096 ms | 18.018 ms |

La referencia comprueba estado, presencia de solicitud/run, job, conclusión
y cantidad de recibos, no su integridad/identidad. Detectó ausencia de
recibo y job fallido; dejó pasar digest erróneo, posición ajena, run ajeno,
reintento, evidencia incorrecta y request modificado. No es un agente real
ni una estimación de su rendimiento. Los 23 casos no son independientes.
El lector no modificó HEAD ni estado observable del árbol de trabajo en
ninguna observación y nunca autorizó un despacho. El criterio
prerregistrado pasó en la primera ejecución. Se repitió con el mismo
código y entorno: mismos dictámenes, 15.210 ms guard vs 4.672 ms baseline.
Los 28 métodos de prueba anteriores pasan. El tiempo mide lectura +
clasificación local; no mide GitHub, cuota, tiempo de un agente ni coste
de escrituras. El aumento de lecturas puede ser relevante en entornos remotos.

## Límite observado después del ensayo (fuera de la comparación fijada)
En otra copia desechable se cambió el conteo científico de comparaciones
lineales a 1 y se recomputó el digest y el registro canónico correspondiente.
El lector devolvió CONSISTENT_CLOSED. Esto preserva la distinción esencial:
el guard comprueba coherencia operativa, no autenticidad frente a un escritor
capaz de alterar simultáneamente todas las evidencias ni verdad científica.
Separación de permisos, evidencia independiente y evaluación científica
siguen siendo requisitos cuando el riesgo lo justifica.

## Reproducción
Desde tools/continuity_guard, Python 3.10+ y Git:
    python -m unittest -q
    python run_shadow.py

El fixture usa un único escritor y repos descartables, no prueba
coordinación concurrente, autenticación de GitHub CLI ni TOCTOU de despacho.
El perfil local no es un adaptador universal: valida un contrato propio,
sin afirmar cobertura de ramas remotas o expedientes arbitrarios.
Las pruebas y casos fueron definidos por el mismo agente que implementó
el lector; no hay evaluación independiente ni trabajo de un agente científico.

## Dictamen
Admisible como candidato **optativo en modo sombra** para el siguiente
proyecto nuevo que tenga operaciones remotas de riesgo material, si su
Diseñador prepara un adaptador de evidencia nativo. No hay razón para
imponerlo a investigación sólo documental. Antes de hacerlo obligatorio:
evaluación de otro agente con casos reservados, prueba de lector autorizado
en el entorno real y contrato de exclusión mutua/identidad atómica si
existen escrituras. No integrar al Diseñador ni fusionar el PR sin aprobación.
