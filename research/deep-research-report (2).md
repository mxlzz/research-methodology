# Metodologías de investigación científica autónoma mediante inteligencia artificial: diseño, dirección, supervisión y evaluación

## Resumen ejecutivo

La evidencia disponible hasta noviembre de 2026 apunta a una conclusión bastante clara: **el principal cuello de botella de la investigación científica autónoma ya no es solamente lograr que un agente ejecute tareas científicas, sino conseguir que mantenga durante trayectorias largas una estrategia de investigación pertinente, verificable y eficiente**. Sistemas recientes pueden buscar literatura, formular hipótesis, programar experimentos, analizar resultados e incluso cerrar parcialmente ciclos experimentales, pero las evaluaciones independientes siguen encontrando problemas de diseño experimental, verificación, búsqueda bibliográfica, novedad, interpretación de resultados y estabilidad entre ejecuciones. citeturn721605search0turn721605search1turn795790academia6turn795790academia8

La literatura no ofrece todavía una metodología general, empíricamente validada, para dirigir investigaciones abiertas y prolongadas realizadas por agentes IA. Lo que sí existe es un conjunto de principios parciales provenientes de campos diferentes: múltiples hipótesis y *strong inference* para evitar fijaciones prematuras; *set-based design* para mantener alternativas y aumentar progresivamente su definición; Design Structure Matrix para representar dependencias; Stage-Gate y gestión de carteras para introducir decisiones explícitas de continuidad; análisis de valor de información para decidir cuándo investigar más; *active learning*, bandits y multifidelidad para distribuir recursos; metacognición y control cognitivo para supervisión multiescala; y laboratorios autónomos para ciclos experimentales cerrados. Cada enfoque resuelve una parte del problema, pero ninguno puede trasladarse sin adaptación a la investigación científica autónoma abierta. citeturn721605search5turn721605search6turn950521search3turn950521search9turn860412search2turn860412search4

La hipótesis surgida en nuestra conversación —explorar inicialmente varios núcleos con baja inversión, aumentar gradualmente la definición y concentrar recursos cuando existe suficiente evidencia— encuentra **apoyo conceptual fuerte**, particularmente en *set-based concurrent engineering*, múltiples hipótesis, carteras de I+D, multifidelidad y aprendizaje activo. Sin embargo, no encontré evidencia que demuestre que una combinación de estos mecanismos mejore investigaciones autónomas abiertas de largo plazo. Esa es precisamente una de las oportunidades experimentales más relevantes. citeturn721605search6turn860412search2turn950521search0

También aparece una corrección importante respecto de nuestra intuición inicial. El objetivo no debería ser pasar finalmente de un proceso paralelo a uno estrictamente lineal. La evidencia de ingeniería y experimentación adaptativa favorece algo más parecido a una **convergencia progresiva gobernada por dependencias**, donde algunas líneas se cierran, otras continúan en paralelo y ciertas decisiones pueden reabrirse al aparecer nueva evidencia. citeturn721605search6turn950521search4

La segunda conclusión central es que **medir actividad no equivale a medir progreso científico**. Cantidad de experimentos, código, documentos o hipótesis generadas son medidas de producción. Incluso encontrar buenos candidatos experimentales puede ser distinto de aprender una representación generalizable del fenómeno: Autonomous Science Bench, por ejemplo, separa explícitamente una prueba de descubrimiento de una prueba de aprendizaje y encuentra configuraciones que funcionan bien en una y mal en la otra. citeturn721605search3 Esto respalda fuertemente nuestra distinción entre progreso operativo, instrumental y epistemológico.

La tercera conclusión es que una auditoría externa permanente no debería adoptarse por defecto. La investigación sobre control cognitivo y metacognición respalda la utilidad de supervisión a distintas escalas; los sistemas actuales emplean reflexión, ranking, meta-review y supervisores; y los laboratorios autónomos recientes defienden distintas formas de intervención humana. Pero no existe evidencia suficiente para afirmar que un “agente auditor” independiente sea superior a autoevaluación, controles deterministas o sistemas híbridos. citeturn860412search4turn860412search5turn721605search0turn795790search2

La recomendación resultante no es diseñar todavía el auditor ni modificar el diseñador de investigaciones. **Conviene convertir la metodología misma en objeto de investigación experimental**, comenzando por una representación explícita del estado epistemológico, mecanismos para mantener diversidad temprana, criterios de asignación progresiva de recursos, puntos de reevaluación estratégica y métricas que distingan avance científico de simple actividad.

## Caracterización del problema y estrategia de búsqueda

