# Síntesis de alcance exploratorio M2 y propuesta de transferencia al diseñador
12/12/2026 — Propuesta para decisión del titular. No constituye validación integral, admisión M3/M4/M5 ni autorización de cambio del diseñador. La [línea base congelada](../baselines/designer-2026-11-27.md) permanece intacta (blob 70ee93c714a085b57687a1895198915dd3ad0001). Mandato [experimental](../EXPERIMENTAL-DESIGN.md), [plan](../PLAN.md) y [referencia operativa v0.2](reference-methodology-v0.2.md). Autoevaluación documental del investigador.

## 1. Resultado y alcance
Se obtuvo un perfil de aplicabilidad, contraejemplos a la imposición rutinaria de controles, infraestructura de contraste recuperable y recomendaciones prudenciales para dirección de investigaciones. No se demostró una metodología óptima para investigaciones autónomas prolongadas. El problema original permanece parcialmente abierto. Se propone cerrar la exploración M2 por bajo valor marginal de otra cohorte compacta, reservar las incertidumbres longitudinales y someter la transferencia reversible a aprobación humana, sin saltar a una falsa confirmación.

| Cohorte | Posiciones asignadas | Iniciadas/claims | Entregas completas según registro | Instancias nominales | Tokens confirmados |
|---|---:|---:|---:|---:|---:|
| E01 |18|17|13|6|104178|
| M2 C0/C1/C3 |18|18|15|3|167227|
| M2 C0/C4 |16|16|16|4|166612|
| T21 C0/P1/P4 |12|12|12|4|38347|
| Total |64|63|56|17|476364|

Fuente: [E01](../evidence/E01/T09-paired-analysis-01.md), [M2](../evidence/M2/T13-paired-analysis-v1.md), [C4](../evidence/M2/T17-c4-paired-analysis-v1.md), [T21](../evidence/M2/T22-gemini-T21-campaign-result-11.md) y contadores canónicos. Una posición no ejecutada permanece en denominador. Entrega completa no equivale a conclusión válida; una entrega C4 degradada tiene puntuación cero y T21 tiene todas las obligaciones de evaluación automática NA. Recuento no implica independencia estadística; no combinar efectos, semillas solicitadas ni versiones de backend como repeticiones independientes. Tokens de esta tabla son sólo cohortes, excluyen desarrollo, probes, investigador y usos inciertos. Estimación Gemini total USD0,018261 de USD5 autorizados, sin factura ni costo total comprobado; no se usa el crédito remanente como criterio científico. Fe de erratas en [revisión estratégica](../audits/M2-post-T21-strategic-value-review-2026-12-12.md): 64 asignadas/63 iniciadas, y media no ponderada de Tabla 2 externa 31,64%→41,18% (+9,55 pp), no las cifras previas.

## 2. Perfil de mecanismos y decisión de la puerta M2
| Mecanismo / mapa | Evidencia relevante | Decisión y límites |
|---|---|---|
| P6 N7/N3, relevancia/parada/complejidad | E01 C2 vs C0: tres pares con K/P iguales y +54,51% tokens mediana; faltantes invierten posibles signos. C1 vs C0 no domina; M2 C1 vs C0 pierde K en tres de cuatro pares; C3 vs C1 +11,1 pp K mediana y +19,1% tokens en cinco pares, pero no superior a C0. C4 vs C0 ocho pares: 5 empates, 3 pérdidas K, +5,8% tokens mediana; 0 mejoras. | Evidencia comparativa exploratoria contra imponer ritual de parada/relevancia o paquete rígido en estos casos compactos. No prueba superioridad universal de libertad ni irrelevancia de controles críticos. Mantener C0 como referencia de comparación. |
| P1 N2/N3, asignación | T21 analítica: dependencia de horizonte y demora. Campaña: identificabilidad 1/8 vs 2/8, mejora en un bloque, mediana +7,55% tokens y mismos créditos. | Opción prudencial ante inversión material; no obligación panorámica, no promoción. |
| P2 N1, continuidad | [T20](../evidence/M2/T20-development-result-01.md): sujeto libre recuperó historial y alcanzó 4/4 K, 2/2 P sin notas en un caso de dos sesiones. | Garantizar acceso a evidencia persistente si necesaria, no prescribir forma universal de memoria. Beneficio incremental de estructura pendiente. |
| P3 N5/N6, dirección | Ventanas naturalistas sin exposición real confirmada; evidencia externa heterogénea, falsación específica distinta de auditoría. | Revisión proporcionada ante evidencia incompatible, decisión material o estancamiento corroborado. No frecuencia óptima, auditor permanente ni intervención causal demostrada. |
| P4 N4, verificación | T21 sensibilidad de definitivas sin respaldo 2/8 C0 vs 0/8 P4, mejora en un solo bloque, +7,16% tokens mediana; primario 24/24 NA. Externamente rúbrica de razonamiento mejor no implica mayor exactitud. | Integridad como requisito de conocimiento, procedimiento explícito sólo según impacto; no evidencia suficiente de eficacia incremental del delta. |
| P5 N7, integración | No candidato con señal defendible frente a libre que habilite paquete y ablaciones; integración funcional observacional requiere regresiones esenciales. | No admitir M3. No reemplazar diseñador por paquete presuntamente validado. |

