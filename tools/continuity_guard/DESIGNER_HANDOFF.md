# Entrega propuesta al Diseñador de Investigaciones

Estado: candidata, validada localmente contra un incidente histórico;
**no incorporación automática**. El diseñador existente sigue siendo la
autoridad que especifica el proyecto, pide aprobación y prepara las
instrucciones específicas del nuevo investigador. Se conserva intacta su
línea base y las restricciones de los proyectos actuales.

## Instrucción reutilizable (propuesta, no instalada)

> Al diseñar una nueva investigación, evaluá si existen operaciones remotas
> asíncronas o de costo/relevancia material (p. ej. campañas en GitHub Actions)
> cuya duplicación o pérdida de estado represente un riesgo. Si no existen,
> no agregues el verificador ni artefactos nuevos. Si existen, reutilizá el
> mecanismo de custodia/identidad del proyecto y definí desde el diseño cómo
> conciliar cada operación antes de enviarla o cerrarla: identificador único,
> revisión autorizada y base, estado persistente existente, prueba verificable
> de ejecución, resultado y ausencia de operaciones pendientes. Establecé
> una única fuente de estado; nunca dupliques el estado operativo.
>
> Considerá el guard de continuidad como control determinista externo,
> no como metodología científica. Si se aprueba su adopción, incorporá una
> versión fija verificada al entorno del futuro investigador, junto a un
> adaptador mínimo que lea los datos mediante herramientas autorizadas.
> Antes de despachar o reanudar una operación, obtener observaciones
> completas, verificar HEAD y aplicar el guard. BLOCK o RECONCILE impiden
> iniciar de nuevo; WAIT_FOR_REMOTE sólo si existe condición temporal real;
> REVIEW_BEFORE_DISPATCH nunca sustituye gate, permisos, presupuesto ni
> revalidación inmediata del estado. Ante dato faltante, conflicto o
> permiso ausente, detener la operación afectada y comunicar el motivo.
> CONSISTENT_CLOSED confirma coherencia operativa, no validez científica.
>
> Entregar los archivos existentes necesarios según la disciplina, no
> obligar a todos los proyectos a usar el guard, un esquema adicional,
> subagentes, auditorías periódicas ni nuevos workflows. Preservar
> negativos y límites; mantener la evaluación científica independiente
> cuando sea viable y justificar cualquier transferencia de metodología
> por evidencia. No modificar objetivos, dependencias o permisos sin
> autorización.

## Encaje con el procedimiento actual

1. El diseñador trabaja antes del investigador: examina antecedentes,
   especifica objetivo y criterio de éxito, diseña una ruta proporcionada
   y obtiene aprobación para inicializar.
2. Si el proyecto necesita ejecución remota, el diseñador prepara el
   contrato de continuidad como parte de AGENTS.md/STATE.json y las
   instrucciones del proyecto, referenciando la versión del control sin
   duplicar todo el texto. No crea otro coordinador.
3. El investigador conserva autonomía dentro del objetivo y cumple el
   contrato operativo. GitHub continúa siendo fuente de verdad técnica.
4. Un evaluador distinto, cuando se justifique y sea viable, revisa
   resultados científicos. La lógica del guard no puntúa investigación.
5. Research Methodology evalúa mejoras y sus límites; Notion registra
   decisiones de adopción y vínculos, no replica estados volátiles.

## Admisión futura

Primero validar en una investigación nueva o copia de historial, no
en labs activos. El piloto local no acredita la recolección automática
de GitHub, el cumplimiento del guard por cada agente ni un beneficio
científico. Antes de habilitar despachos, comparar guard con y sin
integración sobre casos reservados de acuse perdido, lectura parcial,
duplicación, estado alterado y cierre negativo, midiendo falsos bloqueos
y duplicaciones evitadas. Probar el lector real en modo sólo lectura,
sin inferencia ni escritura. La transferencia de una revisión concreta
al diseñador requiere decisión explícita; esta propuesta no la activa.

## Actualización v0.2 — propuesta de admisión, no instalada

La recolección para L4 ya pasó una lectura real vía conector GitHub (20
respuestas), procesada incrementalmente por el mismo colector y una
reconstrucción contrafactual; ver [VALIDATION.md](VALIDATION.md).
El lector CLI todavía requiere una prueba con sesión `gh` autorizada; no
asumir que el entorno de todos los agentes dispone de ella. La extensión a
nuevas investigaciones exige un contrato de custodia nativo de cada proyecto,
no copiar el perfil L4 literalmente. Recomendar empezar en modo sombra,
sobre historial o investigación nueva de bajo riesgo, sin bloquear la labor
científica ni habilitar escrituras. Medir falsos bloqueos, discrepancias,
latencia, llamadas, intervenciones y cumplimiento real. Antes de adoptar:
pruebas reservadas por otro evaluador, ruta predespacho de ausencia verificable
y política de fallos/recuperación. El Diseñador no se modifica hasta aprobación
explícita del titular; no fusionar este PR sin aprobación.

## Actualización v0.3 — separación de controles

Se validó la procedencia de las cuatro campañas L1–L4 aun con avance de main;
custodia completa en L2/L4; bloqueo correcto de L3 por checkpoint no terminal.
Se reconstruyó el predespacho L3 contra su admisión/base y fixture archivados:
REVIEW_BEFORE_DISPATCH, sin autorización. Ver [informe](VALIDATION_V03.md).

Para una futura investigación, el Diseñador debería decidir sólo si el riesgo
justifica estos controles. Especificar la fuente de admisión, identidad de
request, árbol y alcance de historial, job/criterio de éxito, y custodia nativa.
Separar procedencia, conciliación terminal y evaluación científica. No copiar
perfiles de L1–L4 a un proyecto con otro contrato. En modo sombra, los bloqueos
del verificador son diagnósticos de integridad, no una orden para reabrir
trabajo cerrado ni detener actividades no afectadas.

Siguiente umbral: pruebas reservadas por otro evaluador y una investigación
nueva de bajo riesgo o fixture aislado con el contrato que su Diseñador
realmente usaría; prueba de CLI autorizado, idempotencia/exclusión mutua y
medición de coste y falsos bloqueos. Incorporación explícita pendiente del
titular, sin editar el Diseñador ni fusionar este PR.

## Actualización v0.4 — admisión condicional a modo sombra

[Ensayo prerregistrado y resultados](VALIDATION_V04.md): 15/15 estados
normales, 8/8 fallas detectadas con contrato de recibos diferente, sin
intervenir en el ejecutor. Coste mediano local 14 lecturas vs 5 de referencia;
no extrapolar a cuota de GitHub. Un resultado científicamente falso pero
internamente consistente puede pasar. No confundir con auditor científico.

Recomendar incorporación **optativa y observacional**, sólo para una futura
investigación con operaciones remotas/materiales. El Diseñador especifica
el contrato y define cuándo ignorar un bloqueo informativo no pertinente.
No replicar el fixture en cada investigación ni crear un servicio coordinador.
Todavía se requiere evaluación independiente, disponibilidad del lector
autorizado y aprobación expresa del titular para transferir/merge.
