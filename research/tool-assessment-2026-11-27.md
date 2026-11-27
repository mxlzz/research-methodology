# Evaluación focalizada de soluciones existentes — 2026-11-27

## Alcance y cierre

Revisión documental de DiscoveryRSI, DFM-Bench 0.2.0 y, por su relación directa, Open-Endedness Bench (OEB). Comparación funcional con los bancos experimentales ya identificados. No se instalaron herramientas, ejecutaron pruebas ni realizaron llamadas pagas. El objetivo es informar el diseño, no seleccionar definitivamente arquitectura o banco de pruebas.

## DiscoveryRSI

Fuente primaria: Zhong et al., [arXiv:2610.23839v2](https://arxiv.org/html/2610.23839v2), 20/10/2026, secciones 2–4, 7.2 y apéndice D; [repositorio](https://github.com/Gen-Verse/DiscoveryRSI).

- Representa hipótesis como afirmación respaldada, plan de investigación, criterio de decisión y explicaciones alternativas; conserva versiones, progenitores, evidencia y contribuciones. Distingue madurez de propuesta y ejecución.
- Los autores reportan mejora de calidad automatizada de hipótesis de 4,86 a 5,39 tras dos rondas de mejora, principalmente en diseño de investigación. En paralelo, evolución/reparación pasa de 77,5% a 91,7% de episodios y reinicios científicos de 21,7% a 5,0%. El resultado no demuestra obsesión; sí muestra que favorecer refinamiento no garantiza diversidad ni buena asignación. Las mejoras en progreso acumulativo, cierre y eficiencia presupuestaria son inferiores a 0,1 puntos; las conexiones disciplinares empeoran 0,28 (sección 7.2).
- El artículo es un preprint, con evidencia principalmente de ciencias de la vida y extensión a baterías. La evaluación de propuestas y coincidencias con literatura posterior no prueba descubrimientos empíricos ni superioridad metodológica general.
- El README declara Apache-2.0 para código propio y términos separados para modelo/datos. La metadata de GitHub indica NOASSERTION; verificar LICENSE y términos de cada componente antes de redistribuir. El harness se documenta con demo local y endpoint compatible con OpenAI; servir/fine-tunear su modelo 27B no es requisito de nuestro problema. No se verificó compatibilidad práctica.

**Recomendación:** aprovechar la representación versionada y la separación de contribuciones y ejecución como precedentes. No adoptar el bucle evolutivo completo, fine-tuning ni coordinación multiagente por defecto. Una revisión de hipótesis puede ser necesaria reparación sin avance epistemológico; el objetivo no debe ser maximizar calidad de propuestas.

## DFM-Bench

Fuentes primarias: [README](https://github.com/Gen-Verse/DFM-Bench), [guía de evaluación](https://github.com/Gen-Verse/DFM-Bench/blob/main/docs/EVALUATION.md), [release](https://github.com/Gen-Verse/DFM-Bench/blob/main/docs/RELEASE.md), [pyproject](https://github.com/Gen-Verse/DFM-Bench/blob/main/pyproject.toml); artículo DiscoveryRSI, apéndice D. Blob de la guía consultada: fa13aeff9cbf6df13a7c122798ac5272aa0c13ef; pyproject: 7c1f2a915d9b43df7c60748ffcd56dd539ed28a0.

El evaluador distingue hipótesis, transición, trayectoria, campaña y familias de contribuciones; reporta entrega técnica aparte. Preserva desconocidos y cobertura, no los convierte en cero. Las revisiones distinguen progreso, reparación, repetición y evidencia insuficiente; no existe categoría separada de regresión. Trayectorias: un camino de longitud máxima por terminal; ancestros compartidos hacen las observaciones correlacionadas. Campaña: grafo completo, evaluado independientemente. Los puntajes de propuestas no establecen verdad científica.

Requisitos documentados: Python >=3.11, Linux/macOS, Git, herramientas de build; runtime sin dependencias externas, sin GPU. Importación/validación/preparación offline; prueba sintética y tests deterministas sin APIs. El importador actual acepta esquemas SQLite EHR y batería específicos; no admite automáticamente registros arbitrarios. Un adaptador y rúbricas de dominio requerirían evaluación previa. La revisión científica emplea juez externo compatible con Chat Completions, presupuesto/precios configurados, hash de paquete aprobado, registro de costos y reanudación. Puede ser costosa en campañas largas; el juez debe recibir el grafo completo para puntuar campaña. No presupuestar sin medir tamaño, número de llamadas y modelo. No enviar trazas privadas ni credenciales. Es una evaluación retrospectiva, no un controlador online.

La guía identifica el release como preview revisado por IA, con calibración humana pendiente. Los pesos son decisiones del protocolo y no utilidades universales. No se identificó LICENSE en listado raíz ni licencia declarada en README/pyproject; metadata GitHub: license=null. Acceso público no equivale a autorización de reutilizar código. No copiar código ni rúbricas literalmente hasta aclarar derechos; citar el paper y formular criterios propios.

**Recomendación:** referencia prioritaria para diseño de evaluación multiescala, separación entrega/progreso, trazabilidad y tratamiento de datos faltantes. No integrar el paquete directamente en esta fase. Explorar uso como comparador posterior sólo si licencia, adaptación, calibración y costo lo justifican.

## OEB (Open-Endedness Bench): antecedente complementario

Fuentes: Shi et al., [arXiv:2610.02588](https://arxiv.org/abs/2610.02588), 01/10/2026; [repositorio MIT](https://github.com/ARA-Labs/oeb) y [metodología](https://www.autoresearchbench.ai/about/). Identificado a partir de la comparación del apéndice D de DiscoveryRSI.

OEB convierte trazas en eventos de acción y proposiciones enlazadas con extractos comprobables; usa jueces LLM para extracción/relaciones y cómputo de métricas sobre el grafo. Evalúa evidencia, experimentación, reacción a contradicciones y gaming; caracteriza presupuesto, concurrencia, exploración/refinamiento, respuesta al fracaso, procedencia y ritmo. Los rasgos de estilo no se ordenan por calidad. Requiere conversor del registro a record.jsonl/world.json; cada adaptador explicita las reglas del entorno. Jueces por API o CLI según configuración; costos variables, registros y replay de llamadas existentes, no ejecución universalmente gratuita. MIT declarado. No ejecutado.

Los autores analizaron 119 ejecuciones de 12 tareas en tres bancos de optimización; encuentran que sólo 16–29% de mejoras proclamadas correspondían a mejoras en resultados registrados y que en 9 de 10 tareas el mejor run explora más ideas nuevas en la segunda mitad que el peor. Es evidencia observacional, no causal ni garantía de transferencia. OEB no certifica importancia científica ni resultado verdadero; un extracto verificable no hace correcta la interpretación semántica del juez. No evalúa directamente cobertura de incertidumbres relevantes para un mandato abierto.

**Recomendación:** considerar OEB como candidato de reutilización más prometedor para verificación de afirmación/acción y diagnóstico de trayectoria en proyectos no biomédicos, sujeto a prueba y costo. DFM complementa con nivel de hipótesis/campaña y oportunidad científica. Ninguno reemplaza un evaluador independiente de resultados.

## Entornos de prueba: selección según fenómeno

- [DiscoveryWorld](https://allenai.github.io/discoveryworld/), [NeurIPS 2024](https://papers.nips.cc/paper_files/paper/2024/hash/13836f251823945316ae067350a5c366-Abstract-Datasets_and_Benchmarks_Track.html): 24 tareas de descubrimiento en entornos ficticios parametrizados; resolución, procedimiento y conocimiento explicativo. Candidato preferente para piloto de exploración, progreso y cierre si el diseñador confirma que la instrumentación y costo son adecuados. Fidelidad limitada; éxito local no certifica estrategia de largo plazo.
- [FIRE-Bench](https://proceedings.mlr.press/v306/wang26d.html), ICML 2026: redescubrimiento de hallazgos de ML a partir de preguntas y datos, con conclusiones ocultas. Buen candidato para calidad verificable y transferencia a trabajo con código; costo y contaminación por conocimiento previo deben controlarse.
- [Autonomous Science Bench](https://asb.open-ssi.org/about), [arXiv:2610.18449](https://arxiv.org/abs/2610.18449): campañas experimentales presupuestadas, distingue descubrimiento y aprendizaje sobre diseños no observados. Candidato si se estudia asignación adaptativa y generalización; espacio de diseño predefinido, no investigación totalmente abierta.
- Una tarea sintética pequeña, con parámetros ocultos, ramas distractoras, dependencias y señales tempranas imperfectas, es alternativa para aislar causalmente mecanismos. No construir un simulador complejo si DiscoveryWorld u otro entorno permite el contraste; justificar cualquier tarea adicional.

## Dictamen

Cerrar búsqueda documental suficiente para formular el proyecto. Priorizar tres capas distintas: (1) entorno y resultados verificables, (2) diagnóstico de decisiones y trayectoria, (3) comparación metodológica causal. DFM y OEB aportan principios/candidatos a (2); DiscoveryRSI es antecedente de desarrollo de hipótesis, no modelo de dirección adoptado. No hay selección definitiva ni validación propia. El diseñador deberá justificar un piloto mínimo, comprobar licencia y compatibilidad sólo de lo que el diseño necesite, y evitar acoplar herramientas antes de probar que el contraste es informativo.
