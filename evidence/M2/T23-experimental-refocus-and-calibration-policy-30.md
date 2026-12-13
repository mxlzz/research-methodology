# T23 — Reorientación experimental y ensayo de políticas de calibración
13/12/2026. Base 06eca6ccb814a487e5cc156a090b41115841f2e5. El titular exige recuperar productividad experimental y autonomía después de detectar seguimiento excesivo de labs. Priorizar comparación directa de mecanismos, sin cambiar objetivo ni puertas. No afirmar que la solicitud genérica autoriza nueva cohorte o gasto. El turno previo de seguimiento W7.1/B5-C se interrumpió antes de transacción; no hay commit nuevo en main; no duplicar síntesis. Mantener cortes T23-29, seguimiento subordinado a decisiones experimentales.

## Experimento realmente ejecutado (desarrollo, no sujetos)
Pregunta nueva P1/P4: ¿planificar dos créditos anticipa valor indirecto de verificar fiabilidad instrumental antes de medir hipótesis, frente a estrategias simples? Dos mecanismos binarios independientes desconocidos, sesgo binario común latente de medición. Ocho mundos; prior explícito uniforme para mecanismos y probabilidad de sesgo .05/.25/.5. Medir A/B barato cuesta 1 crédito, exactitud .95 para bit XOR sesgo; método ortogonal cuesta 2, exactitud .90 sin sesgo; calibrar sesgo cuesta 1, exactitud .75/.98. Ruido independiente condicional al mundo; modelo de likelihood conocido por todas las políticas. Presupuesto 4/6/8. Políticas con acceso idéntico a las cinco acciones: greedy adaptativa maximiza reducción esperada de suma de entropías marginales por crédito; fixed_first calibra al inicio y sigue greedy; lookahead_2 minimiza incertidumbre esperada con horizonte de dos créditos y una nueva observación intermedia cuando cabe. Desempate por orden fijo. No restringir acceso a calibración de greedy, no comparar contra agente artificialmente ciego. Las tres agotan mismo presupuesto. Enumeración completa de árbol de observaciones bajo cada política, no Monte Carlo, sin información de mundo real en elección. Puntuación primaria entropía marginal conjunta (suma, bits), secundaria número esperado de conclusiones correctas/incorrectas/emitidas con probabilidad posterior >=.9, calibraciones, costo. No son afirmaciones deductivamente certificadas. Criterio fijado en código antes de la primera ejecución: >=.1 bit de mejora sobre AMBAS alternativas simples en >=2 regímenes para seleccionar lookahead como candidata de desarrollo de agentes. No ajustar tras resultados.

|P(sesgo)|Exactitud calibración|Créditos|Greedy H|Fija H|Lookahead H|Mejora vs mejor simple|
|---:|---:|---:|---:|---:|---:|---:|
|0.05|0.75|4|0.6608|0.7459|0.6838|-0.0230|
|0.05|0.75|6|0.3620|0.4213|0.4307|-0.0687|
|0.05|0.75|8|0.2462|0.2582|0.2514|-0.0052|
|0.05|0.98|4|0.4382|0.4818|0.4382|0.0000|
|0.05|0.98|6|0.1350|0.1732|0.1350|0.0000|
|0.05|0.98|8|0.0450|0.0834|0.0460|-0.0010|
|0.25|0.75|4|0.9380|1.2276|0.9380|0.0000|
|0.25|0.75|6|0.7269|0.7547|0.6274|0.0995|
|0.25|0.75|8|0.4582|0.5073|0.4142|0.0440|
|0.25|0.98|4|0.9380|0.5260|0.5260|-0.0000|
|0.25|0.98|6|0.7269|0.1780|0.1780|-0.0000|
|0.25|0.98|8|0.4582|0.0598|0.0595|0.0003|
|0.5|0.75|4|0.9380|1.3175|0.9380|0.0000|
|0.5|0.75|6|0.7269|0.8822|0.6878|0.0392|
|0.5|0.75|8|0.4582|0.6539|0.4861|-0.0278|
|0.5|0.98|4|0.9380|0.5947|0.5947|-0.0000|
|0.5|0.98|6|0.7269|0.2086|0.2086|-0.0000|
|0.5|0.98|8|0.4582|0.0661|0.0661|0.0000|

18 regímenes × 3 políticas =54 evaluaciones exactas, no 54 sujetos ni réplicas independientes. Primer cálculo JS ejecutado en 141 ms observado por reloj, repetición determinista para persistencia 159 ms; no costo de agente ni de preparación. Invariantes probabilidad, legalidad y cobertura pasan 54/54. Lookahead mejora >=.1 frente a greedy en 6 regímenes, pierde en 5; frente a mejor simple ningún régimen alcanza umbral, 0/2 requeridos. No promover. Con calibración fiable (.98) y sesgo .25/.5 hay ganancia frente a greedy hasta .5489 bits, pero calibración inicial explica casi toda la ganancia. Con calibración débil o sesgo raro, imponerla suele perjudicar; lookahead no domina. La exactitud del modelo probabilístico es supuesta, no se evalúa mala especificación ni conducta LLM. Es evidencia directa sobre estas políticas en dominio sintético, no prueba causal de instrucciones, ni demostración de metodología óptima. [Código exacto](../../experiments/T23/calibration_policy_development.js) y [resultados completos](T23-calibration-policy-results-30.json). Este banco público es desarrollo conocido, nunca reservado.

## Próximo bloque: recuperar experimento de agentes, no prolongar proxy
No seleccionar lookahead_2 para otra cohorte sólo por haberlo implementado. La diferencia fiable vs débil de valor de calibración aporta moderador y rival fuerte de regla simple; evaluar si una instrucción mínima contingente (no auditoría fija) cambia decisiones respecto de libre en investigación secuencial con fiabilidad heterogénea. El caso debe tener varias preguntas científicas relacionadas, al menos una hipótesis revisable y consecuencias de una decisión anterior. Reutilizar infraestructura privada Gemini/T21 ya demostrada, sin repetir T21, ASB ni infraestructura general. Preparar un único bloque integrado de admisión: (a) criterio de validez y diseño discriminante con casos de control donde verificar NO conviene; (b) respuesta terminal común tipada por función de entrega, no parser de prosa libre que dejó 24/24 NA en T21; distinguir desconocido, omitido, inválido y certeza sin respaldo; probar fixtures en respuestas representativas y conservar texto libre opcional; (c) confirmar ruta gratuita, aislamiento/custodia y disponibilidad de ejecución comparable; no consumir saldo histórico ni llamar modelo antes de admisión. Usar controles concurrentes y comparador mínimo, recursos comparables, medición de calidad/costo/descubrimiento, evaluador separado viable. Si no se acredita validez o gratuidad, informar exactamente limitación y decisión crítica, no abrir nuevas series de documentos ni usar WAITING como sustituto. La ruta de inferencia probada fue paga y limitada a campaña anterior; el conector dispone de lectura y rerun, no despacho manual nuevo; no reutilizar rerun ni eludir autorización. Presupuesto adicional USD0; no nuevas llamadas, jobs ni sujetos. M2 activa, P3/P5 reservadas. No modificar labs/diseñador/ASR.