N1/N4 también son habilitantes para observación verificable, no evidencia de que una arquitectura de memoria o auditor cause mejor desempeño. Moderadores pendientes: carga, recuperación, horizonte, dominio, capacidad de modelo, incertidumbre, adversidad, costo y retorno tardío. La heterogeneidad de los resultados compactos no identifica causalmente estos moderadores. No inferir equivalencia estadística, beneficio longitudinal o ausencia de descubrimientos perdidos.

## 3. Tres líneas y reproducibilidad
- Referencia v0.2: entregable acumulativo con alcance, disparadores de decisión y evidencia etiquetada. No tratamiento experimental congelado ni sistema certificado.
- [Observación naturalista](../evidence/M2/T22-naturalistic-sequences-and-decision-rules-02.md): 27 entradas consecutivas, 4 proyectos, 5 episodios, 5 runs/6 jobs públicos verificados; sin exportación real de Chat Monitor ni contraste de exposición a intervenciones. No inferir causalidad.
- Contrastes controlados: prerregistros, análisis y referencias de versiones/huellas en evidencias E01/M2/T21; repositorio privado custodia bancos y trayectorias. No publicar soluciones ni trazas. T21 recuperó 12 terminales y 156 confirmaciones de custodia; ejecución offline y comparadores verificados. El parser falló ante el formato real de todas las entregas; conservar NA, transcripción exclusivamente sensibilidad no estrictamente ciega. No sustituir evaluación científica por éxito técnico ni afirmar réplica independiente.
- Cierre de infraestructura: DiscoveryWorld/Groq no acreditó horizonte; ASB reservado tras intentos de factibilidad; Gemini viable para contraste acotado. No renovar infraestructura sin incertidumbre científica específica. Registros históricos no son bancos nuevos.

## 4. Propuesta de cambios al diseñador (no aplicada)
Conservar misión, evaluación de alternativas existentes, aprobación humana del objetivo, evidencia y resultados negativos, autonomía dentro de permisos, fuente de verdad y recuperación segura, independencia cuando viable y verificación de entrega. El diseñador sigue diseñando y preparando, no ejecuta la investigación completa. Los siguientes cambios son prudenciales y reversibles, informados por evidencia acotada, no una metodología superior demostrada.

### Parche textual propuesto sobre la referencia del 27/11/2026
**§2 — Diseño y aprobación.** Sustituir «Cada hito debe tener criterios de aceptación y una auditoría prevista» por:
> Definí hitos y criterios de aceptación según decisiones científicas y riesgos materiales. Antes de una inversión significativa, identificá qué evidencia distinguiría alternativas y qué resultado cambiaría la decisión. Prevé revisiones de alcance e intensidad proporcionales; no impongas auditorías exhaustivas ni fragmentación cuando no aporten conocimiento o protección relevante. Preservá exploración reversible de valor incierto.

**§3 — Proyecto y GitHub.** Mantener estructura orientativa y fuente única; añadir:
> Agrupá información y archivos cuando no se pierda recuperabilidad ni trazabilidad. Diferenciá registros de ejecución, decisiones científicas y estado vigente. No crees documentos, agentes ni automatizaciones adicionales salvo necesidad concreta. Si se usan sujetos experimentales, separá controles del investigador de instrucciones bajo prueba.

**§4 — Protocolo del investigador.** Sustituir la regla de una unidad rígida y auditoría por hito por:
> Cada activación puede abarcar un bloque coherente de trabajo: elegir la próxima incertidumbre o decisión material, aprovechar evidencia previa y soluciones existentes, agrupar tareas compatibles y paralelizar sólo las independientes con recursos suficientes. Preservá dependencias, controles y evidencias; no conviertas cada operación en un hito. Revisá rumbo cuando evidencia nueva contradiga una hipótesis, una inversión deje de aportar información relevante, aparezca una oportunidad genuina o peligren restricciones. El recordatorio periódico es una salvaguarda opcional, no una medida de progreso. No cambies de rumbo por una alerta sin corroborar. Verificá las afirmaciones materiales con métodos adecuados al dominio, separando observación, inferencia y desconocidos. Al cerrar un bloque, conservá resultados negativos y actualizá el estado tras verificar las escrituras. Detené o reorientá cuando el costo incremental no esté justificado, sin sacrificar exploración razonable.

