# Continuity guard — piloto operativo v0.1

19/12/2026. Componente candidato, no tratamiento científico, no adopción general.
Resuelve el incidente concreto de L4: el estado decía pendiente, pero el request
único, el workflow y sus terminales ya existían. Se mantiene separado del diseño
experimental y de AGENTS.md. No modifica el Diseñador ni los labs.

## Uso

Python 3.10+; sólo biblioteca estándar. Desde esta carpeta:

    python -m unittest -v
    python continuity_guard.py fixtures/l4_stale.json
    python continuity_guard.py fixtures/l4_closed.json
    python continuity_guard.py /ruta/privada/observacion.json

También acepta stdin con `-`. Salida JSON y código de salida: 0
CONSISTENT_CLOSED; 2 WAIT_FOR_REMOTE; 3 RECONCILE; 4 BLOCK; 5
REVIEW_BEFORE_DISPATCH. **Nunca autoriza ni ejecuta despachos**: incluso código 5
sólo significa que una revisión actual no detectó request, run o claim y permite
evaluar si corresponde iniciar bajo los permisos, recursos y gates aplicables.
El ejecutor debe revalidar los refs justo antes de cualquier escritura, usar
identidad única y no repetir por un acuse incierto.

## Contrato de entrada

Consultar los dos ejemplos. La observación la construye un lector autorizado
(GitHub API/connector/CLI) antes de ejecutar, no a partir de la prosa del agente.
No es otro archivo de estado: se usa de forma efímera en cada decisión. No
publicar observaciones privadas, datos crudos, soluciones ni secretos.

- `operation`: ID de request inmutable, alcance, revisión pública canónica de
  admisión, base privada, estado declarado (pending_dispatch/dispatched/closed),
  gate admitted (literal booleano), revisión del estado leído, IDs de todas
  las posiciones previstas y run registrado (null si no existe). Normalizar
  desde el estado **existente**, sin modificar su esquema.
- `observed`: HEAD canónico antes y después de recolectar, HEAD privado,
  request exacto (null sólo cuando su ausencia se verificó inequívocamente),
  todos los runs asociados al request y todas las posiciones terminales o
  claims observados. Si hubo error de lectura, paginación sin resolver,
  discrepancia de identidad, falta de autorización o una observación parcial,
  `complete=false`; nunca equiparar un error con ausencia.
- Request: ID, alcance y revisiones exactas, más commit de incorporación.
  Run: ID, head_sha, attempt, status, conclusion, campaign_job_verified.
  El lector debe comprobar que no confunde un fixture exitoso con el job de
  campaña y recuperar todos los intentos/runs asociados.
- Terminal: posición, run ID, checkpoint, integridad verificada, evento final,
  ausencia de pendiente y resultado operativo (positivo o negativo). La
  verificación de identidad y digest debe realizarla el lector con el mecanismo
  nativo de custodia; no basta que exista un archivo.
- `recorded_evidence_verified`: true sólo cuando el cierre registrado identifica
  el run observado y se releyó evidencia suficiente del mismo resultado
  y coherencia con la última transacción. Un juicio de ciencia válido no se
  deduce de este campo: conservar fallo, censura y resultado científico aparte.

## Alcance y límites

El código aplica contratos de consistencia y reconoce situaciones de riesgo,
pero **no recoge datos por sí solo**, no verifica criptográficamente checkpoints
por sí mismo, no bloquea herramientas de escritura de un agente externo ni
ejecuta CI. No confía en «pendiente» como permiso. Una atestación falsa o
incompleta del lector puede inducir falsa clasificación; la muestra no prueba
eficacia en otros repositorios. En una futura aplicación real, integrar la
recolección mediante las herramientas autorizadas existentes, sin crear un
segundo orquestador ni exponer credenciales. No ejecutar inferencia por defecto.

## Evidencia de piloto

- `fixtures/l4_stale.json`: proyección histórica normalizada del estado público
  e7e73b8e y de las observaciones reales del 19/12 del run 49562931638.
  Listado por head_sha, total_count=1, attempt=1; jobs verify/campaign success.
  Dos checkpoints terminales recuperados, digest/identidad/contabilidad
  comprobados, refs coincidentes. Debe dar RECONCILE, no despacho.
- `fixtures/l4_closed.json`: proyección posterior al commit 139ac4c8,
  relectura verificada de seis archivos del cierre y mismos terminales.
  Debe dar CONSISTENT_CLOSED. No son capturas completas de los repositorios.
- Pruebas locales Python 3.12.16: 13 métodos unittest, incluyendo 22 casos de
  rechazo, casos de espera, revisión predespacho no autorizante, JSON inválido,
  conflicto de HEAD y fallo/duplicación de run/terminal. Cero llamadas de
  modelo, sin red del verificador ni cambios de protocolo. Se trata de
  validación lógica local, no de prueba independiente ni comparación causal.

Fuente: [conciliación L4](../../evidence/L4/reference-investigation-result-02.md).
Ver [entrega propuesta al Diseñador](DESIGNER_HANDOFF.md).

## v0.2 — colector de evidencia GitHub (L4)

