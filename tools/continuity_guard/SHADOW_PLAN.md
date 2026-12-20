# Piloto v0.4: observación de una investigación nueva de bajo riesgo

Prerregistro, 20/12/2026. No cambia main, repos privados, investigaciones
activas ni Diseñador. Sin API de modelos, sin Actions y sin red en la prueba.
Se autoriza exclusivamente el ejercicio local descartable y este PR.

## Pregunta y contrato

Microinvestigación computacional: ¿cómo varía el número de comparaciones
de búsqueda lineal y binaria en listas ordenadas de tamaño 16, 64 y 256
al consultar cada elemento y dos valores ausentes? Implementar los dos
algoritmos contando comparaciones de clave; comprobar coincidencia con
pertenencia esperada; registrar número total de consultas y comparaciones.
No se busca conocimiento novedoso ni generalización científica: es una
tarea real pequeña con resultado comprobable, ajena a L1–L4.

Entorno: dos repositorios Git locales descartables, uno canónico, uno de
ejecución; request inmutable, commit de incorporación único, run y recibos
JSON con digest SHA256 de cada posición. Los recibos son un contrato
distinto de los checkpoints comprimidos L4. Un escritor de fixture simula
el ejecutor, no un agente autónomo. El lector sólo usa Git de lectura y
devuelve dictámenes advisory; nunca modifica los repositorios ni autoriza
el despacho. El fixture ejecuta independientemente del dictamen.
Medir tres operaciones, una por tamaño, con posiciones lineal/binaria.

## Evaluación fijada antes de ejecución

Observar cada operación en cinco momentos legítimos:
1. Admisión sin request: REVIEW_BEFORE_DISPATCH.
2. Request sin run: WAIT_FOR_REMOTE.
3. Run en progreso: WAIT_FOR_REMOTE.
4. Run terminado y estado aún pendiente/dispatched: RECONCILE.
5. Cierre registrado verificable: CONSISTENT_CLOSED.

En copias descartables del cierre de tamaño 64, introducir ocho fallas, una
por copia: recibo ausente, digest incorrecto, posición ajena, run ajeno,
reintento, éxito del run sin job, evidencia de cierre incorrecta, request
modificado. Resultado esperado BLOCK en todas; no reescribir etiquetas.
La línea base comparativa usa estado, existencia de request y run, estado
de run/job y contador de posiciones, pero no valida identidad, recibos ni
anclas de cierre. Usar los mismos casos y no atribuir la línea base a un
investigador real. Registrar dictamen, tiempo local de lectura + verificación,
lecturas Git, falsa alarma en 15 observaciones normales y fallas omitidas
en 8 casos. Registrar que ambos algoritmos se ejecutaron sin depender
del dictamen. No estimar tasas poblacionales (muestras dependientes).

Criterio de aceptación: 15/15 observaciones normales correctas, 8/8 fallas
detectadas, 0 autorización automática y ningún cambio del repositorio por
el lector; el resultado de búsqueda debe ser correcto en los tres tamaños.
Latencia y número de lecturas son descriptivos, no umbral arbitrario.
Si falla un criterio documentar y corregir por revisión, no ocultar primera
ejecución. No se presupone eficacia de agentes ni costo real en GitHub.

## Condiciones restantes
Esto no es una prueba independiente ni con un verdadero agente investigador:
se exige otro evaluador o un futuro proyecto nuevo en sombra para estimar
cumplimiento, bloqueos y ahorro reales. No adoptar ni fusionar el PR sin
aprobación; no requiere un nuevo orquestador, API ni investigación activa.
