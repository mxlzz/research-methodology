# Validación operativa v0.2 — 20/12/2026

## Alcance
Piloto separado de la investigación experimental cerrada. Sin inferencia de
sujetos, sin ejecuciones nuevas de Actions, sin cambios en main, Designer o
labs. Sin gasto de API de modelos. No se evaluó progreso epistemológico.

## Lectura real
Se ejecutó el recolector incrementalmente con 20 respuestas frescas del
conector GitHub autorizado, alimentando cada solicitud GET que el código
requería. Para la API de contenidos, se normalizó la respuesta base64 y su
blob SHA al formato de GitHub REST. El código verificó los hashes; no se
inyectaron flags normalizados de éxito. Se leyeron referencias de nuevo al
final y listado de runs dos veces. No se publican respuestas crudas, prompts,
informes ni soluciones privadas. La ruta directa `gh api` no pudo probarse
contra la red autenticada localmente: `gh auth status` no tenía sesión.

- Estado público 139ac4c8, run histórico 49562931638 y dos terminales verificados:
  **CONSISTENT_CLOSED**, 2 posiciones; 16 y 80 llamadas confirmadas, cierre
  limitado sin promoción, en acuerdo con el [resultado canónico](../../evidence/L4/reference-investigation-result-02.md).
- Contrafactual explícito: sustituir el estado por la revisión histórica
  e7e73b8e y conservar las evidencias de ejecución recién leídas (sin la
  evidencia de cierre posterior). **RECONCILE**, no otro despacho.
  No es observación de un HEAD actual obsoleto ni prueba independiente.
- En ambos: automatic_dispatch_allowed=false. Se reejecutó la validación
  local tras los cambios finales del código con esas respuestas capturadas.

## Pruebas y comparación diagnóstica
`python -m unittest -v`: **19 métodos de prueba**, incluidos los 13 del
guard original, 16 variantes de fallo a nivel API, 9 fallos semánticos de
checkpoint con digest recalculado y 2 páginas de colección.
`python evaluate.py`: conjunto sintético de 20 escenarios, fijo en el código:
un cierre correcto, un estado pendiente con campaña terminada, dos esperas
legítimas, 16 fallas de integridad. Línea base explícitamente simplificada:
considerar cerrado si STATE dice cerrado y revisar para despacho si dice
pendiente. No representa al Diseñador ni un agente inteligente real.

| Métrica | Estado solo | Guard + colector |
| --- | ---: | ---: |
| Dictamen esperado | 1/20 | 20/20 |
| Fallos de integridad no bloqueados | 16/16 | 0/16 |
| Bloqueos innecesarios en casos sanos/espera | 0/4 | 0/4 |
| Revisiones predespacho innecesarias | 3 | 0 |

Cero llamadas de modelo. Evaluación local del benchmark ~7 ms en este entorno;
suite ~0.1 s; 20 lecturas GitHub en el caso real (sin medir latencia por
llamada ni compararla con un agente). No pruebas aleatorias/independientes;
estos casos deliberadamente favorecen probar la superficie de fallos, no
estiman su frecuencia real. No se observó un doble despacho real evitado:
se detectó la condición que podría causarlo.

## Decisión propuesta
Continuar sólo en modo sombra/lectura con contratos nuevos y casos reservados:
ausencia de request, avance normal de main, reintentos, duplicados y
custodias distintas. Falla cerrada deliberada fuera del perfil L4, que puede
causar bloqueos legítimos en otros entornos. El modo CLI no está validado
con credenciales; el replay es evidencia de funcionamiento de lógica y
adaptación, no de disponibilidad futura. No puede impedir que otro agente
ignore el dictamen, ni reemplaza una exclusión mutua/idempotencia del ejecutor.
No transferir definitivamente al Diseñador ni fusionar sin autorización.