La búsqueda se realizó como exploración interdisciplinaria antes de evaluar las cuatro hipótesis preliminares. Se priorizaron publicaciones primarias, revisiones académicas, artículos de revistas científicas, benchmarks recientes y documentación académica verificable. Se buscó deliberadamente fuera del campo de agentes IA porque buena parte del problema —cómo distribuir recursos entre líneas inciertas, evitar fijaciones tempranas, modelar dependencias y decidir cuándo detenerse— antecede a los LLM y posee literatura mucho más madura en decisión, ingeniería y metodología científica. citeturn721605search5turn721605search6turn950521search9turn860412search2

La búsqueda incluyó investigación científica automatizada, agentes científicos, laboratorios autónomos, metodología de hipótesis múltiples, *strong inference*, *set-based design*, ingeniería concurrente, DSM, Stage-Gate, valor de información, aprendizaje activo, bandits, multifidelidad, control cognitivo y metacognición. También se buscaron evaluaciones negativas o independientes de agentes científicos recientes para evitar una reconstrucción basada exclusivamente en publicaciones de sus desarrolladores. citeturn795790academia6turn795790search7turn721605academia8

Existe una limitación importante: muchos sistemas autónomos relevantes aparecieron entre 2024 y 2026, por lo que una parte sustancial de la literatura disponible sigue siendo preprint, benchmark inicial o demostración limitada a ciertos dominios. Incluso Co-Scientist, publicado en *Nature* en mayo de 2026, declara que su infraestructura completa no está públicamente disponible, lo que restringe la reproducibilidad independiente de la arquitectura completa. citeturn721605search0 Por tanto, las conclusiones fuertes de este informe se apoyan principalmente en patrones convergentes entre disciplinas y no en una demostración definitiva de una metodología óptima para investigación autónoma.

### El problema no es solamente ejecutar el método científico

Los sistemas actuales están acercándose a ciclos completos. Co-Scientist genera, critica, compara y evoluciona hipótesis mediante agentes especializados y memoria persistente; Robin integra búsqueda bibliográfica, generación de hipótesis, propuesta experimental, interpretación y actualización de hipótesis; Biomni ejecuta tareas biomédicas heterogéneas mediante planificación y herramientas; y The AI Scientist automatiza desde la idea hasta el manuscrito. citeturn721605search0turn721605search1turn860412search1turn721605search4

Sin embargo, estas capacidades no demuestran control estratégico prolongado. Una evaluación independiente de la primera generación de AI Scientist encontró errores de ejecución, evaluaciones deficientes de novedad, resultados mal fundamentados y problemas de manuscrito; FIRE-Bench, publicado en 2026, encuentra que incluso los agentes fuertes muestran alta varianza y fallos recurrentes de diseño experimental, ejecución y razonamiento basado en evidencia; AutoResearchBench muestra que la propia búsqueda científica abierta sigue siendo difícil para agentes contemporáneos. citeturn795790academia6turn795790academia8turn795790academia10

Esto sugiere que la autonomía científica tiene al menos dos niveles conceptualmente distintos. Uno es **autonomía operativa**: poder completar tareas. El otro es **autonomía estratégica**: saber qué tareas vale la pena realizar, cuánto invertir en ellas, cuándo abandonar una dirección y cómo actualizar el objetivo operativo frente a nueva evidencia. La literatura actual es considerablemente más madura en el primero que en el segundo. Esta última afirmación es una inferencia basada en el tipo de capacidades y evaluaciones reportadas por los sistemas y surveys existentes. citeturn721605academia7turn721605academia8

## Estado del arte interdisciplinario

### Mantener alternativas antes de comprometerse

La tradición de *multiple working hypotheses*, posteriormente relacionada con *strong inference*, parte precisamente del problema de enamorarse de una explicación. El enfoque propone formular hipótesis alternativas y diseñar observaciones o experimentos discriminantes capaces de excluir algunas de ellas, en vez de acumular confirmaciones de una única teoría. La literatura posterior reconoce, sin embargo, que el método funciona mejor cuando la pregunta permite un conjunto manejable de explicaciones; problemas demasiado abiertos pueden producir proliferación y vacilación en lugar de discriminación eficiente. citeturn721605search5

Esta limitación es particularmente relevante para agentes autónomos: imponer siempre “varias hipótesis” podría transformarse en generación indiscriminada. El principio útil no es mantener muchas opciones por sí mismo, sino **preservar diversidad suficiente hasta que exista información discriminante**.

Set-Based Design llega a una conclusión análoga desde ingeniería. Su esquema clásico consiste en mapear regiones factibles, explorar múltiples alternativas, buscar intersecciones compatibles y estrechar progresivamente el espacio de soluciones a medida que aumenta el conocimiento. Un principio esencial es establecer factibilidad antes de comprometerse y aumentar el detalle mientras se reduce gradualmente el conjunto de posibilidades. citeturn721605search6

