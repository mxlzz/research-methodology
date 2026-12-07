# T15 — Preparación técnica C0/C4 y rechazo de despacho

07/12/2026. M2-T15-C4-DISPATCH-BLOCKED-2026-12-07. Base canónica `436a1ac8f05dd30e88cae6484fc17f9837ed389d`. [Diseño aprobado](T14-direct-closure-contrast-v0.1.md).

## Trabajo verificado

Se releyeron estado, protocolo, plan, mandato, decisiones, bitácora y evidencias de M2 y T14 en una misma revisión. La aprobación C0/C4 está registrada. Se reutilizaron los instrumentos M2 en una raíz privada nueva. C0 conserva el mandato y C4 agrega sólo el delta de cierre, sin el delta de relevancia. Ambos usan salida máxima candidata 3000 y proxy 8400, con 20000 tokens procesados, 12 solicitudes, 50 acciones, guardia 220 s y job de cinco minutos.

Pasaron 1536 comprobaciones de mundo/lote y 52 intercambios guionados, con ambos brazos y semillas. Se comprobaron salida aceptada de 2300/3000 y rechazo de 3001, cálculo de reserva, errores 429/400 y recuperación sin replay. El tokenizador de esta prueba fue sustituto guionado. La prueba de selección verificó cuatro regímenes, ocho bloques, 16 posiciones y orden invertido entre repeticiones de cada caso, así como rechazos de revisión, posición, tarea, hash y compromiso incompatibles. Se preparó un caso de desarrollo inédito con tres lotes mixtos. No se generó banco reservado.

Doce archivos privados, incluidos el workflow independiente y el evaluador conservado, se publicaron y releyeron exactamente. Se crearon ramas privadas nuevas para claims y futuro sellado. Los instrumentos anteriores permanecen en sus revisiones congeladas. La prueba remota de custodia y desarrollo, el sellado y el prerregistro aún están pendientes.

## Bloqueo observado

El navegador de Work encontró el workflow independiente y el formulario en `main`, con modo `verify`. El clic de despacho fue rechazado por revisión automática con motivo explícito: la autorización confiable sólo cubre C0/C1/C3, no C0/C4. Este rechazo ocurre antes del envío efectivo. El conector de Actions consultó el commit privado publicado y no encontró ejecuciones `workflow_dispatch`. No se intentó otro disparador, API, shell ni transporte para eludirlo.

La aprobación de diseño registrada en GitHub no resolvió el control de autorización del despacho. Se requiere confirmación explícita del titular en este chat para operar el workflow privado C0/C4 desde Work. El primer paso solicitado es `verify`, sin credencial Groq ni sujetos. Tras éxito, la preparación ya aprobada contempla una prueba de desarrollo con Groq gratuito, sellado y prerregistro, y la campaña sólo después de aceptar T15.

## Costo y alcance

Cero jobs iniciados, cero llamadas Groq y cero sujetos nuevos. USD 0 autorizado. Tiempo/tokens del investigador y facturación efectiva sin medición directa. Preparación local y verificación documental aportan evidencia técnica. La disponibilidad del entorno remoto C4 sigue sin comprobarse.

La alternativa más económica es resolver la autorización del despacho ya preparado. Repetir fixtures locales no resuelve ese control. Conservar los instrumentos para reanudar sin duplicar trabajo.