El guard genérico sigue sin hacer red. El nuevo colector separado
[`collect_l4.py`](collect_l4.py) automatiza el contrato específico de L4 con
Python 3.10+ y `gh api` autenticado con acceso de lectura a ambos repositorios.
No necesita permisos de escritura ni ejecuta workflows. Ejemplo (sustituir
el nombre privado usando su configuración autorizada, no publicar tokens):

    python collect_l4.py --canonical mxlzz/research-methodology --private OWNER/PRIVATE-REPO
    python -m unittest -v
    python evaluate.py

El collector comprueba HEAD antes/después, commit único de request y padre,
estado de admisión inmutable, banco de asignaciones y workflow por blob SHA,
paginación acotada, identidad de run y job, pasos de campaña, hashes Git y
digest de checkpoints, orden de eventos, asignación, intento y ausencia de
pendientes. Para cierre verifica anclas del resultado canónico y llamadas
registradas. Salida reducida, sin código del sujeto ni datos privados.
La ruta `--replay` acepta una lista ordenada de objetos `{"path": "...",
"body": {...}}` por stdin; una lectura faltante devuelve BLOCK/90 y su ruta
solicitada. No reutiliza respuestas para las relecturas de HEAD. El modo
`--historical-state` sólo permite reconstrucciones contrafactuales con replay;
nunca es autorización ni evidencia fresca.

**Límite intencional:** sólo L4 y su contrato de custodia archivado; si no hay
request, si el privado avanzó, si hay otro contrato o terminal no contemplado,
bloquea. No es un preflight genérico para campañas nuevas. No verifica toda la
cadena de commits de custodia, la corrección científica ni autenticidad de un
replay externo. Las lecturas no son una transacción atómica distribuida.
El ejecutor futuro debe conservar permisos mínimos, exclusión mutua y
revalidación antes de cualquier escritura. Ningún resultado habilita despacho.

Ver [validación v0.2](VALIDATION.md), incluida la distinción entre una prueba
real mediante conector GitHub y la ruta CLI aún no ensayada con credenciales.

## v0.3 — procedencia y custodia por etapas

`collect_request.py` aplica el contrato nativo de admisión a L1–L4. No requiere
que el HEAD privado siga en el commit de despacho: recupera el árbol completo
en la revisión actual, el historial visible de la ruta, verifica la incorporación
única de la solicitud directamente sobre su base, la ascendencia de la admisión
canónica, blobs de fuente, run/job/pasos y relectura de refs. Antes de despacho,
exige gate pendiente, HEAD privado igual a base, ausencia en árbol e historial
visible, blobs fijados y fixture exitoso con job verify exitoso y campaña omitida.

    python collect_request.py --canonical mxlzz/research-methodology --private OWNER/PRIVATE-REPO --profile L3

Para L2–L4, `collect_longitudinal.py` añade la custodia nativa de dos
asignaciones y recuenta llamadas. Mantiene identidad del run/job entre etapas,
verifica checkpoints, cobertura, estado, evidencia registrada y refs.

    python collect_longitudinal.py --canonical mxlzz/research-methodology --private OWNER/PRIVATE-REPO --profile L2

El modo de procedencia devuelve BLOCK si existe una campaña terminada y no se
ha validado custodia. No interpreta ese BLOCK como pedido de reabrir una
investigación archivada. En el modo compuesto, L3 conserva bloqueo por terminal
faltante, aunque el expediente documenta su cierre limitado. L1 tiene múltiples
bloques y aún requiere un adaptador nativo; no se generaliza por analogía.

La ausencia se circunscribe a la historia visible de main: ramas ajenas,
historia borrada/reescrita, retención de Actions o lanzadores externos pueden
escapar al alcance. La revisión predespacho **no habilita ejecutar**. No
reemplaza una reserva atómica de identidad, un escritor único o revalidación
justo antes de escribir. No hay permisos técnicos de bloqueo de herramientas.
`--replay` nunca significa lectura fresca; `--counterfactual` etiqueta
explícitamente la reconstrucción histórica del predespacho.
Ver [validación v0.3](VALIDATION_V03.md) y propuesta al Diseñador.

## v0.4 — piloto en sombra con contrato de recibos local

[Plan prerregistrado](SHADOW_PLAN.md) · [Validación](VALIDATION_V04.md) ·
[resultados](shadow_results.json). Se ejercitó el núcleo sin cambios con
un lector nuevo para dos repositorios Git desechables y recibos JSON.
`python run_shadow.py` realiza tres microestudios de búsqueda y observa
15 estados normales + 8 fallas; no toca GitHub ni exige credenciales.
El harness sólo diagnostica y el fixture ejecuta independientemente.

Primera ejecución: 15/15 normales, 8/8 fallas, 0 autorizaciones, sin
modificaciones observadas por lector, frente a 15/15 y 2/8 de una referencia
que sí inspecciona run/job y cantidad de recibos. Los resultados no son
independientes y el coste remoto no se midió. Un cambio coordinado de
recibo y evidencia puede pasar: no sustituye la evaluación científica.