La revisión de la literatura también muestra una advertencia: SBCE posee amplia literatura de métodos y herramientas pero un desarrollo teórico desigual y problemas de implantación práctica. Por ello debe tratarse como **analogía metodológica valiosa**, no como evidencia directa sobre investigación científica autónoma. citeturn721605search6

### Dependencias, núcleos y estructura del problema

Design Structure Matrix representa elementos y relaciones dentro de sistemas complejos y permite identificar acoplamientos, bloques dependientes, secuencias y oportunidades de paralelización. Las extensiones multidominio permiten relacionar actividades, componentes, requisitos y otros tipos de entidades. citeturn950521search5turn950521search4

Esto resulta particularmente compatible con nuestra noción de “núcleos”, pero introduce una corrección conceptual: **un núcleo no debería definirse únicamente por semejanza temática**. Podría definirse por un conjunto de incertidumbres o decisiones fuertemente acopladas entre sí y relativamente desacopladas del resto. Esa definición sería más operativa porque permitiría distinguir verdaderos módulos investigativos de simples categorías semánticas.

No existe evidencia de que DSM aplicada literalmente al conocimiento científico resuelva este problema, y trasladarla sin adaptación podría imponer una estructura falsa sobre preguntas cuyo acoplamiento todavía desconocemos. Su valor está principalmente en ofrecer mecanismos para pensar relaciones y detectar bucles de dependencia. citeturn950521search3turn950521search4

### Gates, carteras y decisión de continuar

Stage-Gate introduce puntos explícitos de decisión entre fases, pero la evidencia industrial muestra que el modelo tradicional resulta demasiado rígido para proyectos de alta incertidumbre y necesita adaptación. Un estudio de 132 proyectos en 72 empresas concluyó que diferentes tipos de innovación requieren procesos diferentes y que la incertidumbre modifica tanto la estructura como el contenido del proceso. citeturn950521search0 Estudios de desarrollo tecnológico también encontraron que el modelo puede ser útil cuando se aplica flexiblemente y se adapta a la incertidumbre y necesidad de exploración. citeturn950521search1

Para investigación autónoma, esto favorece **puntos de reevaluación** pero no puertas burocráticas rígidas. Un gate debería existir porque cierta decisión se volvió informable, no porque se completaron N pasos.

La gestión por cartera añade algo que una secuencia de tareas no captura: recursos limitados deben distribuirse entre alternativas concurrentes. El coste real de continuar una línea no es solamente lo que consume, sino lo que impide investigar. Esta intuición conecta directamente con el análisis formal de valor de información. citeturn950521search9

### Valor de información y asignación adaptativa

El análisis de Expected Value of Information pregunta cuánto vale reducir una incertidumbre antes de tomar una decisión. En economía de la salud se ha desarrollado precisamente para decidir si investigaciones adicionales justifican su costo; existen revisiones metodológicas y guías de buenas prácticas sobre EVPI, EVPPI y Expected Value of Sample Information. citeturn950521search8turn950521search9

Su transferencia directa a investigación científica abierta es difícil porque requiere definir decisiones, utilidades y distribuciones de incertidumbre. En ciencia exploratoria muchas veces no sabemos todavía qué decisiones futuras existirán. Por ello, la idea es útil como principio normativo —“¿qué podría cambiar si obtenemos esta información?”— antes que como fórmula universal.

Hyperband ofrece un paralelo computacional particularmente relevante: asigna inicialmente presupuestos pequeños a muchas configuraciones y elimina progresivamente las menos prometedoras para concentrar recursos en las restantes. Su objetivo es optimización de hiperparámetros, no descubrimiento científico, pero demuestra que **explorar ampliamente con baja fidelidad y profundizar selectivamente** puede producir grandes mejoras de eficiencia cuando existe una señal intermedia útil. citeturn860412search2turn860412search8

Aquí aparece una condición fundamental: esta estrategia funciona solamente cuando los resultados tempranos tienen suficiente capacidad predictiva sobre el valor posterior. Un núcleo científico puede parecer poco prometedor a baja resolución y resultar decisivo después. Por tanto, cualquier mecanismo tipo *successive halving* necesitaría protección contra eliminaciones prematuras.

