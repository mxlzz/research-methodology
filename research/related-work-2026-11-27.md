# Antecedentes y herramientas candidatas — 2026-11-27

## Revisión focalizada de antecedentes — 27/11/2026

**Alcance:** comprobación selectiva de fuentes decisivas para diseñar experimentos y búsqueda de herramientas reutilizables. No es una auditoría exhaustiva de toda la bibliografía. Las conclusiones del informe inicial se conservan como antecedente histórico.

### Fundamentos contrastados

- [Set-based design: a review and new directions](https://www.cambridge.org/core/journals/design-science/article/setbased-design-a-review-and-new-directions/DD708BAB57193C6635CA85C7508FE82E) (2020): confirma el fundamento de explorar conjuntos de alternativas y reducirlos conforme aumenta el conocimiento en ingeniería. Transferencia a núcleos científicos: hipótesis, no resultado probado.
- [Ganusov, Strong Inference in Mathematical Modeling](https://pmc.ncbi.nlm.nih.gov/articles/PMC4956646/) (2016): propone alternativas y experimentos discriminantes; no implica generar hipótesis indiscriminadamente.
- [Salerno et al., Innovation processes: Which process for which project?](https://www.sciencedirect.com/science/article/pii/S0166497214001072) (2015): 132 proyectos de innovación, evidencia de estructuras distintas según contingencias. Apoyo indirecto a reevaluación adaptativa, no demostración sobre agentes IA.
- [ISPOR, Value of Information Analysis for Research Decisions](https://www.ispor.org/heor-resources/good-practices/article/value-of-information-analysis-for-research-decisions-an-introduction) (2020): el cálculo formal presupone un problema de decisión modelable. Usar primero como criterio deliberativo; evitar métricas arbitrarias.
- [Hyperband](https://jmlr.org/papers/v18/16-558.html) (2018): asignación adaptativa y parada temprana en optimización de hiperparámetros; analogía, no evidencia de que eliminar núcleos científicos tempranamente sea óptimo.
- [Co-Scientist](https://doi.org/10.1038/s41586-026-10644-y) (Nature, 2026), [evaluación independiente de AI Scientist](https://arxiv.org/abs/2502.14297) y [survey sobre brecha de verificación](https://arxiv.org/abs/2608.05179): antecedentes directos de sistemas de generación/evaluación de hipótesis y sus límites. No establecen superioridad de un auditor separado ni de una metodología universal.

### Bancos de pruebas candidatos

- [FIRE-Bench](https://firebench.github.io/) ([artículo ICML 2026](https://proceedings.mlr.press/v306/wang26d.html)): 30 tareas de redescubrimiento de hallazgos de ML; usa árboles de problemas, oculta procedimiento y conclusión y evalúa afirmaciones. Útil para planificación y conclusiones verificables. Limitaciones: dominio ML, posibles conocimientos memorizados o acceso al artículo, pregunta relativamente delimitada. No mide por sí solo gobernanza estratégica prolongada.
- [Autonomous Science Bench](https://asb.open-ssi.org/about) ([arXiv v2](https://arxiv.org/abs/2610.18449v2), 16/11/2026): seis campañas con presupuesto y dos criterios de éxito separados, descubrimiento y aprendizaje sobre diseños no medidos. Útil para asignación adaptativa y generalización. Limitación: espacio experimental especificado y campañas iniciales; no representa investigación abierta completa.
- [DiscoveryWorld](https://allenai.github.io/discoveryworld/) ([artículo](https://arxiv.org/abs/2406.06769), [repositorio](https://github.com/allenai/discoveryworld)): entorno virtual, tareas parametrizadas, evaluación de resolución, acciones pertinentes y conocimiento explicativo. Candidato para experimentación barata y controlada, con limitaciones de fidelidad y alcance. No se ha instalado ni probado.

### Nuevo antecedente prioritario: DiscoveryRSI y DFM-Bench

Identificado durante la búsqueda complementaria; no figuraba en el informe de Deep Research. [DiscoveryRSI, Zhong et al., arXiv:2610.23839v2, 20/10/2026](https://arxiv.org/html/2610.23839). [Proyecto](https://phai-labs.com/papers/discoveryrsi/), [código DiscoveryRSI](https://github.com/Gen-Verse/DiscoveryRSI), [evaluador DFM-Bench](https://github.com/Gen-Verse/DFM-Bench).

DiscoveryRSI desarrolla árboles de hipótesis, conserva registros vinculados de contribuciones y revisiones, compila investigaciones seleccionadas en tareas ejecutables y utiliza registros para modificar el modelo y el flujo de investigación. DFM-Bench evalúa cinco objetos por separado: hipótesis (calidad), transición (progreso, reparación, repetición o evidencia insuficiente), trayectoria (evolución de una línea), campaña (grafo completo y asignación de esfuerzos) y descubrimiento (familias de contribuciones sin duplicados). La entrega técnica se informa en eje separado. Los datos faltantes permanecen desconocidos. El README describe un evaluador de snapshots de investigaciones existentes, preparación offline, revisión externa, ledger de costos y ejemplo sintético.

Coincidencia relevante con nuestras hipótesis H2/H3, progreso epistemológico y auditoría longitudinal. Obliga a matizar el vacío del Deep Research: sí existe al menos una propuesta reciente de evaluación acumulativa y de mejora del flujo basada en registros, no simplemente evaluaciones de entregables finales. No demuestra que exista una metodología general validada para nuestro problema. El informe de los autores es reciente, principalmente ciencias de la vida con extensión a baterías; los puntajes de propuestas no equivalen a descubrimientos empíricos confirmados. No se ha replicado, no se ha auditado el código ni verificado su licencia/compatibilidad, ni determinado si el evaluador generaliza a investigaciones físicas o computacionales ajenas a esos dominios. El uso de jueces de IA exige calibración independiente y análisis del costo y sesgo.

**Implicación estratégica:** no desarrollar desde cero un esquema de auditoría, métricas o representación longitudinal antes de examinar las rúbricas, formato de registros, protocolos y adaptadores de DFM-Bench. Evaluar reutilización parcial (rúbricas, taxonomía de transiciones, snapshot y reporte separado) frente a uso íntegro. Mantener diferenciados dos componentes: entorno que produce evidencia verificable (p. ej., DiscoveryWorld o ASB) y evaluador longitudinal (p. ej., DFM-Bench). No presuponer que deban integrarse técnicamente.

### Criterio de cierre de esta etapa (propuesta)

No revisar toda referencia por igual. Examinar en profundidad DFM-Bench y DiscoveryRSI únicamente respecto de decisiones que cambian el diseño: representación, medición, asignación de recursos, detección de repetición y comparación de métodos; verificar requisitos, licencia y posibilidad de adaptación. Comparar con los tres bancos de prueba candidatos y elegir un piloto mínimo únicamente después de establecer qué fenómeno metodológico queremos medir. Una prueba de calidad de propuestas no basta para medir aprendizaje empírico ni resistencia a deriva. Priorizar evidencia, costo total, reproducibilidad y robustez. Evitar que el examen de estas herramientas se transforme en un proyecto de ingeniería independiente. Luego consolidar síntesis operativa y transferir al diseñador con opciones abiertas.

## Estado de verificación

La revisión fue documental y selectiva. No se ejecutaron herramientas ni benchmarks, ni se comprobaron sus licencias/compatibilidad práctica. Las descripciones y referencias deben contrastarse cuando condicionen la selección experimental.
