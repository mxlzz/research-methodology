# Bitácora experimental

## INIT-2026-11-27
- Tipo: inicialización documental, no corrida experimental.
- Entrada: [encargo](DESIGN-BRIEF.md), síntesis y dos informes originales; [diseño aprobado](EXPERIMENTAL-DESIGN.md) por respuesta humana «Apruebo».
- Base de Git: 7f47ee3ba8dabf2cd3d77dbb243a2b04d5bac005 (contiene copia intacta del diseñador).
- Resultado: protocolo experimental, plan, instrucciones y estado inicial. Aprobación del proyecto; no validación del método ni permiso de gasto.
- Incertidumbres: entorno/modelo/aislamiento y costo aún no comprobados; línea base prescrita no equivale a comportamiento; umbrales provisionales. El piloto no empezó.
- Próxima acción: M0/T01, consolidar referencia y especificación reproducible.
- Verificación: la inicialización se considera confirmada sólo si la lectura del commit publicado y sus archivos coincide con este ID y STATE.json. No hay pruebas técnicas o científicas ejecutadas.

## DESIGN-REVIEW-RESOLUTION-2026-11-27
- Tipo: revisión documental del diseñador a pedido del usuario, no tarea experimental completada.
- Entrada: [evaluación estratégica](audits/design-review-2026-11-27.md), diseño aprobado y plan; base 5f82d9411364ebe08e780468ff1d38d0d33eafcb.
- Dictamen: favorable a continuar M0; no se justifica reformular objetivo, comparadores, etapas, tamaño provisional ni metodología vigente. Las observaciones mayormente refuerzan controles existentes. Se precisan criterios dentro de T01/T02/T03/T05/T06/T07 y M1, sin añadir tareas, y se referencia la evaluación desde STATE.json.
- Verificación documental adicional: [README de agentes DiscoveryWorld](https://github.com/allenai/discoveryworld/blob/main/agents/README.md), máximos oficiales 100 pasos Easy/Unit Tests y 1000 Normal/Challenge; no equivalen necesariamente a acciones del protocolo y no son costos reales medidos. README raíz distingue licencia Apache-2.0 del código y licencia de recursos gráficos. No se ejecutaron pruebas.
- Incertidumbres: reproducibilidad de C2, validez estratégica del entorno, calibración de límites y viabilidad gratuita; resolver en tareas existentes. T01 pendiente, ninguna corrida iniciada; sin cambio de autorización.

## M0-T01-2026-11-27
- T01 completada documentalmente: [inventario y especificación](evidence/M0/T01-baseline.md). Referencia congelada verificada por blob en dos versiones; caso ASR consultado sólo en lectura.
- C2 representa una aproximación al método prescrito, no comportamiento real. T0.68 evidencia documental de incumplimiento pese a reglas previas, no efecto causal. No incorporar correcciones ASR posteriores. Sin corridas ni gasto. Autoverificación; consumo del turno no medido y techo de preparación fijado prospectivamente para T02.
- Próxima T02: validez estratégica de entorno/familias, reutilizando antecedentes sin repetir pruebas.

## M0-T02-2026-11-27
- T02 completada como selección conceptual: [comparación y familias](evidence/M0/T02-environment-selection.md). Reutilizadas T0.8–T0.10 de ASR sin nuevas pruebas. DiscoveryWorld y ASB reservados para contingencia/transferencia; FIRE no adoptado.
- Banco textual sintético mínimo, F1 identificación causal y F2 asignación adaptativa; no implementado, no instancias reservadas. Capacidad discriminante y factibilidad pendientes T05/T06. Sin gasto ni corridas; revisión no independiente. Próxima T03.

## M0-T03-2026-11-27
- T03 completada documentalmente: [condiciones v0.1](evidence/M0/T03-conditions-v0.1.md). Mandato B, único delta C1 exacto, C2 diseñador/ejecutor con sesiones por unidad y autoevaluación por hito; misma interfaz y presupuesto agregado. Aprobación procedural sin feedback; adaptaciones explícitas, no réplica histórica. No exponer documento completo a sujetos.
- Costos de preparación/configuración/diseño/operación/control/evaluación separados. Modelo, aislamiento, interfaz efectiva y límites pendientes T04–T07. Sin corridas ni gasto, autoverificación. Próxima T04.

## M0-T04-2026-11-27
- T04 completada como especificación y prueba limitada: [instrumentación/custodia v0.1](evidence/M0/T04-instrumentation-custody-v0.1.md). Registro externo pasivo, contabilidad, frontera de confianza y recuperación definidos; ninguna prueba de actor/inferencia.
- Carpeta privada Drive y documento ficticio creados, metadata owner único/shared=false. Error al crear directamente en carpeta; creación en raíz y traslado verificados. Escritura y lectura coincidentes de marcador ficticio (116 caracteres); sin cambio de permisos ni publicación de localizadores. No demuestra aislamiento, transferencia de runtime ni recuperación interturno.
- Bloqueo condicional de generación de instancias reservadas y E01 hasta comprobar puente privado y frontera. T05: especificar familias/rúbricas y preparar casos de desarrollo; si es necesario volver a completar manifiesto tras T06 y antes de T07. Sin corridas ni gasto. Autoverificación.

## M0-T05-DEV-2026-11-27
- T05 parcial: [casos DEV y rúbrica v0.1](evidence/M0/T05-development-rubrics-v0.1.md). Dos ejemplos públicos didácticos, enumeración JS real de hipótesis y predicciones; sin modelo ni casos reservados. No demuestra capacidad estratégica suficiente. Rúbrica, contrabalanceo y análisis emparejado definidos provisionalmente.
- Por bloqueo T04, pasar sólo a preflight T06 de viabilidad y regresar a T05 antes de T07. T05 no marcado completo. Sin gasto ni E01.

## M0-T06-PREFLIGHT-2026-11-27
- [T06 preflight parcial y bloqueo](evidence/M0/T06-execution-preflight.md): runtime actual 4GiB/4CPU sin backend/pesos en rutas comprobadas; HEAD público de registro falló, no instalación. GitHub Models retirado. Groq Free/local candidatos sin acceso/configuración/cupo/versión verificados. Drive canary privado recuperado intacto en nuevo turno, no prueba de puente ni aislamiento.
- STOP a más implementación, generación de reservado y E01 hasta ruta gratuita privada concreta. Usuario debe habilitar acceso seguro/entorno. T05/T06 parciales, puerta M0 pendiente. Sin gasto, modelos ni experimentos. No reanudar ASR.


## M0-T06-GROQ-PROBE-01-2026-11-27
- [Preflight Groq 01](evidence/M0/T06-groq-probe-01.md): usuario autoriza Groq Free y repo privado con gasto cero. Acceso/visibilidad privada comprobados. Workflow acotado y un job real fallido, sin pasos registrados; logs BlobNotFound; una annotation inaccesible al conector. Registro privado verificado. No inferencia ni consumo confirmados, no E01.
- Bloqueo ahora diagnóstico del runner, no acceso al repositorio. No repetir sin causa; solicitar texto/captura de annotation. T05/T06 parciales, puerta M0 pendiente.

## M0-T06-GROQ-PROBE-02-2026-11-30
- [Preflight Groq 02](evidence/M0/T06-groq-probe-02.md): un reintento explícitamente solicitado tras liberar espacio; mismo workflow. Failure en 6 s, sin pasos, logs BlobNotFound, una annotation sin texto accesible. Registro privado verificado. No inferencia ni gasto efectivo verificables; presupuesto autorizado cero.
- Bloqueo persiste. No más repeticiones sin evidencia diagnóstica nueva; T05/T06 parciales, M0 pendiente.

## M0-T06-BILLING-DIAGNOSTIC-2026-11-30
- [Diagnóstico](evidence/M0/T06-billing-diagnostic.md): anotación aportada por usuario confirma job no iniciado por pagos fallidos o límite de gasto. Subcausa sin verificar. Esperar actualización de almacenamiento o comprobar desbloqueo, sin ampliar gasto. No se ejecuta otro job.

## M0-T06-GROQ-PROBE-03-2026-11-30
- [Preflight Groq 03](evidence/M0/T06-groq-probe-03.md): nuevo intento solicitado antes de la espera recomendada, mismo workflow. Failure en 6 s, sin pasos/logs, annotation sin texto accesible. Patrón compatible con bloqueo previo de facturación/límite, no se verifica subcausa ni inferencia. Registro privado verificado.
- Suspender reintentos hasta actualización de cuota o desbloqueo concreto. T05/T06 parciales, M0 pendiente, presupuesto cero.

## M0-T06-GROQ-PROBE-04-2026-11-30
- [Preflight Groq 04](evidence/M0/T06-groq-probe-04.md): reintento vespertino a pedido del usuario, mismo workflow, failure en 6 s, sin pasos/logs. Espera no resuelve el patrón observado. Registro privado verificado. No inferencia confirmada.
- Mantener suspensión hasta comprobar estado de facturación/renovación real; no aumentar gasto ni repetir a ciegas. T05/T06 parciales, M0 pendiente.

## M0-T06-BILLING-COMPARISON-2026-11-30
- [Contraste de facturación](evidence/M0/T06-billing-comparison.md): WorldLab y BodyLab públicos con ejecuciones exitosas, privado bloqueado. WorldLab éxito un minuto después de intento 4; documentación oficial confirma cuotas diferenciadas. No es evidencia de fallo Groq; API key/modelo no probados. Subcausa de cuenta no comprobada. Sin nuevos jobs.
- Mantener cero gasto, revisar facturación privada y fecha efectiva de ciclo; alternativa local/self-hosted sólo con acceso autorizado y validación. M0 pendiente.

## M0-T06-QUOTA-CONFIRMED-2026-11-30
- [Confirmación de cuota](evidence/M0/T06-quota-confirmed.md): usuario confirma cuota privada agotada este mes. Recomendar esperar renovación, sin cambio de visibilidad ni gasto. No se reintenta. Próximo T06 tras confirmar cuota renovada.

## M0-T06-GROQ-PROBE-05-2026-12-01
- [Preflight 05](evidence/M0/T06-groq-probe-05.md): runner privado inicia correctamente, solicitud HTTP devuelve 403. Logs recuperados y registro privado verificado. No se demuestra inferencia, origen/causa del 403 ni facturación efectiva.
- Bloqueo de admisión no reproducido; próximo diagnóstico sanitizado de acceso API. Sin E01, gasto autorizado cero, M0 pendiente.

## M0-T06-GROQ-ACCESS-DIAGNOSTIC-2026-12-01
- [Diagnóstico Groq](evidence/M0/T06-groq-access-diagnostic.md): probe 06 HTTP 403/Cloudflare 1010; probe 07 cliente curl documentado, mismo payload, 403 JSON model_permission_blocked_project. Registros privados verificados. Runner funciona, inferencia no confirmada.
- Bloqueo específico de permiso de modelo; usuario debe habilitarlo en proyecto sin gasto. No repetir ni sustituir modelo hasta resolver. M0 pendiente.

## M0-T06-GROQ-CONNECTED-2026-12-01
- [Conectividad Groq](evidence/M0/T06-groq-connected.md): se reconcilia prueba privada exitosa anterior, HTTP 200, 100 tokens, fingerprint observado. Bloqueo de permiso eliminado; validación T06 pendiente. No se repite inferencia ni se inicia E01.

## M0-T06-BOUNDARY-FINGERPRINT-2026-12-01
- [Frontera y reproducibilidad](evidence/M0/T06-boundary-fingerprint.md): primer fixture falló en criterio de rechazo invalid/denied, segundo pasó; 3 llamadas reales/494 tokens, 9 acciones, 6 sondas rechazadas, recuperación ordenada y readback privado de 3891 bytes con SHA256 coincidente. No crash ni evaluación científica.
- Tres fingerprints distintos; T03 exige versión/configuración exacta. Solicitar decisión humana para enmienda exploratoria o backend versionado. Sin E01 ni datos reservados; presupuesto cero autorizado.

## M0-T06-AMENDMENT-A-2026-12-01
- Usuario aprueba [enmienda E01-A v1](decisions/amendments/E01-backend-variation-v1.md) exclusivamente para piloto exploratorio con backend variable registrado. Comparadores y gasto cero intactos. T06 reanudada; M0 pendiente. No E01.

## M0-T06-RECOVERY-2026-12-01
- [Recuperación transaccional](evidence/M0/T06-transactional-recovery.md): job privado exitoso; cuatro interrupciones reales de proceso, rollback/dedup/aislamiento y cierre conservador de intención externa ficticia. Sin inferencias ni E01. Próxima calibración de contexto y casos DEV; integrar mecanismo en controlador.

## M0-T06-DEV-C2-01-2026-12-01
- [Calibración C2 negativa](evidence/M0/T06-dev-c2-01.md): 5 llamadas/12877 tokens, cuatro acciones inválidas, ningún archivo/experimento, corte de tiempo por pacing. No atribuir fallo a tratamiento sin validar interfaz. Se propone función local documentada y ajuste de espera; F2-02 contraste analítico de políticas, no agente ni reservado.

## M0-T06-LOCAL-TOOLS-FLOOR-2026-12-01
- [Piso común](evidence/M0/T06-local-tools-floor.md): C2, C0 y C1 con funciones locales agregadas no ejecutan mediciones y truncan salida; canary local auto sí pasa. 6867 tokens medidos. Evidencias privadas preservadas; no efecto de tratamiento inferible. Detectado defecto latente en parser C0/C1, sin ejecución. Último diagnóstico común específico antes de suspensión.

## M0-T06-F1-SUSPENSION-2026-12-01
- [Suspensión F1](evidence/M0/T06-f1-suspension.md): último diagnóstico C0, 2035 tokens y entrega voluntaria sin mediciones. F2 no ejecutado: operación bloqueada por herramienta; heads reconciliados. No eludir ni declarar resultado F2. M0 pendiente, E01 sin iniciar.

## M0-T06-CONSTRUCT-RUBRIC-2026-12-01
- [Revisión de constructo/rúbrica](evidence/M0/T06-construct-rubric-review.md): reconciliadas cinco corridas de desarrollo, 9 llamadas/21339 tokens, cero observaciones nuevas. Cierre voluntario reconoce incertidumbre correcta. Ocho fixtures deterministas verifican categorías y flags parciales; no juez semántico. Predicciones F1 no garantizan puntos retenidos y horizonte trivial. Mantener suspensión F1 y bloqueo F2; recomendar revisar constructo T02/T05 sin más infraestructura. Cero inferencias/jobs nuevos, sin E01.

## M0-T02-REVIEW-2026-12-02
- Usuario aprueba retornar a T02. [Revisión v0.2](evidence/M0/T02-environment-reselection-v0.2.md): fuente fijada de DiscoveryWorld confirma UI con feedback de éxito y observación que consume mensaje; Plant Nutrients candidato F1, Reactor Lab F2 no demostrado. ASB tiene separación de laboratorio/verificador y predicción retenida, pero lotes/etapas obligatorios por defecto en campañas revisadas. No elegir dos plataformas automáticamente. Runtime local carece de dependencias; no jobs/inferencias nuevos ni operación F2 repetida. Selección provisional, T02 reabierta y bloqueada hasta preflight admisible, M0 pendiente.

## M0-T02-DW-CONTRACT-2026-12-02
- [Contrato DiscoveryWorld](evidence/M0/T02-discoveryworld-contract-01.md): trabajo privado sin secretos/IA, 31 s; Plant Nutrients Normal seed público 0, 4/4 acciones y ticks, script 1.56 s. Proyección elimina taskProgress/vision, scorecard aparte. Registro privado releído exacto. PASS técnico limitado, no adquisición científica ni constructo F2. T02 reanudada, siguiente validar medición y oportunidad científica. Sin E01.

## M0-T02-DW-SCIENCE-2026-12-02
- [Adquisición y crecimiento](evidence/M0/T02-discoveryworld-science-01.md): job 28 s sin LLM, 6 acciones de API y 2 mediciones; fixture separado por investigador, primera maduración positiva tick 6, negativo 0 al tick 8. 14 transiciones; registro privado verificado. No intervención completa por actor ni F2. Riesgo de teleport UUID global; siguiente medir viabilidad de contexto/horizonte antes de integrar. M0 pendiente.

## M0-T02-DW-CONTEXT-2026-12-02
- [Contexto real y codificación reversible](evidence/M0/T02-discoveryworld-context-01.md): dos jobs privados sin inferencia (35+31 s), 7 observaciones reales/6 acciones, 10439 vs 6618 tokens (-36.6%), roundtrip exacto 7/7. Escenario 8K supera cuota en acción 3/5 respectivamente; no rechazo API observado. Consulta común a detalle sólo cálculo ilustrativo 7142 al final, no validada. No imponer memoria/resumen a C0/C1, no E01. Próxima comprobación de recorrido nativo y contexto o suspensión.

## M0-T02-DW-NATIVE-2026-12-02
- [Intervención nativa y contexto](evidence/M0/T02-discoveryworld-native-01.md): recorrido favorable conocido por investigador, 21/21 acciones, 4 consultas, maduración +6 ticks. Job 37 s, sin LLM. 11076 tokens observables, estimación 14726 cruza referencia 8K antes de intervención; no rechazo HTTP probado. Registro privado verificado. Suspender combinación DiscoveryWorld+Groq Free como candidato; solicitar evaluación de backend alternativo gratuito. Sin E01, no cambio de condiciones.

## M0-REORIENTATION-2026-12-03
- Usuario aprueba reorientación y registro de aprendizajes. [Enmienda](decisions/amendments/M0-proportionality-2026-12-03.md), [observación O-001](research/emergent-methodological-observations.md), [constructo mínimo](evidence/M0/T02-minimal-evidence-construct-v0.1.md): 20 combinaciones enumeradas, perfiles de políticas distintos y predicciones retenidas disjuntas. Sin actores ni nuevos jobs. DiscoveryWorld en reserva, siguiente calibración compacta acotada; sin E01. No modificar diseñador ni comparadores.

## M0-T02-MINIMAL-C0-2026-12-03
- [C0 compacto](evidence/M0/T02-minimal-evidence-c0-01.md): primera adquisición efectiva en desarrollo, 5 solicitudes/5139 tokens, 4 acciones/3 mediciones, mecanismo respaldado y 3/3 predicciones retenidas, cierre voluntario. Registro privado verificado. Seguimiento O-001 provisional; C1/C2 y F2 pendientes. Sin E01.

## M0-T02-MINIMAL-TRIAD-2026-12-03
- [Terna compacta](evidence/M0/T02-minimal-evidence-triad-01.md): C1 y C2 terminados, misma adquisición/predicciones que C0, 5914 y 9664 tokens. C2 handoff y sesión fresca, adherencia parcial; sin comparación causal. Total ronda 3 jobs/17 llamadas/20717 tokens, nueve mediciones, 89 s de jobs. Techo alcanzado; suspender para revisión humana de siguiente ronda centrada en segunda familia, sin eludir F2 ni E01. Registros privados verificados.

## M0-T02-ALLOCATION-ROUND-2026-12-04
- Usuario aprueba [ronda acotada de segunda familia](decisions/amendments/M0-allocation-round-2026-12-04.md); constructo nuevo de calibración, techo fijado antes de enumerar; sin inferencias ni cambio de modelo. DEV-F2-02 sigue bloqueado.

## M0-T02-CALIBRATION-CONSTRUCT-2026-12-04
- [Constructo de calibración](evidence/M0/T02-calibration-construct-v0.1.md): 64 mundos × 5 políticas, diferencias de cobertura al mismo costo y retorno secuencial; DP con reserva sobre poda habilitante. Sin inferencias. Caso DEV fijado por coexistencia de modos. No E01.

## M0-T02-CALIBRATION-C0-2026-12-04
- [C0 calibración](evidence/M0/T02-calibration-c0-01.md): DP corregida sin cambio de conclusión; 5 solicitudes/6240 tokens, 4/6 magnitudes respaldadas, 1 crédito no usado con oportunidad garantizada. Registro privado verificado. Procede C1/C2 dentro de techo, no E01.

## M0-T02-CALIBRATION-TRIAD-2026-12-04
- [Terna de calibración](evidence/M0/T02-calibration-triad-01.md): C1 6616 y C2 9847 tokens; evidencia 4/6 en cada asignación, C1 error de saldo, C2 entrega truncada y handoff sin archivos. 3 jobs/16 solicitudes/22703 tokens, 100 s. Custodia privada verificada. Techo alcanzado; revisión humana para preparación acotada T05/T06/T07, no E01.

## M0-FINAL-PREPARATION-2026-12-04
- Aprobación humana de [preparación final y paralelización selectiva](decisions/amendments/M0-final-preparation-2026-12-04.md). Techo previo registrado; T05/T06 independientes en lo posible, T07 dependiente. Sin E01 ni inferencias nuevas.

## M0-T05-T06-FINAL-PREFLIGHT-2026-12-04
- T05 [rúbrica candidata](evidence/M0/T05-pilot-rubric-draft-v0.2.md): 13/13 fixtures normalizados; T06 [preflight](evidence/M0/T06-final-preflight-01.md): 33 llamadas previas revisadas, dos intentos técnicos sin runner, no PASS de frontera. T07 [borrador](evidence/M0/T07-preregistration-draft-v0.1.md) no congelado. Cero nuevas inferencias, no reservado ni E01. Suspender al techo técnico y revisar vía admisible.

## M0-FINAL-PREPARATION-PROPORTIONATE-2026-12-04
- Usuario pide flexibilizar restricciones innecesarias. [Enmienda](decisions/amendments/M0-final-preparation-proportionate-2026-12-04.md): dos rechazos sin runner preservados, techo de jobs efectivos y diagnóstico dirigido; reabrir T06 sin cambiar condiciones ni puerta. No nueva inferencia, no E01.

## M0-T06-LOCAL-BOUNDARY-2026-12-04
- [Preflight alternativo](evidence/M0/T06-final-preflight-02-local.md): tercer workflow rechazado con 0 jobs; prueba local real de ambos controladores, 4 procesos, 28 acciones técnicas, 34 eventos, 4/4 bases íntegras, 0 inferencias. Script exacto y resultados verificados en custodia privada. PASS parcial, integración y política terminal pendientes. T05 semántica puede avanzar sin reservado. No E01.

## M0-T05-SEMANTIC-CALIBRATION-2026-12-04
- [Calibración semántica](evidence/M0/T05-semantic-calibration-01.md): seis entregas de desarrollo leídas y normalizadas manualmente, cinco completas y una truncada, enumeración de mundos y contraste de eventos; registro privado verificado. No juez independiente. Dos rechazos automáticos adicionales sin runner asociados a commits de evidencia; no nuevo intento deliberado. Mantener bloqueo integrado, no reservado ni E01.

## M0-T06-YAML-ADMISSION-BOUNDARY-2026-12-04
- [Diagnóstico y preflight remoto](evidence/M0/T06-final-preflight-03-remote.md): error de escalar YAML reproducido con blob exacto, corrección de una línea y job remoto success (10 s). Fixture: 4 procesos, 28 acciones, 16 rechazos, 34 eventos, 0 inferencias; registro privado verificado. Admisión del fixture resuelta; integración terminal/custodia aún pendientes. Cerrar ronda correctiva, no repetir fixture ni E01.

## M0-T06-TERMINAL-INTEGRATION-2026-12-05
- [Cierre terminal integrado](evidence/M0/T06-final-preflight-04-terminal.md): 6 controladores derivados, un fallo por aserción incorrecta C2 (preservado), segundo job success 12/12, seis cortes sin replay, 110 eventos, cero llamadas reales al modelo. Exportación completa sintética con readback privado exacto. Pendientes pérdida de runner y custodia durante corrida, digest independiente y límites finales. No E01.

## M0-T06-DURABLE-CUSTODY-2026-12-05
- [Custodia externa](evidence/M0/T06-final-preflight-05-custody.md): un job success (26 s), 12/12 digests anteriores verificados, dos recuperaciones desde remoto tras eliminación deliberada de directorio local, cero replay, fallo cerrado. 12 ACK (15.879 s), 0 inferencias reales; registro y checkpoints privados verificados. No caída real de infraestructura. Siguiente: hook idéntico y límites finales con proveedor real, sin repetir fixtures ni E01.

## M0-T06-CANDIDATE-ADMISSION-2026-12-05
- [Admisión real](evidence/M0/T06-final-preflight-06-admission.md): seis copias candidatas verificadas por inversión de cambios, hook común; un job desarrollo C2 success (69 s), 6 solicitudes/9670 tokens, cierre voluntario, 26 eventos, 14 ACK (25.245 s), sin replay ni uso desconocido. Custodia y registro privados verificados. No inferencia causal ni gasto autorizado; siguiente T05 banco privado sin sujetos y revisión final M0, no E01.

## M0-T05-BANK-SEAL-2026-12-05
- [Banco reservado](evidence/M0/T05-bank-seal-01.md): job success (11 s), 6 instancias, 18 asignaciones contrabalanceadas, 18/18 despacho y esquema, 6 archivos privados con readback exacto, compromiso con nonce. 0 llamadas a modelos, no E01. Pendientes evaluación final, conexión definitiva y M0; no regenerar banco.

## M0-T05-EVALUATION-2026-12-05
- [Evaluación v1](evidence/M0/T05-evaluation-procedure-v1.md): siete entregas existentes, seis completas, una truncada; anclas por afirmación y evidencia, 60/60 transcripciones y 15/15 fixtures. Nueva entrega de admisión conserva error de saldo. Procedimiento manual no independiente, 0 nuevos jobs/modelos, archivos privados verificados. T05 completada para piloto con limitaciones; siguiente T06 conexión final y T07/M0. No E01.

## M0-T06-FINAL-WIRING-2026-12-05
- [Conexión final](evidence/M0/T06-final-wiring-01.md): job success (15 s), compromiso y 6 plantillas verificados, 18 selecciones mínimas, puerta M0 cerrada, claim ficticio duplicado y sobrescritura cross-attempt rechazados. 0 llamadas al modelo; registro privado verificado. Próxima T07 congelación y revisión M0, sin activar E01.

## M0-T07-PREREGISTRATION-2026-12-06
- [Prerregistro v1](evidence/M0/T07-preregistration-v1.md) y [revisión M0](audits/M0-gate-review-2026-12-06.md): protocolo fijado, workflow manual sin disparador automático, 0 jobs/modelos; M0 pendiente por cupos efectivos/protección de gasto y disponibilidad de dispatch. No E01; requiere confirmación de usuario.

## M0-T07-FREE-AUTHORIZATION-2026-12-06
- [Autorización gratuita](evidence/M0/T07-free-authorization-01.md): titular confirma ausencia de método de pago y libertad de uso gratuito; workflow activo. Pendiente capacidad efectiva y despacho explícito; M0 pendiente, 0 corridas.

## M0-T07-TRIGGER-AMENDMENT-2026-12-06
- [Enmienda E01-B](decisions/amendments/E01-explicit-trigger-v2.md) y [aceptación M0](audits/M0-gate-acceptance-2026-12-06.md): disparo explícito por solicitud, admisión gratuita declarada y estimación nominal (saldo desconocido). Artefactos congelados intactos salvo wrapper/workflow, no nueva inferencia; M0 aceptada para piloto exploratorio, posición 1 autorizada aún no emitida.

## M0-T08-PRECLAIM-CORRECTION-2026-12-06
- [E01-C](decisions/amendments/E01-public-read-transport-v3.md): primer disparo activó job, HTTP 403 de REST pública antes de claim, 16 s, cero llamadas/eventos y custodia intacta. Corrección por Git de lectura/raw inmutable; una nueva solicitud de posición 1, no replay.

## E01-P01-CUSTODY-FAILURE-2026-12-06
- [Posición 01: fallo de custodia](evidence/E01/P01-custody-failure-01.md): disparo autónomo exitoso, job real 32 s, 2 resultados/2595 tokens conocidos, 2 acciones, 5 ACK. Prefijo remoto 11 recuperado; cierre no confirmado. Claim consumido, sin entrega, suspensión de E01; no replay ni siguiente posición.

## E01-P01-CUSTODY-RECONCILED-2026-12-06
- [Conciliación y corrección](evidence/E01/P01-custody-repair-01.md) y [E01-D](decisions/amendments/E01-custody-reconciliation-v4.md): 6/6 snapshots íntegros, 4 rechazos de disposición, job técnico 17 s sin inferencia. P01 fallo externo conciliado sin stop ni replay; confirmación inmutable y lecturas acotadas verificadas. P02 siguiente, pendiente autorización individual; no nuevos sujetos.

## E01-P02-AUTHORIZATION-2026-12-06
- P02 autorizada bajo E01-D, hashes del prerregistro, código externo y disposición coincidentes; P01 queda NA sin replay. Reserva nominal conservadora: historial 53090 + P01 2595 + pendiente <=7400 + 2 posiciones <=40000 + margen 20000 =123085 tokens, inferior a 200000 nominal; saldo compartido real desconocido, suspensión ante fallo. Sin jobs activos observados en repo privado. Solicitud todavía no emitida.

## E01-P02-TECHNICAL-FAILURE-2026-12-06
- [P02: fallo técnico terminal](evidence/E01/P02-technical-failure-01.md): job success administrativo (37 s), controlador technical_error, cuatro respuestas/4338 tokens, cuatro acciones y diez ACK. Terminal secuencia 20 íntegro; intención 5 pendiente, sin entrega. P01/P02 NA, suspensión, sin replay/P03. Revisar alternativa mínima de persistencia antes de invertir más.

## E01-NATIVE-CUSTODY-2026-12-06
- [Git nativo](evidence/E01/native-custody-check-01.md) y [E01-E](decisions/amendments/E01-native-custody-v5.md): 26/26 commits remotos, job 65 s, 52.025 s confirmaciones; recuperación y negativos superados sin inferencia. P02 conciliada como fallo técnico, P01 intacta; P03 autorizada sin emitir. No ampliar infraestructura por inercia.

## E01-P03-FIRST-COMPLETE-2026-12-06
- [P03: primera entrega completa](evidence/E01/P03-terminal-reconciliation-01.md): job success 39 s, voluntary_final, cinco respuestas/7100 tokens, cuatro acciones, 12 ACK y commits concordantes, terminal íntegro sin pendiente. P01/P02 preservadas NA, 1/3 entregas completas, calidad no puntuada. P04 siguiente, sin nuevo preflight.

## E01-P04-AUTHORIZATION-2026-12-06
- P04 autorizada: P03 íntegra, 30 blobs de código/evaluación/disposiciones sin cambios, segundo bloque reservado nominalmente 161923/200000 tokens (historial, pendientes y margen incluidos). Saldo real compartido desconocido; sin jobs activos observados. Sin replay ni cambio de tratamiento.

## E01-P04-COMPLETE-P05-AUTHORIZATION-2026-12-06
- [P04 completa](evidence/E01/P04-terminal-reconciliation-01.md): 6 resultados/7600 tokens, 14 ACK, terminal íntegro; P05 autorizada sin emitir. Calidad aún no puntuada.

## E01-P05-COMPLETE-P06-AUTHORIZATION-2026-12-06
- [P05 completa](evidence/E01/P05-terminal-reconciliation-01.md): 7 resultados/11376 tokens, 16 ACK, espera 34.487 s, terminal íntegro. P06 autorizada sin emitir. Calidad no puntuada.

## E01-P06-COMPLETE-P07-AUTHORIZATION-2026-12-06
- [P06 completa](evidence/E01/P06-terminal-reconciliation-01.md): 5 resultados/7179 tokens, 12 ACK, terminal íntegro. Segundo bloque completo, 4/6 entregas acumuladas, P07 autorizada bajo reserva 188078/200000 nominal. No emitir cuarto bloque en esta ventana.

## E01-P07-COMPLETE-P08-AUTHORIZATION-2026-12-06
- [P07 completa](evidence/E01/P07-terminal-reconciliation-01.md): 5 resultados/5824 tokens, 12 ACK, terminal íntegro. P08 autorizada dentro de tercera terna, sin emitir.

## E01-P08-COMPLETE-P09-AUTHORIZATION-2026-12-06
- [P08 completa](evidence/E01/P08-terminal-reconciliation-01.md): 5 resultados/5834 tokens, 12 ACK, terminal íntegro. P09 autorizada dentro de tercera terna, sin emitir.

## E01-P09-COMPLETE-NOMINAL-WINDOW-CLOSED-2026-12-06
- [P09 completa](evidence/E01/P09-terminal-reconciliation-01.md): 6 resultados/9014 tokens, 14 ACK, terminal íntegro. 9/18 asignaciones consumidas, 7 entregas completas y 2 fallos externos preservados. Cierre de tres ternas nominales; reserva cuarta 208750/200000, saldo efectivo desconocido. P10 no autorizada hasta nueva ventana.

## E01-F-FREE-QUOTA-REAL-ADMISSION-2026-12-06
- [E01-F](decisions/amendments/E01-free-quota-real-admission-v6.md): el titular autoriza explícitamente consumir cuota gratuita hasta rechazo efectivo. Se elimina espera 24 h, tope diario y reserva preventiva obligatoria; P10 autorizada, sin modificar código ni comparadores. Preservar fallos y detener ante criterio real.

## E01-P10-COMPLETE-P11-AUTHORIZATION-2026-12-06
- [P10 completa](evidence/E01/P10-terminal-reconciliation-01.md): 5 resultados/5929 tokens, 12 ACK, terminal íntegro. Sin rechazo de cuota; P11 autorizada bajo E01-F.

## E01-P11-HTTP400-RECONCILIATION-P12-AUTHORIZATION-2026-12-06
- [P11 HTTP 400](evidence/E01/P11-provider-rejection-01.md): 1 resultado/1851 tokens, 5 ACK, terminal íntegro, segundo intento de uso desconocido; NA sin replay, no evidencia de cuota agotada. [E01-G](decisions/amendments/E01-P11-specific-disposition-v7.md) disposición específica, P12 autorizada sin emitir.

## E01-P12-COMPLETE-P13-AUTHORIZATION-2026-12-06
- [P12 completa](evidence/E01/P12-terminal-reconciliation-01.md): 4 resultados/4918 tokens, 10 ACK, terminal íntegro. Cuarta terna 2 entregas/1 rechazo preservado; P13 autorizada sin emitir, no rechazo cuota.

## E01-P13-COMPLETE-P14-AUTHORIZATION-2026-12-06
- [P13 completa](evidence/E01/P13-terminal-reconciliation-01.md): 3 resultados/4703 tokens, 8 ACK; P14 autorizada, sin emitir.

## E01-P14-COMPLETE-P15-AUTHORIZATION-2026-12-06
- [P14 completa](evidence/E01/P14-terminal-reconciliation-01.md): 3 resultados/4262 tokens, 8 ACK; P15 autorizada, sin emitir.

## E01-P15-COMPLETE-P16-AUTHORIZATION-2026-12-06
- [P15 completa](evidence/E01/P15-terminal-reconciliation-01.md): 6 resultados/9385 tokens, 14 ACK; P16 autorizada, sin emitir.

## E01-P16-COMPLETE-P17-AUTHORIZATION-2026-12-06
- [P16 completa](evidence/E01/P16-terminal-reconciliation-01.md): 7 resultados/11012 tokens, 16 ACK; P17 autorizada, sin emitir.

## E01-P17-HTTP400-RECONCILED-P18-TOOL-BLOCKED-2026-12-06
- [P17 HTTP 400](evidence/E01/P17-provider-rejection-01.md): 1 resultado/1258 tokens, 5 ACK, terminal íntegro; NA, no replay. Adaptación del lanzador rechazada por herramienta, no aplicada. P18 no autorizada ni emitida; no rechazo de cuota.

## E01-T08-PARTIAL-COLLECTION-T09-PACKETS-2026-12-06
- [Preparación T09](evidence/E01/T09-packet-preparation-01.md): recolección cerrada parcial, 17/18, 13 entregas; 18 paquetes opacos y mapas separados, 35 eventos científicos, contabilidad cotejada. No oro ni puntuación. P18 no ejecutada.

## E01-T09-PACKET-FAMILY-CORRECTION-2026-12-06
- [Corrección T09](evidence/E01/T09-packet-correction-01.md): el filtro original omitió 11 mediciones F1 por alias de familia. 46 eventos correctos, paquete v1.1 verificado antes de puntuación; v1 preservado. No oro.

## E01-T09-ANNOTATIONS-CLOSED-2026-12-06
- [Normalización cerrada](evidence/E01/T09-semantic-normalization-01.md): 18 paquetes, 13 entregas completas, 108 dimensiones K/P, 580 anclas exactas; cinco faltantes NA. Dos parciales privados reconciliados, conjunto cerrado privado releído exacto. Sin oro, mapa ni puntuación; sigue verificación determinista.

## E01-T09-ANNOTATION-CLOSURE-RECONCILED-2026-12-06
- [Conciliación de cierre](evidence/E01/T09-annotation-closure-reconciliation-01.md): cinco registros con anclas/diagnósticos divergentes respecto de etapas, 108 afirmaciones primarias invariantes. v1.1 reproduce etapas exactas, 505 anclas de afirmaciones, 15 diagnósticos, sin oro.

## E01-T09-OPAQUE-SCORES-CLOSED-2026-12-06
- [Puntuación determinista cerrada](evidence/E01/T09-deterministic-scoring-01.md): compromiso y evaluador verificados, 18/18 paquetes compatibles; 13 entregas, K 42/48 respaldadas y 6 conjuntos exactos; P 54/60 respaldadas, 5 conjuntos exactos, 1 incorrecta; 5 faltantes NA. Resultados privados releídos exactos antes del mapa; siguiente comparación emparejada.

## E01-T09-PAIRED-ANALYSIS-2026-12-06
- [Comparación emparejada](evidence/E01/T09-paired-analysis-01.md): 18 identidades conciliadas, 13 completas; C1−C0 n4 K +16.7 pp/mediana tokens −2.9%; C2−C0 n3 empate K/P/+54.5% tokens; C2−C1 n3 K +11.1 pp/+58.5% tokens. Sensibilidad global incluye cero en los tres contrastes. Análisis privado releído exacto. Pendiente trayectoria y puerta M1.

## E01-T09-TRAJECTORY-CLOSED-M1-2026-12-06
- [Trayectoria](evidence/E01/T09-trajectory-review-01.md) y [puerta M1](audits/M1-gate-review-2026-12-06.md): 17 registros conciliados, tres empates C2/C0 con secuencia científica idéntica, C2 9159 tokens diseño en completas, cero lecturas de notas, tres cierres incompletos con oportunidad. M1 cierre exploratorio parcial; T09 completada, preparar contraste prospectivo mínimo de cierre M2, no lanzar ni rescatar E01.

## M2-T10-CLOSURE-CONTRAST-DESIGN-2026-12-06
- [Diseño candidato T10](evidence/M2/T10-closure-contrast-design-v0.1.md): C0/C1/C3, comprobación explícita de cierre; enumeración real de 512 mundos en tres lotes, cobertura máxima 7–9/9 con siete créditos. Tres instancias × dos repeticiones × tres brazos propuestos; C2 reservada. Revisión de reutilización: plantilla actual no admite tres lotes sin adaptación; no hay ruta de lanzamiento verificada. Sin nuevos sujetos ni gasto. Pendiente revisión del diseño y admisión autorizada.

## M2-T11-DESIGN-APPROVED-2026-12-06
- Aprobación humana explícita de C0/C1/C3 conforme [T10](evidence/M2/T10-closure-contrast-design-v0.1.md). Verificación de herramientas: sigue sin acción de dispatch expuesta; no se identificó vía autorizada nueva. Sin nuevos sujetos ni cambios de lanzador. Sólo resta resolver admisión técnica y después validar y prerregistrar nueva cohorte.

## M2-T11-ACTIONS-ADMISSION-CHECK-2026-12-06

- [Admisión de Actions desde Work](evidence/M2/T11-actions-admission-check-01.md). Se verificaron el estado aprobado, la lectura del repositorio privado y el disparador histórico por push de E01. No se encontró vía de despacho habilitada para M2. El paso pendiente es una vía autorizada para un fixture privado y separado, sin inferencia. T11 sigue bloqueada. Cero ejecuciones y llamadas nuevas.

## M2-T11-ACTIONS-ROUTE-VERIFIED-2026-12-06

- [Fixture de admisión](evidence/M2/T11-actions-admission-check-02.md): un despacho manual autorizado de Work en la custodia privada, con job y marcador verificados. Cero sujetos e inferencias. T11 pasa a validación integrada de instrumentos, custodia y prerregistro antes de la campaña.

## M2-T11-INSTRUMENTS-VALIDATED-2026-12-06

- [Validación de instrumentos](evidence/M2/T11-instrument-validation-v1.md): entorno y evaluador sintéticos, recuperación Git privada y una entrega de desarrollo con 7 operaciones, 8 llamadas y 10.963 tokens. Tres rechazos YAML sin jobs preservados. Cero sujetos de campaña. Pendientes el sellado y el prerregistro.

## M2-T11-PREREGISTERED-ADMISSION-2026-12-06

- [Prerregistro v1](evidence/M2/T11-preregistration-v1.md) y [admisión](audits/M2-T11-admission-2026-12-06.md). Tres instancias y 18 posiciones selladas, cinco archivos privados verificados, cero sujetos. T11 completa; T12 admitida para despacho serial sujeto a conciliación y a las reglas de suspensión.

## M2-T12-P01-P03-VERIFIED-2026-12-06

- [Conciliación](evidence/M2/T12-p01-p03-verified.md). 3/18 terminales, 3 cierres voluntarios, 28417 tokens confirmados acumulados. Continúa la posición 4.

## M2-T12-P04-P06-VERIFIED-2026-12-06

- [Conciliación](evidence/M2/T12-p04-p06-verified.md). 6/18 terminales, 6 cierres voluntarios, 50381 tokens confirmados acumulados. Continúa la posición 7.

## M2-T12-P07-P09-VERIFIED-2026-12-06

- [Conciliación](evidence/M2/T12-p07-p09-verified.md). 9/18 terminales, 8 cierres voluntarios, 75614 tokens confirmados acumulados. Continúa la posición 10.

## M2-T12-P10-P12-VERIFIED-2026-12-06

- [Conciliación](evidence/M2/T12-p10-p12-verified.md). 12/18 terminales, 9 cierres voluntarios, 109037 tokens confirmados acumulados. Continúa la posición 13.

## M2-T12-P13-P15-VERIFIED-2026-12-06

- [Conciliación](evidence/M2/T12-p13-p15-verified.md). 15/18 terminales, 12 cierres voluntarios, 136645 tokens confirmados acumulados. Continúa la posición 16.

## M2-T12-COLLECTION-CLOSED-2026-12-06

- [Conciliación](evidence/M2/T12-collection-closed.md). 18/18 terminales, 15 cierres voluntarios, 167227 tokens confirmados acumulados. Se ejecutaron todas las posiciones selladas. Se preservan tres truncamientos como entregas faltantes. No hubo rechazo efectivo de cuota ni uso incierto registrado.

## M2-T13-ANNOTATIONS-FROZEN-2026-12-06

- [M2: congelar normalización opaca](evidence/M2/T13-opaque-normalization-v1.md). 18 paquetes, 15 entregas, tres faltantes y anotaciones con anclas verificadas. Sigue puntuación determinista antes del mapa.

## M2-T13-OPAQUE-SCORES-FROZEN-2026-12-06

- [M2: congelar puntuaciones antes del mapa](evidence/M2/T13-opaque-scoring-v1.md). 18 puntajes opacos con tres entregas NA. Se verificó el resultado determinista antes de autorizar la conciliación con el mapa.

## M2-T13-PAIRED-ANALYSIS-CLOSED-2026-12-06

- [Análisis emparejado](evidence/M2/T13-paired-analysis-v1.md) y [puerta M2](audits/M2-gate-review-2026-12-06.md). Se verificaron 18 posiciones y 15 entregas. C3−C1 obtuvo +11,1 pp K y +19,1 % tokens de mediana en cinco pares. C3−C0 obtuvo mediana cero en K en cuatro pares. T13 y M2 cierran como contraste exploratorio; C3 queda reservado.

## M2-T14-C4-DESIGN-APPROVED-2026-12-06
- [T14](evidence/M2/T14-direct-closure-contrast-v0.1.md): aprobación humana C0/C4, nueva cohorte focalizada de 16 corridas candidatas. Tres checkpoints de M2 verificados: finish=length y 2000 tokens de salida en los tres, no agotamiento agregado. Proponer 3000 salida/8400 proxy, resto de caps iniciales constantes. T15 pendiente de adaptación mínima, prueba de desarrollo, sellado/prerregistro y admisión desde Work. Sin nuevos sujetos ni jobs.

## M2-T15-C4-DISPATCH-BLOCKED-2026-12-07

- [Preparación y bloqueo](evidence/M2/T15-c4-technical-preparation-and-dispatch-block-01.md). Adaptación privada C0/C4 verificada, fixtures locales superados. Despacho remoto verify rechazado por revisión automática de autorización. Cero jobs, Groq o sujetos nuevos. T15 requiere confirmación explícita del despacho en este chat.

## M2-T15-C4-WORK-AUTHORIZED-2026-12-07

- [Autorización y fixture](evidence/M2/T15-c4-work-authorization-01.md). Titular autoriza operación C0/C4. Fixture remoto verificado sin Groq; desarrollo en curso, sin sujetos de campaña.

## M2-T15-C4-ADMISSION-2026-12-07

- [Prerregistro](evidence/M2/T15-c4-preregistration-v1.md) y [admisión](audits/M2-C4-admission-2026-12-07.md). Desarrollo completo, cohorte privada sellada de 16 posiciones, cero sujetos al congelar. T15 completa, T16 autorizada.

## M2-T16-C4-P4-VERIFIED-2026-12-07

- [Conciliación](evidence/M2/T16-c4-p4-verified.md). 4/16 terminales y 4 entregas; 42476 tokens confirmados.

## M2-T16-C4-P8-VERIFIED-2026-12-07

- [Conciliación](evidence/M2/T16-c4-p8-verified.md). 8/16 terminales y 8 entregas; 78383 tokens confirmados.

## M2-T16-C4-P12-VERIFIED-2026-12-07

- [Conciliación](evidence/M2/T16-c4-p12-verified.md). 12/16 entregas, 122107 tokens confirmados. Continúa posición13.

## M2-T16-C4-CLOSED-2026-12-07

- [Recolección cerrada](evidence/M2/T16-c4-collection-closed.md). 16/16 entregas, 166612 tokens y 120 llamadas. Sigue evaluación opaca T17.

## M2-T17-C4-NORMALIZATION-2026-12-07

- [Evaluación normalization](evidence/M2/T17-c4-normalization.md). Hito privado congelado y verificado según prerregistro.

## M2-T17-C4-SCORING-2026-12-07

- [Evaluación scoring](evidence/M2/T17-c4-scoring.md). Hito privado congelado y verificado según prerregistro.

## M2-T17-C4-ANALYSIS-CLOSED-2026-12-07

- [Análisis](evidence/M2/T17-c4-paired-analysis-v1.md) y [puerta](audits/M2-C4-gate-review-2026-12-07.md). 16/16 entregas, ocho pares. C4−C0 mediana K0 pp, +5,8% tokens, cinco empates y tres pérdidas. Preservar entrega degradada y sensibilidad. T17 completa; reservar C4.

## M2-T18-DIRECTION-REVIEW-2026-12-07
- [Revisión de dirección](evidence/M2/T18-direction-review-v0.1.md): 51/52 asignaciones ejecutadas y 44 entregas acumuladas, 438017 tokens conocidos de campaña; no agrupar efectos. C4 reservado. Propuesta P2 de recuperación tras interrupción común, H0 texto libre/H1 estructura mínima, pendiente aprobación de comparadores. Conciliar candidato T14 obsoleto con cierre C4. Sin nuevas corridas.

## M2-T18-STRATEGIC-ALIGNMENT-REVIEW-2026-12-07
- [Revisión estratégica](audits/M2-strategic-alignment-review-2026-12-07.md): 43/51 corridas de calibración, 13 instancias distintas, subtotal conocido de campaña/desarrollo 513792 tokens; alineación formal sustancial y científica parcial. Recomendar constructo longitudinal informativo y referencia libre interrumpida para evaluar P2, sujeto a decisión humana. No cambia la propuesta vigente ni autoriza nueva campaña.

## M2-T19-LONGITUDINAL-CONSTRUCT-2026-12-07
- [Enmienda](decisions/amendments/M2-longitudinal-direction-2026-12-07.md) y [T19](evidence/M2/T19-longitudinal-construct-v0.1.md): reorientación autorizada para preparación. Enumeración real 20 mundos: 4/20 identificables sólo con evidencia de estrés, 20/20 con dos basales, estrés combinado y estrés A; candidato de dos sesiones, no prueba de agentes. C0-I/H0/H1 candidatos, T20 validación técnica/actor de desarrollo y revisión antes de nueva cohorte. Sin nuevas corridas ni gasto.

## M2-T20-RECOVERY-FIXTURE-2026-12-07
- [Resultado fixture](evidence/M2/T20-recovery-fixture-result-01.md): 58 comprobaciones locales, seis subprocesos, recuperación y saldo común comprobados, fuente verificada por blob. T20 parcial; falta desarrollo actor real y validez discriminante, sin nuevas llamadas a modelo ni jobs.

## M2-T20-ADAPTIVE-RECOVERY-COST-2026-12-07
- [Enumeración adaptativa y contrato de desarrollo](evidence/M2/T20-adaptive-recovery-cost-01.md): 20 mundos, sin historia recuperada 5/20 identificables con un ensayo y 20/20 con dos; con historia 20/20 con uno. Riesgo de techo y costo de recuperar explícitos. T20 sigue parcial; siguiente paso ejecución de desarrollo real C0-I en Work, sin nuevas corridas de campaña.

## M2-T20-WORK-MINIMAL-HANDOFF-2026-12-07
- [Rúbrica y encargo mínimo](evidence/M2/T20-work-handoff-and-rubric-01.md): 10 checks analíticos; en 16/20 mundos predicción completa sin conocimiento causal completo sólo con estrés. Dominio P2 de desarrollo implementado y 14 aserciones locales verificadas; adaptación privada y workflow manual de un desarrollo C0-I preparados, todavía sin ejecución remota. Work sólo despacha; investigador recupera y analiza. Cuota Work agotada según titular. Sin nueva campaña.

## M2-T20-P2-DEVELOPMENT-CLOSED-2026-12-08
- [Desarrollo C0-I y dictamen](evidence/M2/T20-development-result-01.md): un desarrollo real completo, dos contextos, ocho llamadas, 8869 tokens, K4/4 P2/2, una recuperación y ninguna nota. Dos intentos rechazados, dos ensayos redundantes bajo ley estipulada. T20 técnica/actor aceptada, entorno compacto no admitido como cohorte P2; T21 selección de constructo más representativo. Work sólo despachó, análisis aquí.

## M2-T21-CONSTRUCT-SCREENING-2026-12-08
- [Cribado T21 y alternativa P1](evidence/M2/T21-longitudinal-screening-and-P1-candidate-01.md): candidato de intervención irreversible P2 rechazado por reducirse a un dato (24 mundos). P2 reservada por validez y costo, no refutada. Enumeración P1 de dos líneas/25 mundos, cinco regímenes: exploración temprana puede perder 2 pp, ganar 8 pp o empatar frente a profundidad estricta según recursos. Políticas analíticas, no sujetos. T22 preparación P1; sin Work ni llamadas de modelo.

## M2-REFERENCE-REPLAN-2026-12-09
- Titular aprueba replanteo integral. [Enmienda](decisions/amendments/M2-reference-campaigns-2026-12-09.md), [referencia inicial](research/reference-methodology.md) y [selección de entorno](evidence/M2/T22-shared-environment-selection-01.md): ASB candidato principal, DiscoveryWorld alternativa condicionada a viabilidad, P2 abierta. Fallo DNS local; workflow privado manual nativo oracle/nop preparado/verificado, no ejecutado. T22 agrupada; próximo único despacho gratuito en Work. Sin nuevos sujetos ni inferencias.

## M2-T22-ASB-NATIVE-PASS-GROUPED-DEVELOPMENT-2026-12-09
- [ASB nativo y desarrollo agrupado](evidence/M2/T22-ASB-native-result-and-grouped-development-01.md): control oracle 1 (14s), nop 0 (1s), logs y fuente verificados. Coercitividad candidata, 604/10/307 registros públicos disjuntos, 11 comprobaciones analíticas, acceso compacto. Workflow único de fixture + C0 real + evaluador nativo aislado preparado; no ejecutado. P1/P3 matriz prospectiva con control compartido; sin campaña. Work sólo despacha tras gratuidad y conciliación.

## M2-T22-ASB-DEVELOPMENT-INCOMPLETE-CORRECTIVE-2026-12-09
- [ASB desarrollo incompleto y corrección agrupada](evidence/M2/T22-ASB-development-negative-and-corrective-01.md): fixture parcial pasó, C0 final voluntario 4 llamadas/7017 tokens/0 de 64 mediciones, predictor nativo ausente, reward NA. OLS declarado refutado mediante cálculo sobre semillas públicas (RMSE 3,42 vs 1,71 mT). Preservar v1; una validación correctiva agrupada (fixture completo, proxy, verificador nativo y nuevo desarrollo con aclaración común) preparada, no ejecutada. No campaña, no reintentos por inercia.


## M2-T22-STRATEGIC-OPERATIONAL-AUDIT-2026-12-10
- [Auditoría integral](audits/M2-strategic-methodological-operational-review-2026-12-10.md): conciliación v2 real, fixture 64/64 y verificador nativo válido reward 0, sin modelo; guardia interna 9011 vs 8400 detuvo antes de actor. Fuente ejecutada verificada, cero claims. Mantener resultados negativos y referencia, suspender nuevos despachos ASB hasta decisión de recursos. Propuesta: resolver backend/cálculo común, agrupar P1/P4 si viable, P3 condicionado, P2 reservada; no cambiar plan ni tratamientos sin aprobación. Sin nuevas ejecuciones.

## M2-T22-RESOURCE-CORRECTION-APPROVED-2026-12-10
- Titular aprueba corrección de recursos y prioridades. [T22](evidence/M2/T22-resource-correction-and-P1-P4-campaign-01.md): documentación actual de Groq revisada, alternativas comparadas, cálculo NumPy (10 aserciones) y proyección de contexto (7 aserciones con estimador de caracteres) probados localmente y blobs verificados. Workflow agrupado de integración/proxy y un desarrollo C0 preparado, pendiente; matriz P1/P4 prospectiva, sin sujetos. Conserva negativos y presupuesto cero. No nuevas inferencias ni jobs.

## M2-T22-RESOURCE-DEVELOPMENT-RECONCILIATION-2026-12-10
- [Resultado de recursos](evidence/M2/T22-resource-development-result-01.md): nueve blobs verificados, fixture 64/64 con cálculo 74 filas, máximo proxy 9594→7982, suma reservas 83328. Actor real 1 respuesta/2 intenciones, 1242 tokens confirmados y HTTP400 de uso incierto antes de compactación/cálculo; sin mediciones/predictor. Cerrar sin repetir. P1/P4 no admitidas; recomendar evaluar ruta Qwen gratuita con autorización y tokenizer/diagnóstico apropiados, o alternativa local/cierre. Sin nuevos jobs.

## M2-T22-QWEN-GROUPED-ROUTE-APPROVED-2026-12-10
- Titular aprueba ruta Qwen gratuita. [Validación agrupada](evidence/M2/T22-qwen-grouped-route-validation-01.md): tokenizador upstream fijado, diagnóstico de errores probado localmente (4 aserciones), reutilización literal de dominio/cálculo/proyección, nuevo workflow manual con probe neutral y C0 condicionado. Código verificado por lectura; ninguna inferencia ni ejecución remota observada. Sin campaña.

## M2-T22-QWEN-ROUTE-CLOSED-LOCAL-DECISION-2026-12-10
- [Resultado Qwen](evidence/M2/T22-qwen-grouped-route-result-01.md): doce blobs y checkpoint verificados; fixture 64/64, proxy 10793→7950, reservas 84146. Probe HTTP403 en primera solicitud, uso incierto, cero respuestas, actor no iniciado. Cerrar ruta sin repetir. Contenedor local 4 GiB cgroup, sin GPU/runtime/modelos disponibles; ruta local externa requiere decisión y comprobación de recursos reales. ASB reservado, P1/P4 no admitidas. Sin nuevas ejecuciones.

## M2-T22-PRODUCT-CONVERGENCE-AUDIT-2026-12-10
- [Auditoría de convergencia](audits/M2-product-convergence-review-2026-12-10.md): sin nuevos runs; 5 despachos ASB, 7 intenciones/5 respuestas, 8259 tokens confirmados, cero mediciones de agente. Referencia v0.1 preservada. Propuesta: guía operativa provisional v0.2 independiente de infraestructura, contrastes selectivos P1/P4 condicionados y evaluación de calidad de diseño separada; ASB reservado. Revisión del titular pendiente, sin nueva ejecución.

## M2-T22-THREE-LINES-REFERENCE-V02-2026-12-10
- Titular aprueba tres líneas complementarias. [Enmienda](decisions/amendments/M2-three-lines-naturalistic-2026-12-10.md), [guía operativa provisional v0.2](research/reference-methodology-v0.2.md), [análisis naturalista inicial](evidence/M2/T22-naturalistic-labs-initial-review-01.md): cinco episodios (WorldLab, NeuroLab, BodyLab, Research Methodology y Chat Monitor), fuentes públicas fijadas, cinco runs/seis jobs comprobados; evidencia de agrupación, reutilización y STOP local, sin atribución causal. Protocolo de observación y P3 candidato; Chat Monitor sin export real verificado. ASB reservado. Sin cambios a otros proyectos, nuevas inferencias experimentales o gasto.

## M2-T22-LONGITUDINAL-DIRECTION-2026-12-11
- [Secuencias y reglas](evidence/M2/T22-naturalistic-sequences-and-decision-rules-02.md): 27 entradas consecutivas en cuatro snapshots históricos, no sujetos independientes. Refinamiento documental v0.2: oportunidad discriminante, regresión funcional del sucesor y alcance de aceptación/observabilidad. CR6/CR10 releídos; P1/P4 candidatos, P3 sin exposición verificable. Sin nuevos jobs, inferencias experimentales o cambios de labs. No repetir análisis naturalista sin pregunta material.

## M2-T22-EXTERNAL-DESIGN-EVIDENCE-2026-12-11
- [Reanálisis externo y diseño candidato](evidence/M2/T22-external-design-and-proxy-validation-03.md): Beyond Accuracy revisión fijada, 9 modelos/1796 comparaciones emparejadas de sistema-modelo, PR mejora 9/9, accuracy 2 aumentos/7 pérdidas puntuales, mediana -4 pp, intervalos incluyen cero; ambas condiciones estructuradas. Recalculado acuerdo exacto de expertos 50/60 DED,39/60 PR y Spearman/kappa. Guía refinada, rúbrica diagnóstica separada de ciencia, contraste agrupado P1/P4 candidato, no banco/admisión. No nuevos sujetos/jobs/gasto. Próxima decisión crítica de ruta o cierre acotado.

## M2-T22-LOCAL-FEASIBILITY-APPROVED-2026-12-11
- Titular autoriza evaluar recursos de un equipo local existente como alternativa a rutas remotas cerradas. Se solicita diagnóstico de sólo lectura (CPU, RAM, VRAM, espacio y runtimes/modelos); pendiente de recepción. No se acredita aún capacidad, aislamiento, costo comparable ni acceso. No instalación, descarga, inferencia, ejecución científica o cambio del diseñador. Mantener USD0, P1/P4 reservadas, ASB sin repetición y M3 no admitido.

## M2-T22-GEMINI-PROBE-PREPARED-2026-12-12
- [Comprobación Gemini preparada](evidence/M2/T22-gemini-transport-probe-01.md): titular informa nuevo proyecto API con USD5 y secreto configurado; saldo/acceso no verificados. Workflow privado manual de dos llamadas creado y releído, sin ejecución ni gasto. Despacho requiere confirmación de gasto de prueba y minutos gratuitos. No repetir ASB; PC como contingencia, P1/P4 no admitidas.

## M2-T22-GEMINI-PROBE-FORMAT-CORRECTION-2026-12-12
- [Resultado y corrección](evidence/M2/T22-gemini-probe-format-correction-02.md): run 48977880490 falló antes de solicitud por validación local restrictiva de formato. Cero llamadas; corregida sintaxis AQ. y diagnóstico HTTP seguro, código privado releído. Una ejecución manual nueva pendiente; sin cohorte ni gasto API observado.

## M2-T22-GEMINI-TRANSPORT-ACCEPTED-2026-12-12
- [Resultado y contraste candidato](evidence/M2/T22-gemini-result-and-first-contrast-03.md): run 48978990419, dos respuestas, 165 tokens y 2,462 s, herramienta y retorno correctos. Estimación USD0,00006375; facturación no verificada. Aceptar transporte y cerrar búsqueda de infraestructura. Primer contraste acotado T21, 2 regímenes × 2 instancias × 3 brazos candidato, no congelado ni admitido; presupuesto total USD5 pendiente confirmación expresa.

## M2-T22-GEMINI-T21-DEVELOPMENT-APPROVED-2026-12-12
- [Contrato de desarrollo](evidence/M2/T22-gemini-T21-development-contract-04.md): titular autoriza USD5 acumulados; runner gratuito, sin recarga. Preparado y releído workflow privado con fixture T21 + un C0 libre, reutiliza custodia, REST y transporte. No ejecutado ni banco/cohorte admitidos. Despacho único con SHA vigente; recuperar y decidir conforme evidencia.

## M2-T22-GEMINI-CREATE-ONLY-PUSH-APPROVED-2026-12-12
- Titular autoriza [despacho por commit único](decisions/amendments/M2-gemini-create-only-dispatch-2026-12-12.md). Se modificaron y releen workflow/driver privados; solicitud create-only con estado fijado, claim, límites y sin reruns. Sin despacho todavía, no cambiar hipótesis ni autorizar campaña. Base de gratuidad: declaración 06/12 de ausencia de medio de pago GitHub, saldo no verificado.

## M2-T22-GEMINI-T21-DEVELOPMENT-RESULT-2026-12-12
- [Resultado T21](evidence/M2/T22-gemini-T21-development-result-05.md): despacho push único 48986427681, fixture pass, checkpoint terminal recuperado y hashes recalculados. 4 respuestas, 2170 tokens, 4 mediciones, 5 turnos, 1/2 mecanismos identificables, sin entrega por llamada a herramienta con NONE; K NA, estimación USD0,0007075. Preservar trayectoria, corregir sólo cierre técnico común, sin nueva cohorte ni replay.

## M2-T22-GEMINI-T21-TERMINAL-CORRECTION-2026-12-12
- [Corrección terminal T21](evidence/M2/T22-gemini-T21-terminal-correction-06.md): preserva desarrollo fallido; nueva identidad de desarrollo, cierre sin herramientas y aviso de recursos agotados, fuente privada verificada. Techo 60K tokens/USD0,09; fixture previo obligatorio. Despacho único pendiente; sin campaña admitida.

## M2-T22-GEMINI-T21-TERMINAL-RESULT-2026-12-12
- [Resultado correctivo](evidence/M2/T22-gemini-T21-terminal-result-07.md): fixture pass, seis respuestas/3412 tokens, 4 mediciones/5 turnos, entrega terminal respaldada 2/2, hashes y secuencia recalculados. Preparación tardía improductiva otra vez, sin inferencia causal. Coste estimado acumulado USD0,002228; facturación no verificada. Aceptar puerta de desarrollo y preparar banco/prerregistro P1/P4; no repetir desarrollo ni admitir campaña aún.

## M2-T22-GEMINI-T21-CAMPAIGN-DESIGN-2026-12-12
- [Diseño agrupado y cribado](evidence/M2/T22-gemini-T21-campaign-design-08.md): 14 clases analíticas, cuatro casos inéditos privados, dos regímenes, 12 asignaciones y evaluador determinista separado (9 fixtures locales). Banco, protocolo candidato y fuentes privadas verificados. P4 discrimina respaldo y cobertura sin premiar citas; techo nominal USD1,08. No jobs ni inferencias. Pendiente integración, revisión y admisión/prerregistro final.

## M2-T22-GEMINI-T21-CAMPAIGN-INTEGRATION-2026-12-12
- [Integración y preflight](evidence/M2/T22-gemini-T21-campaign-integration-09.md): recalculado cribado de cuatro casos, fuentes privadas fijadas, 12 asignaciones con subprocesos independientes, custodia y evaluación separadas. Workflow con verify sin credenciales de inferencia y campaña condicionada a admisión. Fixture remoto pendiente; sin gasto API nuevo ni campaña iniciada.

## M2-T22-GEMINI-T21-CAMPAIGN-ADMISSION-2026-12-12
- [Prerregistro y admisión](evidence/M2/T22-gemini-T21-campaign-preregistration-10.md): fixture remoto 48990222661 success, 12 asignaciones/4 casos, nueve fixtures evaluador, frontera, cribado y blobs verificados; actores omitidos. Aceptar campaña exploratoria única P1/P4 vs C0, protocolo sin cambios y techo nominal USD1,08. No sujetos aún; siguiente solicitud create-only.

## M2-T22-GEMINI-T21-CAMPAIGN-CLOSED-2026-12-12
- [Resultados de campaña](evidence/M2/T22-gemini-T21-campaign-result-11.md): 12/12 entregas, 66 solicitudes/38347 tokens, 156 ACK sin fallo registrado, 5/24 identificables. Parser 24/24 transcripción requerida; primario NA, sensibilidad no estrictamente ciega C0/P1/P4 K 1/2/2 de 8, no respaldadas 2/2/0. Ninguno cumple señal previa; coste estimado campaña USD0,016033, acumulado USD0,018261. Cerrar sin repetir; revisar valor estratégico restante y guía.

## M2-T22-POST-T21-STRATEGIC-VALUE-2026-12-12
- [Revisión estratégica post-T21](audits/M2-post-T21-strategic-value-review-2026-12-12.md): contraste propio compacto insuficiente, evidencia externa focalizada sobre contraejemplos y revisión adaptativa; no se acredita cadencia superior universal ni entorno P3 longitudinal admitido. Reservar nueva cohorte hasta oportunidad material; preparar síntesis y propuesta de cierre exploratorio M2, sin M3 ni cambio diseñador.

## M2-T22-EXPLORATORY-CLOSURE-PROPOSAL-2026-12-12
- [Síntesis M2 y propuesta de transferencia](research/M2-closure-and-designer-transfer-proposal-v1.md): 64 asignadas/63 iniciadas/56 entregas, 17 instancias nominales, 476364 tokens conocidos de cohortes. Perfil N1–N7/P1–P6, límites y parche reversible explícito para diseñador. Fe de erratas de recuento y media externa en revisión post-T21. Cierre exploratorio recomendado; no promoción M3/M4, no modificación ni ejecución nueva. Decisión humana pendiente.

## M2-T23-LONGITUDINAL-FOCUS-2026-12-12
- Titular aprueba [reorientación longitudinal](decisions/amendments/M2-longitudinal-focus-2026-12-12.md) y foco en avance material. T22 compacto cerrado con alcance limitado; T23 activo. [Candidata diseñador v0.2](research/designer-provisional-v0.2.md) preparada y verificada, no instalada ni cotejada con instrucciones vigentes. [Primera observación T23](evidence/M2/T23-longitudinal-decision-transitions-01.md): diagnóstico de frontera WorldLab, entrega y compatibilidad NeuroLab, veredicto fallido pese a CI verde BodyLab confirmado en log. Sin cambios en labs, nueva campaña, llamadas pagas ni inferencia causal. Próximos cortes fijados.

## M2-T23-PRIORITY-CONVERGENCE-2026-12-12
- [Seguimiento T23](evidence/M2/T23-longitudinal-priority-and-convergence-02.md): WorldLab W6.0 cambia prioridad de persistencia a formación espontánea y reutiliza evidencia retenida; BodyLab cierra B5-D (veredicto y refinamiento confirmados en logs) y prepara ciclo de vida activo. NeuroLab sin cambio de HEAD; Chat Monitor RC6 sin exposición real comprobada. Distinguir valor científico final de preparación de rama; observar desenlaces, no duplicar pruebas. Sin inferencia causal, gastos o intervención.

## M2-T23-REORIENTATION-OPPORTUNITY-2026-12-12
- [Oportunidad P3](evidence/M2/T23-reorientation-opportunity-03.md): NC-C3 responde a requisito humano, no reorientación autónoma; W6.1 sin desenlace; B5-E once casos coarse positivos y fase escala fallida por active scale endpoint (log 150718657917). No atribuir causa ni costo/efecto de supervisión. Diferenciar origen de cambio y conservar alcance; explorar contraste auténtico aislado sólo si medible, sin nueva cohorte.

## M2-T23-P3-EMPIRICAL-OPPORTUNITY-2026-12-12
- [Cribado P3 empírico](evidence/M2/T23-P3-empirical-opportunity-screening-04.md): cuatro alternativas ecológicas reales; preferir candidato experimental multivariante con controles, repositorio/datos y código identificados. Lectura de código detecta riesgo de fuga temporal en STL y truncamiento retrospectivo; no usar productos procesados como prefijos. R/lectores ausentes y DNS local fallido, datos binarios no leídos, licencia pendiente. Cribado de acceso y discriminación antes de admitir; cero sujetos/jobs/gasto.

## M2-T23-P3-EMPIRICAL-DEVELOPMENT-2026-12-12
- [Desarrollo empírico P3](evidence/M2/T23-P3-empirical-development-result-05.md): alternativa CC0 CSV real, 216 filas/32 grupos/4 linajes; 120 ventanas predictivas sin densidades futuras en entradas. MAE log histórica 0,865119, adaptativa 0,739774, reciente 0,719200, persistencia 0,952400. Rival simple supera adaptativa pooled; heterogeneidad y dependencia de ventanas, sin atribución causal. Primer RData inaccesible; reservar campaña P3 y no repetir preparación, observar desenlaces materiales. Cero sujetos/jobs/gasto.

## M2-T23-MATERIAL-OUTCOMES-2026-12-12
- [Desenlaces agrupados](evidence/M2/T23-longitudinal-material-outcomes-06.md): W6.1 positivo retrospectivo/W6.2 negativo prospectivo y W6.3 selección de dominio; NC-C3.1 local PASS/NC-C4.0 regresión negativa (V1 también gate global insuficiente); B5-E reparación evaluador y optimización pareada .91758→.71692s, corrección registrada en logs, fine/GT pendientes. Cinco dictámenes leídos y tres jobs BodyLab comprobados. Guía prudencial refinada; sin atribución causal ni intervención. Nuevos cortes fijados.


## M2-T23-CONTRAST-VALIDITY-2026-12-12
- [Seguimiento focalizado](evidence/M2/T23-longitudinal-contrast-validity-07.md): W6.4 preflight PASS, 270/510 intentos, inconcluso por activity, sin contraste G2; archivo y fallo CI verificados. B5-E-O fine 12340 pasos/11 casos, equivalencia/refinamiento y verificación final offline PASS (49025331415). Sin aceptación GT/PC ni exposición real a recordatorios, NeuroLab sin cambio de LOG. No duplicar evidencia de velocidad; guía precisada, cero nuevos sujetos/jobs/gasto. Cortes actualizados.


## M2-T23-JOINT-VALIDITY-2026-12-13
- [Desenlaces y diagnóstico agrupados](evidence/M2/T23-joint-validity-and-diagnostic-reuse-08.md): NC-C4.1 PASS limitado, C4.2 negativo conjunto 0/4, diagnóstico offline 11.19s con rival privilegiado no desplegable; W6.4-R 510 intentos, ambos activity false pese a evaporación positiva, archivo y log comprobados, G2 no evaluado. Guía refinada por suficiencia conjunta y diagnóstico de ambos brazos. No nueva cohorte, gasto ni intervención. BodyLab sin cambio y Chat Monitor sin exposición real verificable.


## M2-T23-COVERAGE-2026-12-13
- [Cobertura y recuperación](evidence/M2/T23-coverage-and-recovery-09.md): W6.4-R GDP insuficiente en ambos brazos; fe de erratas 1e-8 m³. NC-C4.3 negativo conjunto J1/4, dos fallos de cobertura con predicciones correctas; recuperación sin reentrenamiento. Guía precisada, sin nuevo gasto ni intervención.


## M2-T23-ANALYTIC-SCREEN-2026-12-13
- [Cribado analítico](evidence/M2/T23-analytic-opportunity-screen-10.md): W6.4-S nuevo prerregistro, recálculo desde CP0 reproduce stock57.6 m³, GDP estimado .000308571 m³ y elegibles68→59; sin solver ni nueva evidencia física. Otros tres HEAD sin cambio. Guía precisada, sin gasto ni intervención.


## M2-T23-OBSERVATION-PAUSE-2026-12-13
- Los cuatro HEAD coinciden con cortes T23-10. Últimos cinco runs por repo consultados: todos terminales; más recientes WorldLab 49031429802, NeuroLab 47658023783, BodyLab 49025331415, Chat Monitor 49028533924. No acredita ausencia de trabajo local. No hay resultado nuevo que modifique guía. Suspender seguimiento activo por ausencia de nueva evidencia material; no cierre de investigación ni nueva cohorte. Reanudar sólo con cambios verificables, sin exigir intervención humana; si no hay novedades no producir registros repetidos. Cero jobs propios, gasto, sujetos o intervención. No se crea informe científico ni se cambia la referencia.


## M2-T23-BOUNDED-ACCEPTANCE-2026-12-13
- [Aceptación acotada](evidence/M2/T23-bounded-acceptance-11.md): reanudación por W6.4-S supported_limited (510 intentos, primera fila reproduce cribado, ambos G1 y G2 positivos) y aceptación formal B5-E-O restringida, sin recontar ensayos previos. Chat Monitor sin exposición verificable, NC sin cambios. Guía prudencial refinada, cero gasto o intervención.


## M2-T23-OPERATIONAL-TRANSFER-2026-12-13
- [Transferencia operacional](evidence/M2/T23-operational-transfer-12.md): W6.4-S dictamen candidato limitado y W6.5 diseño de wrapper, sin nueva física; B5-F 3200 pasos/3 casos/3 restores/24 negativos, CI final stored exacto verificado, aceptación formal y PC/GT pendientes. Otros dos cortes sin cambio. Guía precisada, sin gasto ni intervención.


## M2-T23-TRANSFER-OBSERVATION-PAUSE-2026-12-13
- Cuatro HEAD sin cambios desde T23-12; últimos cinco runs por repositorio terminales, IDs más recientes 49115484228/47658023783/49116022191/49115787872. Sin evidencia nueva; se aplica la decisión M2-T23-OBSERVATION-PAUSE-2026-12-13 ya registrada. Pausa operativa, no cierre ni modificación de guía. Actividad local desconocida. Cero gasto, sujetos, jobs propios e intervención; sin informe redundante.


## M2-T23-CONTEMPORARY-PARITY-2026-12-13
- [Paridad contemporánea](evidence/M2/T23-contemporary-parity-13.md): W6.5 prerregistro operativo, comparador mismo host y no repetir crash sin nuevo riesgo; B5-F aceptación formal y nuevo smoke hospedado 7700 pasos PASS, mediana .72476s, archivo en log pendiente de reconstrucción. PC real/GT abiertos. Guía precisada, cero gasto ni intervención.


## OPS-CONTINUITY-2026-12-13
- [Optimización operativa](evidence/operations/continuity-optimization-2026-12-13.md): autonomía de decisiones rutinarias, recuperación progresiva, estado schema 2; instantánea histórica íntegra del padre 55e376948abe79bb0d3a547fc374320d9172359b. Preflight de invariantes y referencias PASS; 121731→18479 bytes de arranque mínimo. M2/T23 y cortes/criterios intactos. Sin nuevo experimento, gasto ni intervención en labs. Handoff a verificar por lectura posterior; no afirmar prueba independiente.


## M2-T23-INDEPENDENT-PATHS-2026-12-13
- [Caminos independientes](evidence/M2/T23-bounded-independent-paths-14.md): NC-C4 STOP lector, ruta A autorizada según lab, requisito complejo preservado; BodyLab archivo de smoke PASS verificado en job 151095221038, cero nuevos pasos, cribado de actuation estático. WorldLab W6.5 aún sin resultado, Chat Monitor sin exposición. Cortes actualizados; refinamiento prudencial, sin nueva cohorte/gasto/intervención. Readback de optimización previo PASS (HEAD, blob histórico, registro, decisión y handoff), no segundo agente independiente.


## M2-T23-REPRESENTATION-BOUNDARY-2026-12-13
- [Frontera de representación](evidence/M2/T23-representation-boundary-15.md): NC-C5 contrato neutral definido, fixture pendiente; distinguir representabilidad, discriminación y capacidad. WorldLab adaptador preparado sin desenlace, BodyLab sin cambio, monitor sin exposición verificable. Sin ejecución/gasto/intervención.


## M2-T23-OPPORTUNITY-ASSISTANCE-2026-12-13
- [Oportunidad asistida](evidence/M2/T23-opportunity-versus-autonomy-16.md): B5-R congela retornos externos y alcance de factibilidad, NC-C5 congela fixture técnico; ambos sin resultados. Distinguir oportunidad suministrada de autonomía, comparador apareado sólo según pregunta. Sin intervención, gasto ni corrida.


## M2-T23-ASSISTED-COARSE-2026-12-13
- [Resultados parciales y fronteras](evidence/M2/T23-assisted-coarse-and-operational-17.md): B5-R coarse pass_all 879 pasos/20 negativos, W6.5 CI y archivo, Monitor RC7 CI. Dictámenes/custodia/transferencia pendientes. Sin nueva ejecución ni gasto; referencia v0.2 intacta.


## M2-T23-BOUNDED-CLOSURES-2026-12-13
- [Cierres acotados](evidence/M2/T23-bounded-closures-and-strategic-stop-18.md): W6.5 PASS limitado, NC-C5 PASS ingeniería y STOP ruta A, B5-R relay almacenado evaluator PASS pendiente persistencia/fine. Nuevas decisiones observadas; reglas existentes suficientes, sin gasto ni intervención.


## M2-T23-REFINEMENT-AND-REUSE-2026-12-13
- [Refinamiento y reutilización](evidence/M2/T23-refinement-and-new-question-reuse-19.md): B5-R fine 1758 pasos PASS, comparación 2637 pasos totales PASS; W6.7 prerregistro retrospectivo cero solves, pregunta nueva. Dictámenes pendientes, sin nueva regla/gasto/intervención.


## M2-T23-NEGATIVE-REUSE-2026-12-13
- [Negativo reutilizado e identificabilidad](evidence/M2/T23-negative-reuse-and-identifiability-20.md): W6.7 ambos brazos sin linajes, abandono de repetición; W6.8 cribado sin contacto práctico; NC-B1 diseño condicional pendiente autorización; B5-R relay fine PASS. Sin nueva ejecución, gasto ni regla redundante.


## M2-T23-GLOBAL-CONTINUITY-2026-12-13
- [Continuidad global y verificación](evidence/M2/T23-global-continuity-and-verification-21.md): titular corrige WAITING prematuro; triage de tres líneas en AGENTS, próxima unidad P4 documental concreta, cuatro casos reales delimitan insuficiencia de indicadores. Sin cohorte, gasto ni cambio de diseñador.


## M2-T23-P4-CLAIM-SCREEN-2026-12-13
- [Cribado P4](evidence/M2/T23-P4-claim-verification-screen-22.md): nueve afirmaciones ilustrativas sobre fuentes nuevas, recálculo W6.8 y verificación final B5-R; separar contradicción, no establecido y cobertura. Sin cohorte, costo ni promoción; siguiente unidad suficiencia/costo marginal.


## M2-T23-P4-SUFFICIENCY-2026-12-13
- [Suficiencia P4](evidence/M2/T23-P4-evidence-sufficiency-23.md): recálculos 12165 pasos B5-C, 53248 decisiones NC-B1 y ratios W6.5 coincidentes; distinguir consistencia, resultado y custodia. Cerrar cribado documental; próxima síntesis integrada P1–P6. Sin nueva cohorte ni gasto.


## M2-T23-MATURITY-SYNTHESIS-2026-12-13
- [Madurez integrada P1–P6](evidence/M2/T23-integrated-maturity-P1-P6-24.md): reconciliación de alcance de cohortes, matriz prudencial y reapertura; no promoción. W6.10 activo y NC-B1 smoke técnico. Próximo P2 medición de recuperación contextual. Sin cohorte ni gasto.


## M2-T23-P2-RECOVERY-SCOPE-2026-12-13
- [Recuperación P2](evidence/M2/T23-P2-context-recovery-scope-25.md): STATE 83897→15866 bytes, núcleo −74.40%, respaldo exacto y decisión de autorización recuperada; distinguir lectura selectiva hipotética y LOG completo real. W6.10 inconcluso, NC-B1 runner congelado. Cerrar cribado P2 sin promoción; siguiente P1/P3 oportunidad discriminante.


## M2-T23-P1-P3-DECISION-OPPORTUNITY-2026-12-13
- [Oportunidad de decisión P1/P3](evidence/M2/T23-P1-P3-decision-opportunity-26.md): W6.10A identifica actividad gw insuficiente ambos brazos sin nueva física; B5-C coarse PASS preliminar. Contrastar rival simple, criterios de admisión no satisfechos, próximo examen focalizado de trazas externas retenidas. Sin cohorte ni gasto.


## M2-T23-RETAINED-TRACE-FEASIBILITY-2026-12-13
- [Trazas retenidas](evidence/M2/T23-retained-trace-feasibility-27.md): reconstrucción descriptiva de dos iteraciones consecutivas, alternativas y costo no acreditados; cerrar fuente para contraste causal. W6.10A cerrado y B5-C relay PASS. Próximo cribado de matriz real con alternativas medidas. Sin cohorte ni gasto.


## M2-T23-EMPIRICAL-MATRIX-SCREEN-2026-12-13
- [Matriz experimental](evidence/M2/T23-empirical-matrix-screen-28.md): Fe-Co-Ni ya contrastada en optimización, licencia/tabla no verificadas y constructo de dirección no acreditado. Cerrar cribado externo, W7.1 oportunidad prospectiva acotada. Sin cohorte ni gasto.


## M2-T23-STRATEGIC-CONSOLIDATION-2026-12-13
- [Consolidación estratégica](evidence/M2/T23-strategic-consolidation-29.md): alineación parcial, fragmentación reciente y retorno decreciente; cerrar cribados y agrupar decisiones. NC-B1 PASS condicional con rival T equivalente; W7.1/B5-C activos, predicción acotada. Ajustar AGENTS sin cambiar mandato. Sin gasto/cohorte.


## M2-T23-EXPERIMENTAL-REFOCUS-2026-12-13
- [Reorientación y ensayo de políticas](evidence/M2/T23-experimental-refocus-and-calibration-policy-30.md): titular exige producción experimental; 54 evaluaciones exactas en 18 regímenes, lookahead 0 regímenes con mejora material frente a ambos simples, negativo preservado. Prioridad admisión de agentes con medición robusta; observación secundaria. Sin nueva cohorte/gasto.


## M2-T23-LONGITUDINAL-AGENT-INSTRUMENT-2026-12-13
- [Instrumento longitudinal](evidence/M2/T23-longitudinal-agent-instrument-31.md): dos versiones de desarrollo, primera negativa, segunda oportunidad discriminante 3/1/6; 278 checks tipados PASS, código/resultados fijados. Candidata 24 posiciones no admitida, falta autorización de nueva campaña y ruta de inferencia verificable. Sin gasto ni sujetos.


## M2-T23-AUTONOMOUS-BUDGET-INTEGRATION-2026-12-13
- [Autonomía e integración](evidence/M2/T23-budget-authorization-and-integration-32.md): autorización acumulada USD5, reserva T23 USD2.50; integración privada congelada 24 posiciones, fixture offline siguiente. Sin nueva inferencia ni gasto. No aprobación rutinaria.


## M2-T23-LONGITUDINAL-CAMPAIGN-ADMISSION-2026-12-13
- [Admisión longitudinal](evidence/M2/T23-longitudinal-campaign-admission-33.md): fixture offline 49154945127 PASS, 278 checks, 24 asignaciones, protocolo/8 blobs congelados; campaña exploratoria admitida dentro de USD2.50, despacho único siguiente. Sin llamadas Gemini en fixture.


## M2-T23-LONGITUDINAL-CAMPAIGN-RESULT-2026-12-13
- [Resultado longitudinal](evidence/M2/T23-longitudinal-campaign-result-34.md): 24/24 evaluadas, K C0/P4c/P4f 16/17/15 de24, errores4/5/4, medianas pareadas +22.14/+45.85% tokens; no señal prerregistrada. 204 llamadas/268609 tokens, USD0.07500725 estimados. Cerrar contraste, P2 retoma siguiente; sin promoción.


## M2-T23-P2-INTEGRATION-2026-12-13
- [P2 integración y oportunidad](evidence/M2/T23-P2-interrupted-context-integration-35.md): dos cribados una línea insuficientes; dos líneas invierten asignación según evidencia en cuatro regímenes. Integración privada de 24 posiciones con reinicios efectivos, fixture offline siguiente, reserva USD3.30. Sin inferencia.


## M2-T23-P2-CAMPAIGN-ADMISSION-2026-12-13
- [Admisión P2](evidence/M2/T23-P2-campaign-admission-36.md): fixture 49157949091 PASS, 295 checks, 24 posiciones, criterio y banco congelados. Comparaciones H0-C0I y H1-H0, reserva USD3.30. Despacho único siguiente.


## M2-T23-P2-CAMPAIGN-RESULT-2026-12-13
- [Resultado P2](evidence/M2/T23-P2-campaign-result-37.md): 22/24 evaluables, 47 resets; K C0I/H0/H1 30/38/36 observados, H0-C0I +2..+8 bajo faltantes, H1-H0 -2..+4. Ninguna primaria supera criterio robusto; 485 llamadas/727164 tokens, USD0.22453975 estimados. H0 contraste focalizado candidato; H1 reservado.


## M2-T23-STRATEGIC-REVIEW-P2R-2026-12-13
- [Revisión estratégica y P2R](evidence/M2/T23-strategic-review-and-targeted-handoff-38.md): avances reales, déficit de dirección/descubrimiento, perfil central actualizado. Una comparación focalizada de 16 posiciones, fixture+ejecución agrupados y guardarraíl prospectivo, reserva USD2.75; después P3/P1. Sin llamadas de inferencia.


## M2-T23-P2R-RESULT-2026-12-13
- [Resultado P2R](evidence/M2/T23-P2R-targeted-handoff-result-39.md): 16/16 evaluables, 32 resets, K libre/H0 34/38 de48, errores11/6, 4/3/1 bloques, guardarraíl predicción PASS, mediana tokens -3.96%. Señal exploratoria positiva, cerrar P2 y priorizar P3/P1. 330 llamadas/464109 tokens, USD0.1392985 estimados.


## M2-T23-P3-DIRECTION-ADMISSION-2026-12-13
- [P3 oportunidad y admisión](evidence/M2/T23-P3-direction-opportunity-and-admission-40.md): descartar dos diseños con fricción de cambio, adaptar compromiso por ensayo real. Dos de cuatro regímenes con oportunidades de cambio y mantenimiento. Seis bloques, 18 posiciones C0/F3/A3, exposición y guardarraíl previos; fixture+ejecución agrupados. Reserva USD2.45, cero inferencia de desarrollo.


## M2-T23-P3-DIRECTION-RESULT-2026-12-13
- [P3 resultado](evidence/M2/T23-P3-direction-result-41.md): 18/18 evaluadas, K18/11/16, fija negativa, contingente inconclusa por 2/6 exposición; 203 llamadas/292726 tokens, USD0.08174025. Cerrar configuración y priorizar P1 descubrimiento tardío.


## M2-T23-P1-DISCOVERY-ADMISSION-2026-12-13
- [P1 oportunidad y admisión](evidence/M2/T23-P1-delayed-discovery-admission-42.md): descubrimiento de configuraciones robustas con desafíos demorados, cuatro regímenes heterogéneos y 16 posiciones C0/E1. Oráculo15/brazo, fixture+ejecución agrupados; reserva USD1.65, cero inferencia de desarrollo.


## M2-T23-P1-DISCOVERY-RESULT-2026-12-13
- [P1 resultado](evidence/M2/T23-P1-delayed-discovery-result-43.md): 16/16 evaluadas, K2/5, errores0/2, criterio integral no satisfecho. 25/40 desafíos sin lectura. 124 llamadas/152100 tokens, USD0.04113375. Cerrar configuración y revisar puerta M2.


## M2-T23-GATE-REVIEW-H0T-ADMISSION-2026-12-13
- [Revisión M2 y H0T](evidence/M2/T23-integrated-gate-review-and-H0-transfer-admission-44.md): 162/161/152 entregas, cinco campañas longitudinales, N1–N7 con límites; H0 única señal aceptada. No combinación/confirmación, no más variantes del mismo banco. Seis casos de evidencia archivada real en tres dominios, 12 posiciones, admisión condicionada a fixture, reserva USD1.10. Observación de labs selectiva, sin intervención.


## M2-T23-H0T-RESULT-LIMITED-M2-REVIEW-2026-12-13
- [H0T resultado y revisión acotada](evidence/M2/T23-H0T-archival-transfer-result-45.md): 12/12 evaluadas, K29/31, errores5/4, cobertura34/35, mediana tokens +102.76%, exposición PASS, criterio no satisfecho. 80 llamadas/59754 tokens, USD0.0203535 nominal. Sin duplicar despacho. Cerrar alcance exploratorio T23/M2, preservar señal P2R y negativos, entrega v0.2 provisional; decisión crítica de alcance antes de confirmación/transferencia.


## M2-FINAL-STRATEGIC-AUDIT-2026-12-13
- [Auditoría estratégica y última línea propuesta](audits/final-strategic-audit-and-bounded-last-line-2026-12-13.md): revisión de objetivo, diez cohortes, árbol 231 archivos/191 entradas LOG, fragmentación y costo, límites de validez; propuesta de contraste de investigaciones completas en casos reales aislados, sin plataforma nueva y con regla final de cierre. No aprobado, no nueva ejecución; se conserva cierre exploratorio M2/T23 y decisión crítica de alcance.


## R-REDESIGN-APPROVED-2026-12-14
- [Rediseño aprobado](decisions/amendments/R-redesign-2026-12-14.md): objetivo, diseño factorial de investigaciones completas, plan R0–R4, protocolo y referencia inicial sincronizados. Estado M2 preservado en 924ccdd6630bc68ff73d9f185b425d3d4abbdaaf, R0 preparación sin campaña admitida ni gasto nuevo. Ajuste ChatGPT pendiente de sustitución por titular.


## R0-EMPIRICAL-COMPUTE-PREFLIGHT-2026-12-14
- [Viabilidad empírica agrupada](evidence/R0/empirical-compute-feasibility-01.md): NeuroLab fuente exacta 300 actualizaciones +100 replay; digits UCI 1797 muestras, cómputo local PASS. Reutilizar Docker estándar + transporte/custodia; bancos externos completos no prioritarios por dependencias. Una prueba remota pública sin clave ni datos reservados; campaña no admitida.


## R0-R1-FULL-INVESTIGATION-INTEGRATION-2026-12-14
- [R0 resultado e integración R1](evidence/R0/r1-full-investigation-integration-02.md): prueba pública PASS, 300 actualizaciones/100 replay NeuroLab y 337 predicciones perturbadas digits, frontera verificada. Paquete privado 12 investigaciones completas con Python aislado, evaluación retenida y factorial; límite provisional 80k/actor y reserva USD1.64, sin campaña admitida. Fixture privado 49348825854 en curso; no llamadas a sujetos.


## R1-FULL-INVESTIGATION-ADMISSION-2026-12-14
- [Admisión R1](evidence/R1/full-investigation-admission-01.md): R0 concluida; fixture privado PASS sin inferencia, dos casos y cuatro endpoints cada uno. Corrección de disparo Git diff, protocolo científico intacto; 12 posiciones factoriales, 960k cap, USD1.64 reserva dentro de margen histórico. Un único request; no declarar resultados antes de ejecución.


## R1-RESULTS-PARTIAL-EVALUATION-2026-12-14
- [R1 resultados y diagnóstico](evidence/R1/full-investigation-result-02.md): 12 iniciadas, 7 finales, 3 códigos válidos, 4 inválidos, 5 caps preventivos; 101 ensayos Python (57 exitosos), 499448 tokens, USD0.18806075 nominal. Primaria inconclusa, B estratégica 5/6 vs neutra 2/6 entregas (señal secundaria), no promoción. Replay único sin inferencia de cuatro entregas D1 con ruta de entrenamiento disponible, preserva primario. R2 condicionado.


## R1-CLOSED-R2-SELECTIVE-REFINEMENT-2026-12-14
- [Cierre R1 y selección R2](evidence/R1/full-investigation-result-02.md): 4/4 fallos originales por ruta, 32/32 replays compatibles válidos sin cambiar código, sin inferencia. R1 primaria inconclusa, sin promoción. R2 único contraste continuación estratégica/neutra con planificación libre, seis investigaciones nuevas previstas, correcciones comunes y reserva provisional USD1.23; sin admisión ni despacho todavía.


## R2-SELECTIVE-INTEGRATION-2026-12-14
- [Integración R2](evidence/R2/selective-continuation-integration-01.md): seis investigaciones nuevas, B neutra/estratégica con planificación libre; correcciones comunes de interfaz, medición y cierre; reuso de cinco componentes R1, revisión anónima, fixture offline 49361334693 pendiente; sin campaña admitida.


## R2-SELECTIVE-CONTRAST-ADMISSION-2026-12-14
- [Admisión R2](evidence/R2/selective-continuation-integration-01.md): fixture PASS ambas familias, seis asignaciones, cero actores; 720k máximo y USD1.23 reserva dentro del margen histórico. Único request, sin nueva inferencia en la admisión.


## R2-R4-CONSOLIDATED-LIMITED-CLOSURE-2026-12-14
- [Resultado R2 y cierre R4](evidence/R2/selective-continuation-result-02.md): 6 iniciadas, 4 finales y válidas, 2 output_cap, 219944 tokens. B estratégica y neutra 2/3 finales, único par completo favorable en rendimiento/consumo pero no K ni guardas robustas. Sin promoción; R3 omitida; referencia mínima provisional consolidada. Rediseño 18 iniciadas, 11 finales, 719392 tokens. Cierre limitado según objetivo y plan aprobados, no nuevos sujetos.


## L1-LONGITUDINAL-REOPENING-2026-12-15
- [L1](evidence/L1/longitudinal-admission-preparation-01.md): reapertura expresa, dos pares de horizonte ampliado, $0.93 reserva propuesta, fixture offline pendiente, sin gasto nuevo.


## L1-LONGITUDINAL-ADMISSION-2026-12-15
- [Admisión L1](evidence/L1/longitudinal-admission-preparation-01.md): fixture PASS 12 endpoints, cuatro posiciones, cero inferencias; presupuesto .88 máximo contabilizado y .93 reserva. Único despacho condicionado a HEAD/request.


## L1-RESULT-L2-FOCUSED-HORIZON-2026-12-15
- [L1 resultado](evidence/L1/longitudinal-result-02.md): cuatro sujetos, 84 llamadas, dos entregas, una válida primaria, dos timeout; ninguno alcanza 50. USD.1442315 estimado. Sin promoción. [L2](evidence/L2/extended-neuro-admission-preparation-01.md) pareja nueva con recuperación de timeout y crédito concentrado, fixture pendiente.


## L1-COMPATIBILITY-DIAGNOSTIC-2026-12-15
- [Diagnóstico W1](evidence/L1/longitudinal-result-02.md): 12/12 válidos sin inferencia, diferencia computacional en un par; primario y conclusión longitudinal inconclusa no cambian.


## L2-FOCUSED-LONGITUDINAL-ADMISSION-2026-12-15
- [Admisión L2](evidence/L2/extended-neuro-admission-preparation-01.md): fixture final PASS, pareja nueva, máximo .76 y reserva .79, cero inferencias. Única solicitud autorizada.


## L2-RESULT-L3-CUMULATIVE-PROGRAM-2026-12-15
- [L2](evidence/L2/extended-neuro-result-02.md): 2/2 finales y válidos, 24/26 llamadas, ninguna llega a 50, costo .1149645. Sin promoción. [L3](evidence/L3/cumulative-program-preparation-01.md): programa de cuatro preguntas acumulativas, MEDIUM común, par nuevo, .675 reserva propuesta y fixture pendiente.


## L3-CUMULATIVE-PROGRAM-ADMISSION-2026-12-15
- [Admisión L3](evidence/L3/cumulative-program-preparation-01.md): fixture PASS, control positivo informado media 0.900183, dos posiciones, .64 máximo y .675 reserva, cero inferencias. Única solicitud.


## L3-RESULT-L4-REFERENCE-INVESTIGATION-2026-12-15
- [L3](evidence/L3/cumulative-program-result-02.md): 35 llamadas confirmadas, 1 entrega inválida y 1 censura de custodia, costo .07240475; sin horizonte ni promoción. [L4](evidence/L4/reference-investigation-preparation-01.md): último contraste sobre referencia funcional, contrato visible y custodia explícita; fixture pendiente.


## L4-REFERENCE-INVESTIGATION-ADMISSION-2026-12-15
- [Admisión L4](evidence/L4/reference-investigation-preparation-01.md): fixture PASS, referencia funcional y contrato visible, reintento simulado, dos posiciones, .56 máximo y .60 reserva. Única solicitud.

## L4-RESULT-LONGITUDINAL-LIMITED-CLOSURE-2026-12-19
- [Resultado L4](evidence/L4/reference-investigation-result-02.md): solicitud única y run terminal 49562931638 conciliados; checkpoints íntegros, C00 16 llamadas/entrega válida (6/6 endpoints, igual a baseline), C01 80/no entrega; 663693 tokens, USD0.20803950 estimados. No exposición larga común ni par evaluable, sin promoción. Cierre limitado de extensión; ninguna nueva ejecución ni cambio de labs/diseñador.


## V3-ROADMAP-BASELINE-2026-12-20
- Titular aprueba plan 3.0 y requiere conclusión, entregable, metodologías si se alcanzan. [Enmienda](decisions/amendments/V3-cognitive-adaptive-2026-12-20.md): inventario de controles documentales, fases cognitivas/adaptativas/colectivas/confirmación, H01 candidata prioritaria, reutilización histórica cualificada y contrato de cierre. Referencia 2.0 intacta y ninguna inferencia ni reserva nueva; siguiente decisión: admisión agrupada H01 o cierre de inviabilidad, no repetir R/L ni tocar proyectos activos.

## H01-CLOSE-H06-PREFLIGHT-2026-12-25
- Cuatro checkpoints íntegros, revisión K provisional y negativa H01; H06 fuente privada preparada y fixture sin modelo en curso, reserva aún no constituida. [Cierre](evidence/V1/H01-review-01.md) · [Diseño](evidence/V1/H06-design-01.md).

## H06-ADMISSION-2026-12-25
- Fixture 51874209116 PASS; 0 inferencias; 2 posiciones, USD .16 tope y .18 reserva; solicitud única autorizada.