Los desarrollos de aprendizaje activo y experimentación adaptativa refuerzan esta dirección. ATLAS, por ejemplo, alterna generación de modelos mecanísticos y diseño de experimentos destinados a discriminar entre ellos, mostrando mejoras de eficiencia muestral en entornos simulados de ciencia cognitiva. citeturn860412academia11 A la vez, trabajos recientes sobre bandits en experimentación científica advierten que la asignación adaptativa puede invalidar inferencias estadísticas convencionales si no se corrige explícitamente el proceso de muestreo. citeturn860412academia10 La eficiencia adaptativa, por tanto, puede introducir nuevos sesgos epistemológicos.

### Laboratorios autónomos y bucles cerrados

Los self-driving laboratories son probablemente el campo donde existe más experiencia práctica en selección autónoma de experimentos. Las plataformas integran modelos predictivos, selección activa, ejecución y actualización iterativa. citeturn795790search0turn795790search4

Sin embargo, estas plataformas suelen operar sobre espacios experimentales relativamente bien especificados y objetivos medibles. Un artículo de *Nature* sobre síntesis exploratoria señala explícitamente que los enfoques de optimización cerrada resultan menos adecuados cuando no existe una métrica cuantitativa simple de novedad o importancia. citeturn795790search11 Esa diferencia es decisiva: elegir el siguiente experimento dentro de un espacio conocido es considerablemente más estructurado que decidir **qué pregunta científica merece existir a continuación**.

La literatura reciente también cuestiona que mayor autonomía sea siempre mejor. En catálisis y síntesis autónoma se han propuesto esquemas *human-in-the-loop* y *human-on-the-loop*, argumentando que científicos humanos siguen siendo importantes para adaptar el espacio experimental, interpretar cambios de información y gestionar decisiones no rutinarias. citeturn795790search1turn795790search2

### Metacognición y supervisión

La investigación sobre control cognitivo describe sistemas que seleccionan comportamientos según el contexto, monitorean desempeño y modifican estrategias. La metacognición agrega estimaciones sobre la propia calidad del conocimiento y puede operar a varias escalas temporales, desde correcciones inmediatas hasta arbitraje estratégico. citeturn860412search4turn860412search5

No existe aquí una transferencia directa a arquitectura de agentes, pero sí un principio poderoso: **la supervisión estratégica no necesita ejecutar el mismo proceso que supervisa**. Puede trabajar sobre señales agregadas —incertidumbre, confianza, error, costo, desviación— y escalar solamente cuando detecta una anomalía.

Co-Scientist materializa parcialmente esta idea mediante Reflection, Ranking, Proximity y Meta-review, además de un Supervisor que coordina la actividad. Pero su publicación evalúa principalmente calidad de hipótesis y descubrimientos específicos, no demuestra que esta división sea una solución general al control estratégico de investigaciones abiertas. citeturn721605search0

## Taxonomía fundamentada de fallos

La exploración sugiere que nuestra taxonomía inicial era útil pero incompleta. Los fallos pueden organizarse mejor no por su apariencia superficial, sino por **qué mecanismo de control de la investigación deja de funcionar**.

| Mecanismo comprometido | Fallo observable | Evidencia o antecedente | Consecuencia potencial |
|---|---|---|---|
| Representación del objetivo | Deriva incremental de propósito | Los sistemas actuales dependen fuertemente del objetivo y contexto suministrados; los benchmarks muestran fallos acumulativos en ciclos completos. citeturn721605search0turn795790academia8 | Trabajo localmente válido pero globalmente irrelevante |
| Gestión de alternativas | Fijación prematura | Hipótesis múltiples y *strong inference* fueron concebidas justamente para evitar apego a una explicación. citeturn721605search5 | Sesgo de confirmación y espacio de búsqueda empobrecido |
| Asignación de recursos | Obsesión o sobreinversión | Multifidelidad y carteras muestran ventajas de reasignar recursos dinámicamente en función de evidencia parcial. citeturn860412search2turn950521search0 | Rendimientos marginales decrecientes |
| Representación de dependencias | Optimización local incompatible | DSM/SBCE muestran la importancia de interfaces y restricciones cruzadas. citeturn721605search6turn950521search4 | Núcleos técnicamente exitosos que no integran |
| Métrica de progreso | Actividad confundida con aprendizaje | Autonomous Science Bench separa descubrimiento y aprendizaje, obteniendo perfiles diferentes. citeturn721605search3 | Mucha producción con poco avance epistemológico |
| Criterio de información | Experimentos poco discriminantes | *Strong inference*, active learning y VOI priorizan observaciones que modifican creencias o decisiones. citeturn721605search5turn950521search9turn860412academia11 | Repetición y acumulación de evidencia redundante |
| Memoria/proveniencia | Repetición y olvido de resultados negativos | La literatura de SDL destaca la importancia de registrar resultados fallidos y negativos. citeturn860412search0 | Reexploración inútil y sesgo de supervivencia |
| Control inferencial | Adaptación que invalida estadística | Muestreo adaptativo puede alterar propiedades de tests convencionales. citeturn860412academia10 | Conclusiones aparentemente fuertes pero estadísticamente inválidas |
| Control de complejidad | Infraestructura autocatalítica | La literatura de automatización advierte que abstracciones mal diseñadas generan deuda técnica contra reproducibilidad. citeturn795790search5 | La herramienta se vuelve objeto implícito de la investigación |
| Verificación | Resultado plausible pero no auditable | Surveys recientes identifican una brecha entre capacidad de producir resultados y capacidad de verificar sus afirmaciones. citeturn721605academia8 | Apariencia de ciencia sin evidencia suficiente |
| Exploración | Eliminación demasiado temprana | SBCE preserva conjuntos hasta establecer factibilidad; Hyperband depende de señales tempranas informativas. citeturn721605search6turn860412search2 | Pérdida de líneas valiosas |
| Supervisión | Auditoría excesiva o sesgada | Stage-Gate rígido funciona peor bajo alta incertidumbre y sistemas SDL recientes mantienen humanos sólo en puntos de alto valor. citeturn950521search0turn795790search2 | Burocracia, conservadurismo y menor serendipia |

