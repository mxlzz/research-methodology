# Validación operativa v0.3 — 20/12/2026

## Objetivo y límites del cambio
Generalizar la procedencia de una solicitud de campaña dentro del contrato
nativo de Research Methodology, incluso tras el avance normal de main;
distinguir ausencia verificable de una lectura fallida y comprobar si otra
custodia archivada es compatible con el guard. No es un nuevo orquestador,
ni un tratamiento científico, ni una modificación de las investigaciones.
Se mantuvo intacto collect_l4.py de v0.2; los nuevos módulos componen lógica
de lectura compartida y el mismo núcleo determinista.

## Resultados reales de sólo lectura
Se alimentaron incrementalmente 17 respuestas del conector GitHub por cada
perfil de procedencia (68 en total); en los perfiles L2, L3 y L4 se solicitaron
17, 11 y 17 respuestas adicionales para la etapa terminal (113 respuestas
de ese ejercicio, con relecturas). Se normalizó contents a base64 y blob SHA
como en v0.2. Las respuestas se procesaron localmente y se volvieron a
evaluar al endurecer la identidad de job/pasos; no se publican datos crudos.
Todas las siguientes pruebas operaron sobre el HEAD canónico 139ac4c8.
No se llamó a modelos de sujetos, ni se ejecutó Actions, ni se escribió en
el repo privado o main.

| Campaña | Procedencia | Custodia / dictamen |
|---|---|---|
| L1 | request, run, campaign job y pasos verificados | BLOCK en modo procedencia; custodia multibloque no implementada |
| L2 | verificada | CONSISTENT_CLOSED, 2 terminales, 50 llamadas registradas |
| L3 | verificada | BLOCK: C00 checkpoint no terminal |
| L4 | verificada | CONSISTENT_CLOSED, 2 terminales, 96 llamadas registradas |

L3 coincide con [la evidencia canónica](../../evidence/L3/cumulative-program-result-02.md):
el workflow concluyó con éxito, pero una asignación quedó censurada por
custodia. El bloqueo significa que no se puede acreditar una conciliación
terminal completa; **no** invalida su cierre científico limitado ni permite
reanudarla. El reporte también identifica una discrepancia histórica entre
el módulo de custodia declarado y el efectivamente importado. La revisión de
blobs manifestados no prueba que todo el código cargado en runtime sea el
manifestado. No se auditó el grafo completo de imports, los evaluadores,
el historial íntegro de checkpoints ni la ciencia.

L2 y L4 son verificaciones de consistencia del expediente, no reproducción
de sus experimentos ni prueba causal de eficacia del harness.
Para L2 el ancla de llamadas agregadas coincide con STATE y las referencias
de resultados; no se reproduce la evaluación científica.

## Predespacho: reconstrucción histórica explícita
L3, admisión canónica 0e4d296 y base privada f9562e2. Se reutilizaron
los árboles/estado inmutables obtenidos del conector y se consultaron tres
respuestas adicionales: historial por ruta fijado a esa base (0 commits),
run de fixture (success) y jobs (verify success, campaign skipped).
Se sustituyeron exclusivamente las respuestas de refs por las revisiones
históricas, no se cambió ninguna rama. Dictamen label
historical_counterfactual: REVIEW_BEFORE_DISPATCH,
ABSENT_ON_ADMITTED_LINEAGE, automatic_dispatch_allowed=false.
Esto no demuestra que hoy falte un request: hoy sabemos que L3 ya existe.

## Pruebas locales
28 métodos unittest (19 existentes + 9 nuevos), todos pasan, incluyendo
12 mutaciones de ausencia, 12 de procedencia, 4 de custodia compuesta,
casos de espera, conciliación, carrera entre fases y paginación exacta.
El benchmark sintético anterior se conserva (20/20; línea base simplificada
1/20), sin mezclarlo con nuevas pruebas ni presentarlo como tasa poblacional.
No hay evaluación independiente: casos sintéticos y perfiles fueron creados
por el mismo agente, y los resultados históricos eran conocidos.
CLI gh sin autenticación en el entorno local; no está probado con acceso
directo real. El adaptador por conector funcionó en modo lectura incremental.

## Recomendación
El componente ya distingue adecuadamente procedencia y terminales en los
casos archivados compatibles. No agregar un orquestador ni imponer scripts
en todas las tareas. Faltan contratos externos o de custodia multibloque,
pruebas reservadas, adopción observacional en un proyecto nuevo y mecanismo
de escritura idempotente con revisión de carrera. La prueba de ausencia
sólo abarca main visible al API; no detecta commits perdidos después de un
force-push, ramas fuera de ese alcance ni ejecuciones externas. Ningún
resultado otorga autorización de despacho. No habilitar un agente activo,
fusionar ni editar el Diseñador sin autorización explícita.