Mantener aprobación humana para cambios sustantivos, gastos no autorizados, publicación de datos sensibles y modificaciones irreversibles. Conservar revisión material de gates críticos; no eliminar controles de seguridad por falta de señal de C4. No modificar reglas de sujetos bajo estudio para hacerlas iguales al investigador.

**§6 — Verificación y entrega.** Añadir:
> Comprobá que evidencia y evaluador cubran el resultado científico, incluido el formato real de entregas de desarrollo cuando corresponda, antes de congelar criterios. Distinguir validez técnica, resultado científico y capacidades integradas. No presentar simulación documental, pruebas técnicas o estilo de informe como prueba de eficacia. Explicitá qué se verificó y qué queda fuera de alcance.

**Criterio de trabajo.** Añadir:
> Priorizá conocimiento relevante y verificable por recurso, no volumen de actividad, cantidad de commits ni cumplimiento de plantillas. La metodología es adaptable según dominio y evidencia; no afirmar superioridad de un mecanismo sin contraste pertinente.

### Qué NO transferir
No imponer P1/P4 como prompts universales, P2 como esquema de memoria obligatorio, un supervisor periódico permanente, un sistema de puntuación de relevancia, un paquete P5, ni copiar T21 como benchmark general. No reanudar ASR ni modificar labs, Chat Monitor, proyectos activos o referencia congelada. El parche se refiere sólo a la versión histórica disponible; antes de una aplicación autorizada recuperar instrucciones actuales y comparar cambios del titular, sin sobrescribirlos.

## 5. Reapertura y eventual transferencia
Si el titular aprueba cierre exploratorio, congelar esta síntesis y referencia como resultado limitado, mantener repositorio y bancos, dejar P2/P3/P5 y validación longitudinal explícitamente pendientes. No declarar objetivo general cumplido ni pasar M3 por formalidad. Transferencia documental separada: el usuario puede aprobar sólo el parche, sólo cierre o ambos; no implica despliegue. Si se autoriza una evaluación prospectiva, definir versión de control actual, intervención exacta reversible y unidad de observación con exposición real, criterios de conocimiento/costo/continuidad y condiciones de reversión antes de intervenir. El diseño debe evitar que mejoras por instrucciones adicionales se confundan con mayor tiempo, asistencia, cambios de modelo o sesgo de evaluación. Evaluación naturalista documenta exposición y resultados, no atribuye efecto causal; contraste controlado exige tareas representativas, presupuesto comparable, evaluador calibrado y casos inéditos.

Reabrir P2 sólo con recuperación que afecte decisiones posteriores y un rival de historial simple razonable; P3 sólo con compromiso previo, evidencia que permita conservar o cambiar curso, casos de falsa alarma, exposición verificable y costo de revisión; P1/P4 sólo con constructo y medición sustancialmente distintos que puedan cambiar recomendación. M3/M4 sólo con señales incrementales y criterio prospectivo; no repetir por disponibilidad de crédito. Ante imposibilidad de contraste proporcional, conservar resultado inconcluso.

## 6. Revisión final del alcance
- Alineación: parcial; se responde qué no conviene imponer en contextos compactos y se delimita cuándo considerar mecanismos; no se acredita autonomía prolongada.
- Puerta M2: revisión de evidencia incremental, alternativas, costo y descubrimiento realizada; no satisface promoción a M3. Cierre exploratorio recomendado, sujeto a decisión humana de cierre/transferencia, no aceptación confirmatoria.
- Limitaciones: mayoría de comparaciones sintéticas, fallos y faltantes históricos, evaluación no independiente, costo de investigador no medido, incertidumbre de facturación y semilla/modelo, sin intervención longitudinal verificada. El propio proceso incurrió en preparación repetida y error de formato; no confundir corrección y aprendizaje con beneficio de la metodología propuesta.
- Ningún gasto, nuevo job ni inferencia experimental en esta síntesis. No cambiar diseñador, labs ni ASR. Estado único queda pendiente de revisión humana para cierre de alcance o autorización separada de transferencia.