La observación más importante es que varios de estos fallos **no pueden detectarse inspeccionando una sola acción**. Deriva, obsesión, rendimientos decrecientes y pérdida de cobertura son propiedades de una trayectoria. Esto justifica que el auditor —humano, algorítmico o agente— necesite una vista histórica y estructural de la investigación.

## Evaluación de las hipótesis preliminares

### Exploración panorámica, núcleos y definición progresiva

Esta es la hipótesis mejor respaldada por antecedentes indirectos.

SBCE aporta la lógica de mantener alternativas, aumentar progresivamente el detalle y demorar compromisos hasta obtener información suficiente. *Strong inference* respalda la coexistencia de explicaciones competidoras. Hyperband aporta asignación progresiva de recursos. DSM permite pensar dependencias e integración. Stage-Gate adaptativo muestra el valor de puntos explícitos de decisión sin imponer secuencias rígidas. citeturn721605search5turn721605search6turn860412search2turn950521search1

Sin embargo, estos métodos operan sobre objetos distintos. Un conjunto de diseños candidatos tiene propiedades diferentes de un conjunto de preguntas científicas. No podemos asumir que “núcleo promisorio” sea observable tempranamente ni que eliminar núcleos sea equivalente a eliminar configuraciones de hiperparámetros.

La formulación más defendible sería:

> Una investigación abierta debería comenzar con baja inversión por compromiso y alta inversión en cartografiar incertidumbres, alternativas y dependencias. La concentración posterior de recursos debería ser gradual, reversible y proporcional a la evidencia sobre relevancia, viabilidad y capacidad de reducir incertidumbres importantes.

Esto no implica paralelizar todo. El paralelismo es útil solamente cuando los núcleos pueden producir información independientemente o cuando aprender sobre varios simultáneamente reduce el riesgo de fijación. Cuando existe una fuerte dependencia, el proceso debe respetarla.

La distinción propuesta entre **núcleos complementarios** y **alternativas competitivas** parece conceptualmente sólida y no encontré una formulación idéntica en la literatura consultada. Debería mantenerse como hipótesis original a formalizar y validar.

### Auditoría adaptativa multiescala

La literatura de metacognición y control cognitivo respalda la idea general de monitoreo local y estratégico a diferentes escalas. Sistemas actuales de IA científica ya incorporan revisión, ranking, meta-análisis y supervisores. La experiencia de SDL favorece conservar intervención humana en decisiones donde el espacio o el objetivo cambia significativamente. citeturn860412search4turn860412search5turn721605search0turn795790search2

Pero **no hay evidencia suficiente para recomendar un auditor LLM independiente como arquitectura base**. Un auditor que comparta modelo, contexto y sesgos con el investigador podría producir una apariencia de independencia sin independencia cognitiva real. Un modelo diferente podría aumentar diversidad pero también costo e inconsistencia. Una supervisión humana continua reduciría autonomía y escalabilidad.

La hipótesis más prudente es una arquitectura funcional, no tecnológica: la investigación necesita mecanismos de detección de anomalías, reevaluación táctica y reevaluación estratégica. Qué combinación de reglas deterministas, autoevaluación, modelos independientes y humanos ejecuta esas funciones debe evaluarse experimentalmente.

### Estado epistemológico persistente

