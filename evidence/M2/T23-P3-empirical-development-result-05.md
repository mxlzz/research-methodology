# T23 — Desarrollo empírico P3: acceso y discriminación predictiva
12/12/2026. Pregunta: ¿una fuente real accesible y un rival estadístico simple permiten distinguir utilidad de revisión adaptativa? Continuación de T23-04; cribado exploratorio del investigador, no sujetos, no evaluación independiente, no campaña.

## Acceso y procedencia
Primer candidato Cerini et al. 2025 (https://doi.org/10.1002/ecy.70197): nueva comprobación acotada de URL raw y Zenodo 14833814 no permitió descargar RData; herramienta de descarga rechazó URL no accesible. Artículo confirma 30 microcosmos, 10 por tratamiento, y exclusión retrospectiva de tres por desenlace (https://pmc.ncbi.nlm.nih.gov/articles/PMC12436010/). No usar selección retrospectiva para evaluar alarma prospectiva. Licencia específica de datos y lectura binaria siguen sin acreditar. No instalar R ni construir infraestructura.
Alternativa seleccionada por acceso tabular y diseño longitudinal: Weber de Melo et al. 2020 (https://doi.org/10.1002/ece3.6486), datos Dryad 2021 https://doi.org/10.5061/dryad.v15dv41tb, página confirma archivo TempAdapt_abundances_dryad.csv, tamaño 10.79 KB y experimentos separados. Fuente GitHub https://github.com/vanessawmelo/Temperature_response_Tetrahymena, README blob 2b053a1caa50e05b1212d934b996362c5ad81570 declara datos CC0-1.0; recuperado CSV 1-data/TempAdapt_abundances_dryad.csv, blob be68feb0ea75df6f77657c81b369f2dd9c846426. No se afirma igualdad byte a byte con Dryad. Otro repositorio de tutorial Rosenbaum/Fronhofer contiene archivos CSV pero no se necesitó analizarlo. Se usa todo el archivo de abundancias como desarrollo, nunca como banco ciego posterior; no se descargó morfología ni se trató como medición causal. No publicar subconjuntos reservados ni construirlos a partir de este análisis.

## Método reproducible
216 filas, 10 columnas, 32 grupos de population anidados en cuatro linajes y cinco tandas; todos los valores de densidad positivos/finitos, orden estricto de batch_day dentro de cada grupo comprobado en 32/32. No unir tandas como si no hubiera reinoculaciones ni tratar grupos o ventanas como replicaciones independientes. Usar log natural de densidad. Para cada grupo ordenado, desde j=3 (índice cero) predecir y_j con prefijo r[0:j]. Cuatro predictores con mismo último valor y horizonte observado:
- persistencia: último log de densidad;
- histórica: último log + pendiente OLS de todo prefijo por diferencia de tiempo;
- reciente: último log + pendiente secante entre dos últimas mediciones por diferencia de tiempo;
- adaptativa: usar reciente si error absoluto de la predicción histórica del último punto (calculada con prefijo anterior a él) > ln(2); en otro caso histórica. Umbral de factor dos elegido como ejemplo simple antes del cálculo, no calibrado ni prerregistrado.
El cálculo se ejecutó realmente con JS en conector; pseudocódigo equivalente: para j=3..n-1, pre=r[:j], m=pre[-1], p=pre[-2], dt=r[j].t-m.t, s=OLS_slope(pre), u=(m.y-p.y)/(m.t-p.t), prior=p.y+OLS_slope(pre[:-1])*(m.t-p.t), a=abs(m.y-prior)>ln(2), pred=[m.y,m.y+s*dt,m.y+u*dt,m.y+(u if a else s)*dt]; errores=abs(pred-r[j].y). OLS_slope=sum((t-mean(t))*(y-mean(y)))/sum((t-mean(t))^2). Agregar MAE por ventana, temperatura y linaje, contar comparaciones con tolerancia 1e-10. El tiempo objetivo procede del calendario observado de medición, no se verificó que fuera conocido de antemano; no se usaron valores futuros de densidad para predictores. Es backtest condicional al horizonte observado, no pronóstico operacional prospectivo completo.

## Resultados (MAE log natural)
| Subgrupo | n | alarmas | persistencia | histórica | reciente | adaptativa | gan./per./emp. adaptativa vs histórica |
|---|---:|---:|---:|---:|---:|---:|---|
| total |120|54|0.952400|0.865119|0.719200|0.739774|33/21/66|
| 20°C |34|9|0.890736|0.704992|0.419309|0.464251|9/0/25|
| 38°C |86|45|0.976779|0.928426|0.837762|0.848702|24/21/41|
| linaje 1 |34|14|0.836748|0.753928|0.544316|0.587408|10/4/20|
| linaje 2 |34|17|0.991626|0.870393|0.657137|0.652803|13/4/17|
| linaje 3 |26|13|1.018801|1.156513|1.007046|1.043612|7/6/13|
| linaje 4 |26|10|0.985942|0.712235|0.741207|0.748916|3/7/16|
| alarma |54|54|0.846027|0.956696|0.678152|0.678152|33/21/0|
| sin alarma |66|0|1.039432|0.790193|0.752785|0.790193|0/0/66|
Adaptativa reduce MAE pooled frente a histórica 14.49%, pero reciente reduce 16.87% y adaptativa incurre en 2.86% más error que reciente. En linaje 4 adaptativa peor que histórica; en linaje 2 adaptativa ligeramente mejor que reciente. 21 de 54 alarmas empeoraron siguiente predicción vs histórica, no equivalen a falsas alarmas científicas (la alarma usa residual previo, no verdad futura). Las 120 ventanas están correlacionadas, los cuatro linajes no son 120 experimentos independientes. No prueba de significación, no costo integral medido, no generalización.

## Decisión
Se resuelve acceso a una fuente de desarrollo tabular gratuita y se acredita heterogeneidad predictiva real; no se acredita validez causal P3. El ejercicio compara estimadores, no política de supervisión, identidad de revisor, compromiso científico autónomo ni intervención fija. No confundir actualización automática de pendiente con cambio de hipótesis. Un rival simple puede dominar un disparador adaptativo; incluirlo si hay contraste futuro. Fuente ya conocida y sólo cuatro linajes: no elevar a banco reservado, no ajustar umbrales iterativamente ni convertir precisión de predicción en objetivo científico. Reservar por ahora la campaña P3; no repetir importación del primer candidato ni preparar otra plataforma. En T23 agrupar únicamente desenlaces nuevos de W6.1, B5-E, NC-C3.1 o evidencia verificable de exposición a recordatorios. Si no hay desenlace, no producir otro informe repetitivo: valorar suspensión longitudinal hasta nueva evidencia. Sin intervención en labs, modificación del diseñador, llamadas de sujetos, jobs ni gasto API; tiempo y tokens del investigador no medidos.