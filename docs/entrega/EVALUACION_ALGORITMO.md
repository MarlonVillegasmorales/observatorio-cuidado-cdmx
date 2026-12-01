# Evaluación breve y reproducible del algoritmo

## Pregunta y diseño

¿Cómo cambian cantidad, motivos, distancia y personas sintéticas seleccionadas cuando varían horario, radio, capacidad y orden? Se ejecutan 114 casos: 14 controlados (incluidos dos contraejemplos) y 100 permutaciones del escenario base, semilla 42. Motor: centros-v1; SHA-256: b387a7db03524b513a90110d7364378f2715412dc61155b59b892f6f06a165bc.

No se modifica el motor de producción. La evaluación usa solicitudes y centros ficticios. La misma plaza no se comparte entre ofertas y se consume para toda la franja semanal. Se cambia un factor por vez en los barridos. Las permutaciones conservan exactamente las mismas solicitudes, ofertas y cinco cupos del escenario base.

## Métricas

- Compatibilidad antes de cupo: existe alguna oferta con marca sintética de verificación y del tipo, días, horario y radio requeridos, ignorando capacidad.
- Cobertura sintética: recomendaciones / solicitudes del caso. No es cobertura institucional ni atención efectiva.
- Motivo: salida de filtros secuenciales; no enumera todas las causas posibles.
- Utilización: recomendaciones / cupos iniciales. Puede quedar baja por incompatibilidad, aunque haya capacidad.
- Distancia: referencia haversiana, no tiempo de viaje.
- Jaccard: intersección / unión de IDs seleccionadas frente al escenario base, solo bajo recursos y solicitudes iguales. Describe sensibilidad, no justicia distributiva.
- Referencia: máxima cardinalidad mediante caminos aumentantes en un grafo bipartito solicitud/plaza. Respeta las mismas restricciones; no minimiza distancia ni representa un modelo entrenado.

## Resultados de escenarios controlados

| Caso | N | Compatibles antes de cupo | Cupos | Recomendadas | Máximo de referencia | Pendientes |
| --- | --- | --- | --- | --- | --- | --- |
| base | 11 | 8 | 5 | 5 | 5 | 6 |
| radio_0.15 | 11 | 1 | 5 | 1 | 1 | 10 |
| radio_0.75 | 11 | 4 | 5 | 3 | 3 | 8 |
| radio_1.2 | 11 | 8 | 5 | 5 | 5 | 6 |
| radio_20 | 11 | 8 | 5 | 5 | 5 | 6 |
| horario_reducido | 11 | 0 | 5 | 0 | 0 | 11 |
| horario_ampliado | 11 | 9 | 5 | 5 | 5 | 6 |
| capacidad_0 | 11 | 8 | 0 | 0 | 0 | 11 |
| capacidad_2 | 11 | 8 | 2 | 2 | 2 | 9 |
| capacidad_10 | 11 | 8 | 10 | 8 | 8 | 3 |
| solicitudes_inversas | 11 | 8 | 5 | 5 | 5 | 6 |
| ofertas_inversas | 11 | 8 | 5 | 5 | 5 | 6 |
| flexible_primero | 2 | 2 | 2 | 1 | 2 | 1 |
| restringida_primero | 2 | 2 | 2 | 2 | 2 | 0 |

## Motivos en el escenario base

| Motivo | Solicitudes |
| --- | --- |
| compatible | 5 |
| sin_servicio_compatible | 1 |
| sin_compatibilidad_horaria | 1 |
| fuera_de_radio | 1 |
| sin_cupo | 3 |

## Sensibilidad al orden

En las 100 permutaciones del escenario base, se mantuvieron 5–5 recomendaciones, pero 99 órdenes produjeron un conjunto de ganadores distinto al original. El Jaccard mínimo fue 0.25. Esto describe este experimento seleccionado; no implica que el 99% de todas las aplicaciones reales cambien ni permite evaluar discriminación por sexo, ingreso o territorio.

## Contraejemplo que revela pérdida de cobertura

Se construyen dos ofertas con un cupo cada una: A atiende 08:00–18:00 y B, 08:00–12:00. La solicitud flexible necesita 09:00–11:00 y está más cerca de A; la restringida necesita 13:00–14:00 y solo puede usar A. Si entra primero la flexible, el algoritmo usa A y deja la restringida sin cupo: obtiene 1 de 2. Si entra primero la restringida, obtiene 2 de 2. La referencia de máxima cardinalidad alcanza 2 en ambos órdenes. Es una prueba de limitación construida, no una estimación de pérdida promedio.

## Controles y conclusión

Se comprobaron cero violaciones de compatibilidad, radio, cupos y unicidad en los casos ejecutados. El escenario base alcanza el máximo asignable de su referencia, pero el contraejemplo demuestra que la asignación greedy no garantiza máxima cardinalidad. Incrementar radio u horario tampoco garantiza mayor atención si la capacidad sigue restringida.

**Decisión:** conservar el motor como demostración explicable, comunicar el criterio de orden y exigir una política de priorización transparente antes de operar. La referencia sirve para evaluar una mejora futura; no se sustituye el motor sin revisar objetivos de equidad, distancia y capacidad. Estos resultados no cubren una validación con personas, un modelo avanzado entrenado ni evaluación de impacto.

## Reproducción y archivos

Desde la raíz con Python 3.12: `.venv/bin/python -m scripts.evaluar_matching --permutaciones 100 --semilla 42`. Exporta entradas completas y salidas en `data/evaluacion_algoritmo/evaluacion.json`, métricas en `escenarios.csv` y asignaciones/motivos en `asignaciones.csv`. La semilla y el hash permiten repetir y comparar. Las pruebas `tests/test_evaluacion_matching.py` verifican reproducibilidad, límites, contraejemplo y estabilidad ante invertir ofertas. Además, contrastan el resultado de la referencia con enumeración exhaustiva en 30 escenarios pequeños; esta comprobación respalda el cálculo de cardinalidad, sin validar impacto o equidad.

## Comparación visual

![Cobertura por caso sintético](FIGURA_EVALUACION.png)

Figura 1. Recomendaciones divididas entre N de cada caso. Los dos últimos casos son el contraejemplo construido; los anteriores usan 11 solicitudes. La diferencia muestra una limitación posible del orden, no su frecuencia en población real.