Esta hipótesis recibe apoyo considerable pero indirecto. Co-Scientist mantiene memoria persistente y señala que ésta permite una representación progresivamente más coherente del proceso. DSM demuestra el valor de representar explícitamente relaciones y dependencias. Los SDL resaltan la necesidad de provenance completa y registro de resultados negativos. citeturn721605search0turn950521search5turn795790search0turn860412search0

La propuesta de representar explícitamente objetivo → preguntas → hipótesis → evidencia → incertidumbre → decisiones tiene una ventaja conceptual sobre un historial lineal: hace posible preguntar **qué sabemos ahora**, no solamente **qué hicimos**.

No obstante, tampoco conviene asumir que un grafo formal sea la representación correcta. La formalización puede volverse una carga administrativa y la relación entre evidencia e hipótesis puede ser ambigua. La comparación relevante para el futuro proyecto debería ser entre representaciones más y menos estructuradas, no entre “grafo sí/grafo no”.

### Valor esperado de información y costo de oportunidad

VOI ofrece el fundamento teórico más fuerte para decidir si vale la pena adquirir más evidencia. En dominios donde decisiones, consecuencias y probabilidades pueden modelarse, existen métodos bien establecidos para calcular el valor de reducir incertidumbre. citeturn950521search8turn950521search9

Para investigación abierta, probablemente sea inviable calcular un único valor numérico fiable. Lo útil es descomponer la decisión: qué incertidumbre reduce una actividad, cuánto podría cambiar nuestras decisiones, qué probabilidad existe de obtener información discriminante, cuánto cuesta y qué alternativas desplaza.

Por tanto, **la idea de VOI debería adoptarse primero como criterio deliberativo y sólo posteriormente, donde existan variables cuantificables, como métrica formal**. Esto evita la falsa precisión que anticipábamos.

## Mapa de núcleos emergentes y dependencias

La investigación no conduce exactamente a los seis núcleos que habíamos propuesto inicialmente. Aparece una estructura ligeramente diferente.

```text
                         MANDATO DE INVESTIGACIÓN
                                  │
                                  ▼
                    ┌──────────────────────────┐
                    │  Representación del      │
                    │  problema y conocimiento │
                    └─────────────┬────────────┘
                                  │
                 ┌────────────────┼─────────────────┐
                 ▼                ▼                 ▼
        Exploración y       Priorización y     Verificación
        diversidad          asignación          epistemológica
             │              de recursos              │
             └──────────────┬───────────────────────┘
                            ▼
                 Dirección adaptativa
                            │
                ┌───────────┴───────────┐
                ▼                       ▼
         Supervisión y             Integración y
         control de deriva         cierre de líneas
                │                       │
                └───────────┬───────────┘
                            ▼
                 Evaluación metodológica
                            │
                            ▼
                   Mejora del sistema
```

Este mapa es una **síntesis inferida** de los antecedentes revisados, no un esquema validado experimentalmente. citeturn721605search5turn721605search6turn950521search9turn860412search4turn721605academia8

El primer núcleo, **representación del problema y del conocimiento**, es más fundamental de lo que inicialmente parecía. Si el sistema no mantiene una representación razonablemente fiel de objetivos, incertidumbres, hipótesis, evidencias y dependencias, no puede evaluar estratégicamente dónde invertir recursos.

El segundo, **exploración y diversidad**, engloba búsqueda panorámica, hipótesis alternativas, identificación de núcleos y protección contra convergencia prematura.

El tercero, **priorización y asignación**, trata el problema de cartera: cuánto invertir en cada núcleo, cuándo aumentar fidelidad y cuándo reducir recursos.

El cuarto, **verificación epistemológica**, es distinto de la auditoría estratégica. Comprende reproducibilidad, fuerza de evidencia, novedad, trazabilidad y validez inferencial. La literatura reciente sobre agentes señala precisamente que ejecución y verificación se están desacoplando. citeturn721605academia8

El quinto, **dirección adaptativa**, conecta resultados con decisiones de continuidad, reformulación, integración y reapertura.

El sexto, **supervisión y control de deriva**, observa la trayectoria completa y detecta anomalías temporales.

El séptimo, **integración y cierre**, merece convertirse en núcleo propio: saber cuándo integrar conocimientos, declarar suficientemente resuelta una cuestión o cerrar una línea no está cubierto por generación o experimentación.

Finalmente, **evaluación metodológica** debe ser transversal porque la metodología misma es la hipótesis que queremos someter a prueba.

Esto sugiere una arquitectura de investigación más interesante que “diseñador + investigador + auditor”: primero deben definirse **funciones epistemológicas**, y solamente después decidir qué agentes, modelos o procesos las ejecutan.

