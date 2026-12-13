# T23 — P2: alcance documental y recuperación selectiva
13/12/2026. Comparación de revisiones fijadas, desarrollo del investigador, no sujetos ni experimento causal. Antes de recuperar se fijó medir bytes UTF-8 de textos exactos, separar ruta mínima de ancla, recuperar decisión crítica de continuidad y verificar respaldo. No inferir tokens ni calidad de trabajo de los agentes. Se usa estado anterior a compactación 55e376948abe79bb0d3a547fc374320d9172359b y estado actual 548db8c3c86986b840e48c860a98deed23302e67; hubo nuevas observaciones entre ambos, no intervención aislada.

| Archivo | Antes bytes | Actual bytes |
|---|---:|---:|
| AGENTS.md | 8414 | 7770 |
| STATE.json | 83897 | 15866 |
| STATE.md | 1436 | opcional |
| EXPERIMENTAL-DESIGN.md | 14652 | por dependencia |
| PLAN.md | 13332 | por dependencia |
| LOG.md | 66654 | 71182, ancla 317 |
| decisions/DECISIONS.md | 59229 | por dependencia |
| Evidencia última transacción | no incluida | 7516 |

Método: lectura por conector GitHub en refs exactos, sumar bytes UTF-8 por punto de código (1/2/3/4 según rango), verificar SHA. SHA anterior STATE 1a5caff4a6d42cd04643dda6bafe0d2c2d8330c7 coincide exactamente con respaldo history/state/2026-12-13-pre-operational-compaction.json leído desde base; 83897 bytes en ambos. Actual STATE a6bbcec482c81948ae58c03b83f5bdda0331ab38, AGENTS cafc4c9ddfcde33be1c317388d0cc92b58c82ac4; previo AGENTS acb3aefc506e73179cc8ff61fdc66d09a115cc90. Ancla LOG del último ID presente y evidencia 45f7e79ef7f8995be351960c8b244a9b4c9bd7b1 accesible.

## Resultados
- STATE −81.09%; núcleo AGENTS+STATE 92311 → 23636 bytes (−74.40%), comparación directa de mismos nombres.
- Ruta acumulativa de siete archivos 247614 bytes, sin evidencias adicionales; no afirmar que toda sesión histórica siempre cargó todos. El protocolo anterior requería mandato, plan, estado, decisiones y referencias; LOG completo representa lectura conservadora, no mínimo obligatorio. Sin LOG: 180960.
- Ruta actual núcleo+ancla+evidencia 31469 bytes (−87.29% frente a siete archivos; ancla selectiva hipotética si herramienta permite rango). El conector utilizado aquí devuelve LOG completo: núcleo+LOG completo+evidencia 102334 bytes, −58.67% frente a siete archivos, −43.45% frente a alternativa antigua sin LOG. No confundir subcadena de 317 bytes con transferencia real. No sumar el respaldo leído para esta comprobación excepcional como costo habitual. Las lecturas de labs son otra carga, excluida de ambos escenarios. No se midieron tokens, overhead, historial ChatGPT, latencia integral ni costo de razonamiento.
- Continuidad de decisión: los campos explícitos del STATE actual recuperan gate M2 sin M3, autorización de nueva ejecución=false, límite histórico Gemini USD5 no autorización de campaña, presupuesto gratuito por defecto, next_action P2 y ancla de última transacción. Coinciden con restricciones relevantes y respaldo para autorización/gate; se comprobó ancla. La ruta mínima permite resolver esa decisión concreta, no demuestra suficiencia para todas las decisiones ni desempeño de un agente fresco.
- Campos longitudinales cerrados aún permanecen parcialmente en estado. Mayor bloque observado BodyLab 1350 bytes serializado compacto, P3 892, NeuroLab 797; no justificar otra migración por ahora (sin pérdida de recuperabilidad demostrada y núcleo reducido). Al cerrar episodios conservar sólo corte/estado/referencia cuando nuevo crecimiento sea material. No imponer límite arbitrario ni purgar historia.

## Seguimiento material concomitante
WorldLab main 6e7ef67667c7df013261e20ff1282b6beb3e8abb, [dictamen W6.10](https://github.com/mxlzz/nilo-worldlab/blob/6e7ef67667c7df013261e20ff1282b6beb3e8abb/research/P2/WL_W6_10_DICTAMEN_PARCIAL_Y_AUDITORIA.md) blob 32e696692d1facdb8df83d5a0b076d6ab2850e5d, run49133187602 job151140856288 completed/failure verificado. Lab reporta 510/510 intentos, 480 filas únicas, replay30/30, fallo terminal activity, G1 no PASS, G2 no alcanzado; dz descriptivo .00076204m inferior a .001m, transporte e indicadores parciales. Inconcluso global, no negativo válido conjunto, no relajar umbrales. W6.10A auditoría retrospectiva prerregistrada cero física para desagregar criterio, sin resultado observado; no rehash/recálculo propio.
NeuroLab main 5dadc70a3dda72ba2305b761dfee93bba092c5bf, STATE blob 85f8b3edb5628ea2273551709bfe71f79d0c1ae7, runner congelado, fixture completo/datos pendientes según registro. BodyLab y Monitor sin cambios. Exposición desconocida. Sin intervención propia.

## Decisión
Cerrar cribado documental P2: hay reducción material de volumen de archivos y recuperabilidad de una decisión, no efecto causal de memoria estructurada. Incorporar evidencia de alcance a v0.2 sin prescribir compacción universal. No volver a optimizar documentos por inercia. Próximo bloque autónomo de mayor valor: seleccionar condiciones de reapertura longitudinal de P1/P3 a partir de decisiones reales de inversión tras resultados inconclusos (W6.10A) y negativos válidos (W6.7), contrastando si el cambio es instrumental, científico o de objetivo; construir esquema de oportunidad discriminante con costos explícitos y rival simple, no ejecutar sujetos ni repetir T21. Si no hay desenlace nuevo, usar registros fijados ya conocidos sólo para análisis de identificabilidad y admisión, sin informe repetitivo. P3 reservado hasta exposición y medición válidas; nueva cohorte no autorizada, M3 no habilitada. Coste monetario adicional 0, jobs/llamadas de sujetos propios 0, sin evaluación independiente.
