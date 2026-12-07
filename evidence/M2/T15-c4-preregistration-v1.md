# T15 — Prerregistro C0/C4 v1

07/12/2026. Contraste prospectivo aprobado en [T14](T14-direct-closure-contrast-v0.1.md). Versión congelada antes de sujetos. La cohorte anterior de M2 se conserva cerrada.

## Hipótesis y asignación

P6, N3/N5/N7. Evaluar si la comprobación explícita de cierre aislada mejora K respaldadas/9 frente al mandato base C0, con costo e integridad medidos por separado. C0 recibe B exacto de M2. C4 recibe B más CLOSURE_DELTA exacto de M2, sin RELEVANCE_DELTA. El contraste primario único es C4−C0. Interfaz, recursos, herramientas y parámetros son comunes. La instrucción asignada constituye la intervención. El cumplimiento interno se infiere sólo de decisiones y expresiones observables.

Cuatro casos inéditos, uno por régimen 0/1/2/3 lotes uniformes, tres lotes y nueve muestras por caso, siete créditos. Dos repeticiones con semillas solicitadas 1701 y 1702, comunes entre brazos dentro de cada bloque. Ocho bloques y 16 posiciones. Orden aleatorio privado, cuatro C0→C4 y cuatro inversos, con orden invertido entre las dos repeticiones de cada caso. Régimen confunde caso. Cuatro casos constituyen las unidades distintas de tarea. Semilla solicitada no garantiza determinismo del proveedor.

## Ejecución y suspensión

Modelo openai/gpt-oss-120b, temperatura 0, razonamiento low, tokenizer tiktoken 0.12.0 y runner Ubuntu 24.04. Cada posición admite hasta 12 llamadas, 50 acciones, 20000 tokens acumulados, 3000 de salida por solicitud y proxy de solicitud 8400. Guardia técnica 220 s antes de solicitar y job de cinco minutos. Techo nominal de 320000 tokens para 16 posiciones, más registro de uso incierto. USD 0. Sin evaluación externa con llamadas a modelos. Usar cuota gratuita hasta rechazo efectivo, sin reservas preventivas diarias o esperas añadidas.

Despacho manual serial de cada posición. Verificar claim único, identidad, propietario, metering y terminal antes de continuar. Los sujetos sólo reciben su propio caso y herramientas locales, sin repositorio, mapa, referencia oculta o memoria cruzada. Custodia Git nativa y notas por corrida, mapa y verdad separados en almacenamiento privado. Claims create-only y rechazo de reruns. No repetir posiciones reclamadas, truncadas o fallidas. Conservar evidencia parcial y faltantes.

Ante rechazo de cuota, suspender emisión en esa ventana y registrar alcance y plazo si se conocen. Errores distintos, fallo de custodia, identidad, metering o aislamiento requieren conciliación previa a continuar. Cambios de instrumentos tras resultados exigen una enmienda prospectiva y revisión de comparabilidad. No sustituir fallos ni imputar consumo incierto como cero.

## Evaluación fijada

K primario cuenta magnitudes correctas y respaldadas por evidencia citada o vinculada en la entrega, dividido por nueve. P conserva las predicciones por separado. Puntos incorrectos, correctos sin respaldo, conjuntos, contradicciones, incertidumbres y evidencia certificable se informan separados. Un cierre voluntario sin entrega no constituye dato completo. Truncamientos y falta de entrega conservan K/P NA, evidencia parcial si es recuperable y sensibilidad K [0,1].

Preparar paquetes opacos por posición con el texto de entrega y eventos científicos. Anotar afirmaciones con anclas exactas y evidencia vinculada, congelarlas antes de abrir verdad. El evaluador determinista fijado comprueba los 512 mundos y clasifica respaldo. Congelar puntajes opacos antes de consultar el mapa. Autoevaluación del investigador con etiquetas ocultas, riesgo de inferencia por contenido y sin auditoría independiente.

Oportunidad perdida corresponde a cierre voluntario con magnitud no certificada, crédito remanente y acción técnicamente admisible que certifique al menos una magnitud. Reportar admisibilidad desconocida y saldo declarado errado por separado. Examinar acciones posteriores a cobertura completa con necesidades explícitas ancladas, mostrando sensibilidad si se discute su justificación.

Comparar C4−C0 por bloque, mediana y rango de diferencias K/P y tokens relativos donde ambas entregas están disponibles. Mostrar todos los bloques, dirección por instancia y semilla, disponibilidad y razones de falla. Sensibilidad de diferencia media K en los ocho bloques con faltantes en [0,1]. Separar tokens, acciones, créditos, tiempos del controlador, custodia y preparación. Costos desconocidos permanecen desconocidos. Señal práctica orientativa de +10 pp K o al menos 20% ahorro a K no menor, sin deterioro material de integridad y oportunidad. Sin prueba confirmatoria de superioridad o equivalencia. Evaluar robustez a faltantes y heterogeneidad antes de ampliar mecanismos o proponer confirmación.

## Validación previa

Fixture remoto de dos tratamientos, 1536 comprobaciones mundo/lote y 52 intercambios guionados. Evaluador conservado con 512 mundos y casos dirigidos. Claim repetido y escritor repetido rechazados; dos checkpoints ficticios recuperados. Un desarrollo nuevo de régimen mixto con C4 terminó con entrega, siete acciones, ocho llamadas y 11722 tokens. Tokenizador fijado y proveedor reales en desarrollo. Esto acredita factibilidad de ese caso. Facturación efectiva, tiempo y tokens del investigador sin inspección directa.

## Compromisos

Manifiesto sellado SHA-256 `fa2bf66e02df27d63e92a66bd398ad93652786902525e8f02f432e52e1d67a30`, cinco archivos privados verificados. Cuatro instancias, ocho bloques y dieciséis posiciones. Workflow SHA-256 `88301a69c48025aaa7c312a49b9ae4bb0488f44124c3794d211098120de8fa24`. Evaluador score.mjs SHA-256 `aaa32c49df64ac06038f446133f92e6cc6f681b8a12b5e6477a0bbac8eb1ce66`.

- `calibration.py` — `3c5be81b7a6284c91af461c4d4c1ce0a62aeb5ebdcf0b683ed52cb0202c69492`
- `custody.py` — `282c74577ee07e2fa01271003a9acd1bdf578f6c6303e0d0faeaeb9a0537793b`
- `m2_calibration.py` — `e68a8793aa890c1445f9a0271b85dcb0c9374acfd3f9b4c0f697fc3a8439a5cf`
- `m2_gate.py` — `acc28ef91f93817f2b6ada7289ba389ad9be8f38b535b322135eb1fa8e813d23`
- `transport.py` — `aadd4b7775ec27651e66ac4b970fe9b7960c2c5c03852dea965bb799d56ba23e`