## Vacíos, oportunidades experimentales y recomendaciones

El vacío principal es extraordinariamente concreto: **no encontramos una evaluación controlada de metodologías completas de dirección de investigación autónoma prolongada**. Los benchmarks actuales suelen medir tareas, papers producidos, redescubrimiento, búsqueda bibliográfica o selección experimental. FIRE-Bench y Autonomous Science Bench avanzan hacia ciclos más completos y señales científicas más verificables, pero todavía no comparan estrategias de gobernanza de largo plazo como las que nos interesan. citeturn795790academia8turn721605search3

Esto abre una oportunidad experimental clara. El futuro proyecto podría comparar investigaciones equivalentes bajo distintas metodologías, manteniendo constante cuanto sea posible el modelo base, herramientas y presupuesto. No convendría empezar por tareas científicas totalmente abiertas porque sería difícil saber cuál metodología fue mejor. Los primeros experimentos deberían usar problemas con resultados conocidos pero ocultos al agente, de modo que podamos medir redescubrimiento, cobertura, errores, costo y trayectoria; FIRE-Bench emplea precisamente una variante de esta idea. citeturn795790academia8

Las comparaciones mínimas deberían incluir una línea base lineal o libre, una variante con autoevaluación periódica, una variante con exploración concurrente y asignación progresiva de recursos y una variante con supervisión separada. La pregunta no sería cuál produce más documentos o experimentos, sino cuál obtiene mejor conocimiento verificable con un presupuesto determinado.

Las métricas futuras deberían separar al menos cinco dimensiones. **Calidad epistemológica:** corrección, poder explicativo, generalización y correspondencia con evidencia. **Alineación:** proporción de recursos invertidos en incertidumbres relevantes para el mandato. **Eficiencia:** conocimiento útil por costo total, incluido costo de supervisión. **Robustez:** variación entre ejecuciones y sensibilidad a errores tempranos. **Capacidad exploratoria:** descubrimientos válidos no anticipados y diversidad preservada antes de converger. Autonomous Science Bench demuestra por qué separar al menos descubrimiento y aprendizaje puede revelar fallos que una única puntuación oculta. citeturn721605search3

También deberían registrarse métricas negativas: intervenciones del auditor que finalmente eran innecesarias; líneas prometedoras cerradas prematuramente; tiempo dedicado a infraestructura; cantidad de reaperturas; evidencia ignorada; experimentos repetidos; decisiones tomadas con incertidumbre no reconocida; y discrepancias entre confianza declarada y corrección real. La investigación metacognitiva proporciona un fundamento conceptual para medir no sólo desempeño sino calibración de la propia evaluación. citeturn860412search5

Hay otra consecuencia para el futuro diseñador de investigaciones. **No debería recibir todavía una metodología cerrada para implementar.** Debería recibir estos núcleos como problemas de investigación y construir un proyecto que pruebe mecanismos rivales. Por ejemplo, el estado epistemológico podría compararse mediante texto libre, esquema estructurado y grafo; la supervisión mediante autoevaluación, auditor separado e híbrido; la asignación mediante presupuesto uniforme, decisiones humanas, heurísticas de madurez y mecanismos inspirados en VOI.

El proyecto pausado de Autonomous Scientific Research puede posteriormente servir como dominio de transferencia, pero no debería ser el primer banco de pruebas: allí demasiadas variables arquitectónicas, metodológicas y científicas cambiarían simultáneamente. Primero conviene determinar qué mecanismos metodológicos producen mejoras en entornos donde podamos medirlas.

La investigación también modifica ligeramente nuestra secuencia original. **No parece conveniente identificar los núcleos una sola vez después del deep research y tratarlos como estructura fija.** La identificación de núcleos debería ser revisable. Una fase panorámica puede producir un mapa provisional; las primeras exploraciones pueden revelar dependencias ocultas, fusionar núcleos o generar otros nuevos. SBCE y los procesos de innovación adaptativos respaldan precisamente esa progresiva reducción de incertidumbre antes del compromiso fuerte. citeturn721605search6turn950521search0

La hipótesis central para el siguiente proyecto podría formularse así:

> Las investigaciones autónomas prolongadas pueden mejorar su calidad epistemológica y eficiencia si reemplazan la planificación monolítica por una dirección adaptativa basada en una representación explícita del estado de conocimiento, diversidad temprana de líneas, asignación progresiva de recursos, reevaluación multiescala y criterios explícitos de integración y cierre.

Cada componente de esta hipótesis posee antecedentes razonables; **su combinación y eficacia conjunta permanecen abiertas**.

### Bibliografía y fuentes principales

