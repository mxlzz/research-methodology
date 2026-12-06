# T11 — Admisión de GitHub Actions desde Work

06/12/2026. M2-T11-ACTIONS-ADMISSION-CHECK-2026-12-06. Base pública `5717f39f80da34a4006458b6983f8fbe4a690c3e`. [Diseño aprobado](T10-closure-contrast-design-v0.1.md), [puerta M1](../../audits/M1-gate-review-2026-12-06.md) y [rechazo previo](../E01/P17-provider-rejection-01.md).

## Comprobaciones y alcance

- `STATE.json` y el registro de aprobación coinciden en una revisión inmutable. T11 figura bloqueada, con C0/C1/C3 aprobadas, sin prerregistro de M2 ni autorización técnica.
- El conector de GitHub leyó el repositorio privado y su configuración vigente de E01. El catálogo de Work ofrece consultas y reruns, pero carece de despacho nuevo. `gh auth status` indica que el ejecutor no tiene sesión autenticada.
- El navegador de Work abrió Actions con sesión existente. En el repositorio público sólo apareció la configuración inicial de Actions. El repositorio privado mostró 54 ejecuciones históricas y ningún flujo M2 en el inventario visible. La vista individual de E01 mostró 18 ejecuciones, la última asociada a P17, sin control **Run workflow**. Su YAML en la rama por defecto confirma un evento `push` en `main` con filtro exacto de solicitud E01. Los flujos históricos revisados de conexión, banco y compatibilidad también son específicos y por `push`. La [documentación de GitHub](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow) confirma que el despacho manual requiere `workflow_dispatch` en la rama por defecto.
- El rechazo previo afectó una modificación del lanzador E01. El registro no permite identificar la regla exacta que lo rechazó. Se conservaron ese control y el cierre parcial de E01. La sesión del navegador verificó visibilidad de Actions, no una ruta de despacho habilitada para M2.

## Decisión y condición de reanudación

T11 sigue bloqueada por falta de una vía de ejecución habilitada para M2. La intervención necesaria es establecer con el titular o administrador una vía autorizada de Actions en el repositorio privado para un fixture exclusivo de M2. Una opción nativa es que el titular habilite un workflow técnico independiente con `workflow_dispatch` en la rama por defecto y deje disponible su control de ejecución. El primer despacho debe permitir verificar un fixture sin sujetos, sin credencial de Groq y sin banco reservado. Verificar el job y su resultado antes de dar la ruta por admitida. El flujo histórico de E01 queda fuera de ese trámite.

Al abrirse la vía, reutilizar selección mínima y custodia Git nativa, y adaptar el constructo y cálculo de evidencia de seis a nueve dimensiones. Verificar en desarrollo la frontera de los tres tratamientos, siete créditos y entrega, propiedad y recuperación de la custodia, y el evaluador con entradas conocidas. Separar mapa, paquetes y verdad y fijar quién evalúa antes de los datos. Sellar una cohorte nueva y cerrar el prerregistro con versiones, presupuesto común y criterio de suspensión antes de cualquier sujeto. Conservar el uso gratuito hasta un rechazo efectivo de Groq, sin reserva preventiva ni tope diario añadido.

Esta verificación fue de sólo lectura para Actions. Cero despachos, cero llamadas a Groq, cero sujetos y USD 0 de gasto iniciado. No se probó el entorno M2, ni se verificó cuota disponible, saldo de Actions o aislamiento integrado. Ninguna observación de esta unidad estima un efecto científico.
