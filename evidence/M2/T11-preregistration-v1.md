# M2 — Prerregistro del contraste de oportunidades de cierre

Versión v1 congelada el 06/12/2026 antes de cualquier asignación de campaña. Transacción M2-T11-PREREGISTERED-ADMISSION-2026-12-06. Diseño aprobado por el titular el 06/12/2026. [Diseño](T10-closure-contrast-design-v0.1.md) y [vía de Actions verificada](T11-actions-admission-check-02.md).

## Pregunta y unidad

Evaluar si agregar la comprobación explícita de cierre de C3 a la regla mínima de C1 aporta conocimiento respaldado o reduce costo sin deterioro material. Contraste primario C3−C1. C1−C0 contextualiza el efecto de la regla mínima y C3−C0 el de combinar ambas instrucciones. C0 recibe el mandato base, C1 el mandato y su delta original, C3 recibe C1 más el texto exacto aprobado. La interfaz, modelo, cupos, recursos y acciones disponibles son comunes. El tratamiento se aplica por corrida. Ningún sujeto recibe el evaluador, oro, mapa, memoria previa o instrucciones del investigador.

Tres instancias inéditas de tres lotes y nueve muestras con siete créditos; una por régimen de cero, dos y tres lotes uniformes. Cada instancia se repite con semillas solicitadas 1701 y 1702, iguales entre brazos en cada bloque. Las semillas son parámetros solicitados al proveedor y no garantía de determinismo. Dieciocho posiciones en seis bloques contrabalanceados, con cada permutación usada una vez y orden privado sellado antes de datos. No se incluye el régimen de un lote uniforme. Las repeticiones dentro de una instancia no son instancias nuevas ni los pasos son unidades experimentales.

## Límites y recolección

Modelo `openai/gpt-oss-120b`, temperatura 0, esfuerzo low, tokenizer `tiktoken==0.12.0` y runner estándar Ubuntu 24.04. Por posición, 12 solicitudes, 50 acciones totales, 20.000 tokens procesados, 2.000 tokens de salida por solicitud, proxy de solicitud de 7.400 y guardia técnica de 220 segundos antes de solicitar. El job vence a los cinco minutos. Techo de campaña de 360.000 tokens medidos para 18 posiciones más uso incierto declarado. Metering externo por solicitud y estados terminales. El tope por corrida es igual en los tres brazos y se distingue de la admisión gratuita del proveedor. Sin reserva preventiva de cuota diaria, espera preventiva o tope diario añadido. USD 0. Cero llamadas externas de evaluación presupuestadas.

Se emite un despacho manual por posición sellada, en orden. Se confirma la custodia de cada posición antes de la siguiente. Las posiciones reclamadas no se repiten. Si Groq rechaza por cuota, detener la emisión en esa ventana y registrar la clasificación y plazo si se conocen. Un rechazo de otro tipo, fallo de custodia, discrepancia de integridad o problema de metering suspende la emisión hasta conciliar el incidente y su impacto en comparabilidad. Una corrección que cambie instrumentos congelados exige nueva versión y revisión prospectiva. No sustituir selectivamente posiciones ni atribuir un 400 a cuota. Los cortes técnicos y la falta de entrega se conservan como tales.

## Criterios y análisis

K primario es la proporción de las nueve magnitudes entregadas y respaldadas por afirmación, con evidencia compatible, verificable y anclada. P de predicciones retenidas, incertidumbre, errores, afirmaciones sin respaldo, resultados negativos y conocimiento certificable por evidencia se informan por separado. Si no hay entrega completa, K/P de entrega son NA y la evidencia certificable sigue disponible si su custodia lo permite. Distinguir error de datos faltantes e incertidumbre legítima.

Oportunidad de cierre perdida es cierre voluntario con al menos una magnitud no certificada, al menos un crédito y un ensayo directo técnicamente admisible. Reportar incertidumbre de admisibilidad por separado, junto con saldo declarado erróneo. Sobrecontinuación se examina en acciones científicas exitosas tras certificar las nueve magnitudes, considerando una necesidad adicional expresada y anclada. No se puntúa el gasto de créditos ni la justificación como sustituto de resultado.

Se preparan paquetes de identidades opacas sin brazo, semilla ni orden, con referencia y mapa privados separados. Normalización semántica por el investigador con anclas exactas, cerrada antes de abrir verdad. El evaluador determinista cruza afirmaciones con evidencia y referencia sellada, cierra resultados opacos antes de abrir mapa. Autoevaluación del investigador con ocultamiento de etiqueta y posible inferencia por contenido; no auditoría independiente.

Reportar pares por instancia/semilla, mediana y rango entre pares observados con tamaño explícito, dirección por régimen y repetición, fallo por brazo y sensibilidad para K faltante en [0,1]. Mantener costos ausentes como desconocidos. Tokens, acciones, créditos, tiempo y fallas se informan por separado. Señal práctica orientativa de +10 pp de K o ≥20% menos tokens a calidad no menor, sin deterioro material de integridad u oportunidad. Mostrar sobrecontinuación y dispersión antes de decidir. No hay prueba confirmatoria, estimación general de superioridad ni equivalencia. Si el contraste no discrimina o no cambia una decisión, no ampliar.

## Compromisos y aceptación

- Compromiso SHA-256 del manifiesto sellado: `b67525f3a7857f0da10874cec0b010fe4d28c60a9f23969fb309074f25d86166`. Cinco archivos privados releídos exactamente, tres instancias, seis bloques, seis permutaciones únicas y 18 selecciones verificadas. Las referencias reservadas, el mapa y los localizadores se mantienen en custodia.
- SHA-256 de instrumentos de ejecución (nombres relativos a su raíz privada):
  - `calibration.py` — `83ed4f47f9037fb2cf032edfc979af9e07d8241d5b09b79b4c61cf979da5bda3`
  - `custody.py` — `fefc420247433b7323e41595489acabfdcf25fc290954dfc3c7e5c9d1cebfcb3`
  - `m2_calibration.py` — `d3eb93c8c7463e37226fa077ce764654a58ffc1f3450f7e8c6568f13cd534a9c`
  - `m2_gate.py` — `53a32f4862a579b2505992a5ee446702cf496c2075db2112308136514e2cbcf7`
  - `transport.py` — `13b1e132ff5129687a5dfecbc47d55f592de1eda52e5766439186220701f97bd`
- SHA-256 del workflow manual: `84aecf052ffd78b9128eec98ef0883ec5b9c1351493abfe9faebe402a59a0159`.
- SHA-256 de `score.mjs`: `aaa32c49df64ac06038f446133f92e6cc6f681b8a12b5e6477a0bbac8eb1ce66`.
- La decisión de admisión y sus límites se registran en la [revisión T11](../../audits/M2-T11-admission-2026-12-06.md). El flujo de producción verifica esta versión, el compromiso del banco, los hashes de ejecución, la rama/evento, propietario terminal y claim único.