1. Gottweis, J. et al. “Accelerating scientific discovery with Co-Scientist”. *Nature*, 2026. https://www.nature.com/articles/s41586-026-10644-y citeturn721605search0  
2. Swanson, K. et al. “A multi-agent system for automating scientific discovery”. *Nature*, 2026. https://www.nature.com/articles/s41586-026-10652-y citeturn721605search1  
3. Wei, J. et al. “From AI for Science to Agentic Science: A Survey on Autonomous Scientific Discovery”, 2025. https://arxiv.org/abs/2508.14111 citeturn721605academia7  
4. Ding, T. et al. “Autonomous Research Agents: A Survey of AI Scientists and the Verification Gap”, 2026. https://arxiv.org/abs/2608.05179 citeturn721605academia8  
5. Wang, Z. et al. “FIRE-Bench: Evaluating Agents on the Rediscovery of Scientific Insights”, 2026. https://arxiv.org/abs/2602.02905 citeturn795790academia8  
6. Xiong, L. et al. “AutoResearchBench: Benchmarking AI Agents on Complex Scientific Literature Discovery”, 2026. https://arxiv.org/abs/2604.25256 citeturn795790academia10  
7. Beel, J., Kan, M-Y., Baumgart, M. “Evaluating Sakana's AI Scientist for Autonomous Research”, 2025. https://arxiv.org/abs/2502.14297 citeturn795790academia6  
8. Ganusov, V. “Strong Inference in Mathematical Modeling”. *Frontiers in Microbiology*, 2016. https://pmc.ncbi.nlm.nih.gov/articles/PMC4956646/ citeturn721605search5  
9. “Set-based design: a review and new directions”. *Design Science*, 2020. https://www.cambridge.org/core/journals/design-science/article/setbased-design-a-review-and-new-directions/DD708BAB57193C6635CA85C7508FE82E citeturn721605search6  
10. Eppinger, S. D., Browning, T. R. *Design Structure Matrix Methods and Applications*. MIT Press, 2012. https://stuff.mit.edu/people/eppinger/SDE-MIT/DSM_Book.html citeturn950521search5  
11. Durango, A. C. et al. “Design Structure Matrix and Its Applications in Innovation Management”, 2022. DOI: 10.35199/dsm2022.09. citeturn950521search3  
12. Salerno, M. S. et al. “Innovation processes: Which process for which project?”. *Technovation*, 2015. DOI: 10.1016/j.technovation.2014.07.012. citeturn950521search0  
13. Högman, U., Johannesson, H. “Applying stage-gate processes to technology development”. *Journal of Engineering and Technology Management*, 2013. DOI: 10.1016/j.jengtecman.2013.05.002. citeturn950521search1  
14. Heath, A., Manolopoulou, I., Baio, G. “A Review of Methods for Analysis of the Expected Value of Information”. *Medical Decision Making*, 2017. DOI: 10.1177/0272989X17697692. citeturn950521search8  
15. “Value of Information Analysis for Research Decisions—An Introduction”. *Value in Health*, 2020. citeturn950521search9  
16. Li, L. et al. “Hyperband: A Novel Bandit-Based Approach to Hyperparameter Optimization”. *JMLR* 18, 2018. https://jmlr.org/papers/v18/16-558.html citeturn860412search2  
17. Éltető, N. et al. “ATLAS: Active Theory Learning for Automated Science”, 2026. https://arxiv.org/abs/2606.12386 citeturn860412academia11  
18. Li, T. et al. “A Statistically Reliable Optimization Framework for Bandit Experiments in Scientific Discovery”, 2026. https://arxiv.org/abs/2603.11267 citeturn860412academia10  
19. Badre, D. “Cognitive Control”. *Annual Review*, 2024. PubMed PMID 39378283. citeturn860412search4  
20. Fleming, S. et al. “Towards an integrative neuroscience of metacognition”, 2026. PubMed PMID 42749867. citeturn860412search5  
21. “Performance metrics to unleash the power of self-driving labs in chemistry and materials science”. *Nature Communications*, 2024. https://www.nature.com/articles/s41467-024-45569-5 citeturn795790search4  
22. “Role of the human-in-the-loop in emerging self-driving laboratories for heterogeneous catalysis”. *Nature Catalysis*, 2025. https://www.nature.com/articles/s41929-024-01275-5 citeturn795790search2  
23. “The past, present and future of self-driving laboratories”. *Nature Reviews Chemistry*, 2026. https://www.nature.com/articles/s41570-026-00847-2 citeturn795790search0  
24. “Autonomous Science Bench: Evaluating AI Agents for Autonomous Scientific Discovery”, 2026. arXiv:2610.18449. citeturn721605search3