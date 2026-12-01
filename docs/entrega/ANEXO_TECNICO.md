# Anexo técnico del cierre académico

## Qué se entrega y qué se puede defender

Observatorio funcional publicado para consulta de las 16 alcaldías, directorio documental, comparación, propuestas pública y de coparticipación, búsqueda sintética y simuladores, con documentos de privacidad 1.1. Este cierre aporta hallazgos reproducibles, ficha del programa social, costos reconstruibles y evaluación sintética del algoritmo.

El enfoque público/privado se presenta como alternativa de colaboración para decisiones, con roles y límites explícitos. El responsable del escenario de orientación es privado e hipotético conforme al aviso; no se atribuyen convenios, inversión, captación real ni participación institucional efectiva. Se distingue la preparación técnica de una intervención ejecutada.

Ciencia de datos aplicada: integración y calidad de fuentes, análisis descriptivo/geográfico, trazabilidad de indicadores, recomendación por reglas, simulación y sensibilidad, evaluación contra una referencia y gobernanza. La incertidumbre, la ausencia de datos y la separación de poblaciones también forman parte del método.

La publicación y pruebas de software no sustituyen un piloto real, usabilidad con participantes, cotejo jurídico completo ni evaluación causal. La ficha permite discutir un programa social sin fabricar resultados de familias o empleo.

## Archivos y reproducción

Las cuatro secciones siguientes corresponden a `HALLAZGOS_Y_DECISIONES.md`, `FICHA_PROGRAMA_SOCIAL.md`, `TRAZABILIDAD_COSTOS.md` y `EVALUACION_ALGORITMO.md`. Los JSON/CSV se conservan en `data/analisis_cierre` y `data/evaluacion_algoritmo`. Desde la raíz: `.venv/bin/python -m scripts.construir_cierre_academico`. Para el PDF: `python scripts/generar_informe_cierre.py` con ReportLab 4.4.9 y fuentes DejaVu disponibles.


# Contexto separado: discapacidad y cuidados

En CDMX, en 2019, se estimaron 296,203 personas de 12 años o más que cuidaban, en su propio hogar, a personas dependientes por discapacidad, según la definición de la fuente. De ellas, 209,335 eran mujeres y adolescentes: el 70.7%.

Es un dato histórico de toda la CDMX sobre quienes cuidan; no cuenta personas con discapacidad ni permite estimar la situación de Iztapalapa. Incluye adolescentes de 12 a 17 años. No toda persona con discapacidad requiere cuidados; también puede cuidar a otras personas.

Evalúa CDMX, análisis de la Encuesta Nacional sobre Uso del Tiempo (ENUT) 2019 del INEGI. Tabla de personas que cuidan en su hogar: página 77 del informe, página 79 del visor del PDF.
https://www.evalua.cdmx.gob.mx/storage/app/media/2024/se/ee/cuidados/evaluacion-cuidados-vf.pdf

Método: Transcripción cotejada de los totales publicados por Evalúa; no es una estimación propia con microdatos. No se suman cuidadores de otros hogares porque pueden coincidir con estos.
SHA-256 del PDF cotejado: b4b4f4ac1b14d3104533f12378dc35c3fb4906650b7210aa166fa1df45c62441


# Tres hallazgos y decisiones asociadas

Son dos análisis territoriales y una auditoría de información. Ninguno acredita impacto causal o participación real.

## H1 · cobertura institucional reportada

**Cifras:** Cobertura pública reportada: Iztapalapa 5.5%; CDMX 10.7%; diferencia de 5.2 puntos porcentuales.

**Fuente y localización:** Evalúa CDMX, cuadro 3.8, p. impresa 99 / PDF 101.

**Año / periodo:** 2023 según título del cuadro; fuentes administrativas DIF/SEP indicadas por el autor.

**Población y ámbito:** 0–2 años, CACI públicos de jornada completa, sin preescolar.

**Limitación:** No mide demanda efectiva ni cobertura de toda modalidad pública/privada; diferencia calculada sobre porcentajes publicados redondeados.

**Decisión propuesta:** Priorizar revisión territorial de cobertura pública en Iztapalapa como caso propuesto, sin declararla la alcaldía con menor cobertura.

## H2 · análisis descriptivo territorial

**Cifras:** Iztapalapa: 103,148 niñas y niños de 0–4 años, de 479,904 en CDMX (21.49%). Es el mayor volumen absoluto entre las 16 alcaldías del conjunto preparado.

**Fuente y localización:** INEGI ITER 2020, columna P_0A4, entidad 09, Iztapalapa 09 007; agregado por alcaldía excluyendo LOC=0 para no duplicar totales. Artefactos: alcaldias.json y metadata de mapa_alcaldias. Fuente digital sin página: https://www.inegi.org.mx/contenidos/programas/ccpv/2020/datosabiertos/iter/iter_00_cpv2020_csv.zip.

**Año / periodo:** 2020.

**Población y ámbito:** 0–4 años; población residente agregada a 16 alcaldías.

**Limitación:** Volumen demográfico no equivale a demanda, plazas requeridas ni cantidad actual; no se mezcla con el indicador 0–2 de 2023.

**Decisión propuesta:** Elegir Iztapalapa como territorio de alcance potencial amplio para explorar orientación; justificarlo con este criterio separado, sin afirmar prioridad óptima ni necesidad individual.

## H3 · auditoría de información documental

**Cifras:** 42 sedes documentadas; 37 con horario publicado (88.10%); 5 sin horario y 0 con vacantes fechadas incorporadas.

**Fuente y localización:** directorio_infantil.json; sedes únicas y unidades de Iztapalapa; fuentes institucionales por ficha.

**Año / periodo:** Compilación documental multianual: 2020, archivo rotulado 2025 y fuentes sin fecha visible; no es censo actual de establecimientos.

**Población y ámbito:** Sedes documentadas en Iztapalapa, no personas ni participantes.

**Limitación:** 0 vacantes fechadas significa ausencia de información incorporada; no significa cero plazas. Las 42 sedes no son el mismo universo que los 48 CACI del cuadro de 2023.

**Decisión propuesta:** Priorizar actualización y confirmación fechada de información antes de orientar; mantener separados horario, capacidad y disponibilidad real.

## Interpretación conjunta sin mezclar universos

H1 justifica examinar cobertura pública de 0–2 en 2023. H2 aporta volumen demográfico de 0–4 en 2020. H3 muestra un vacío de información del directorio compilado. Se usan como argumentos separados para un caso académico; no se suman, multiplican ni convierten en un número de familias sin cuidado. Iztapalapa no tiene la menor cobertura del cuadro: Milpa Alta reporta 2.9%. No se deduce que el 94.5% restante carezca de toda alternativa.

La decisión de orientar información se distingue de construir centros. Las estimaciones de expansión de Evalúa para 0–5 años son otra población y otro ejercicio. Una propuesta pública/privada requiere criterios de acceso, actores y recursos acordados; los datos por sí solos no constituyen un convenio.


# Ficha del programa social propuesto

## Identidad y estado

**Nombre:** Orientación informada para el cuidado infantil en Iztapalapa.

**Estado:** propuesta académica de factibilidad. La entrega actual utiliza registros sintéticos y fuentes institucionales públicas. No se ejecutó un piloto con familias, no se asignaron plazas reales y no existen convenios atribuidos a actores externos.

**Responsable del escenario:** la asociación civil privada hipotética del aviso 1.1 decidiría las finalidades y medios de la orientación. Ese nombre es una figura de diseño, no una entidad constituida ni un contacto operativo. La participación pública o empresarial es una alternativa de colaboración; no cambia automáticamente el régimen jurídico del responsable.

## Problema y justificación

La información de servicios, horarios y disponibilidad está fragmentada. El diagnóstico combina tres piezas separadas: cobertura pública 0–2 de 2023 inferior al promedio de CDMX; volumen de población 0–4 de 2020 elevado en términos absolutos; y ausencia de vacantes fechadas en las 42 sedes de Iztapalapa compiladas por el directorio. No se fusionan estos universos en una estimación de familias desatendidas ni en un índice de prioridad validado. La justificación y cifras se desarrollan en HALLAZGOS_Y_DECISIONES.md.

## Objetivo general

Diseñar y evaluar la factibilidad de una orientación comprensible que permita a una persona adulta identificar opciones documentadas y reconocer qué información necesita confirmar directamente con el centro elegido.

**Teoría de cambio propuesta:** información institucional trazable + explicación de límites + orientación por zona, servicio y horario → mejor comprensión de opciones → contacto informado con centros. La última transición y cualquier mejora de acceso, tiempo o empleo requieren una evaluación futura; no se presentan como resultados obtenidos.

## Población y criterios de acceso futuro

- Personas adultas cuidadoras que residan en Iztapalapa y busquen orientación sobre servicios infantiles para población de 0 a 5 años. Este rango define el diseño de orientación; no se calcula su tamaño sumando o extrapolando los datos 0–2 y 0–4.
- Participación voluntaria y orientación gratuita. No se condiciona al empleador, cotización, ingreso, aportación empresarial o diagnóstico de salud.
- Ante capacidad de orientación insuficiente: registrar orden de recepción, ofrecer un turno transparente y canal alternativo. Revisar barreras de acceso y criterios con la institución antes del piloto. El algoritmo no determina admisión ni prioridad social.
- La elegibilidad para una inscripción, documentación y capacidad autorizada las determina el centro bajo su propio procedimiento y aviso.
- No se prometen vacantes, subsidios, confirmación o atención. Publicar información no equivale a verificar institucionalmente un centro para operar convenios.

## Dos fases delimitadas

**Fase académica actual, sin captación de familias:** cuatro semanas propuestas de trabajo del equipo, no fechas ejecutadas: (1) revisar fichas y procedencia; (2) ejecutar escenarios sintéticos y documentar límites; (3) recorrer interfaz y privacidad con guiones internos; (4) consolidar hallazgos, costos y evaluación. Los 114 casos de evaluación son escenarios del algoritmo, no 114 personas ni una muestra representativa.

**Fase operativa futura y condicionada:** ejercicio exploratorio de hasta 20 personas adultas voluntarias durante seis semanas, sujeto a responsable efectivo, canal atendido, revisión jurídica, acuerdo de centros cuando proceda y controles probados. Tamaño y duración son decisiones de diseño para acotar carga; no acreditan potencia estadística ni permiten inferir impacto poblacional. No está autorizada la captación por el solo hecho de entregar esta ficha. Los parámetros de propuestas históricas (tres empresas o seis meses) no se presentan como compromisos vigentes.

## Actores y responsabilidades propuestas

| Actor | Función delimitada | Estado |
| --- | --- | --- |
| Equipo académico | Preparación de datos, mantenimiento, escenarios y documentación; Marlon: integración, Karla: datos/GIS y aportación jurídica, Azael: simuladores y análisis empresarial | Aportaciones documentadas; no sustituye responsable legal |
| Asociación hipotética | Orientación y decisiones sobre tratamiento; designar enlace de privacidad y operador | Escenario académico |
| Familias | Consultar opciones y, voluntariamente, contactar directamente al centro | Sin participantes reales incorporados |
| Centros | Publicar o confirmar su información; gestionar por separado admisión y datos indispensables | Sin convenio ni cupos operativos acreditados |
| Institución pública eventual | Planeación y coordinación dentro de atribuciones; evaluar alternativas de infraestructura | Sin acuerdo atribuido |
| Empresas eventuales | Explorar aportaciones y recibir exclusivamente indicadores públicos agregados o escenarios sintéticos | Sin aportaciones ni ahorros observados |

El reparto financiero hipotético no crea una asociación público-privada formal ni autoriza transferir recursos públicos. Un futuro convenio debe precisar atribuciones, obligaciones, sostenibilidad y vigilancia. El aviso del escenario privado no se aplica automáticamente al tratamiento independiente de una entidad pública.

## Actividades y flujo

1. Consultar fuentes y registrar periodo, red, sede y campos faltantes; conservar la distinción entre horario, capacidad y vacante fechada.
2. Ofrecer consulta anónima del mapa y directorio; indicar que la dirección corresponde a instalaciones, no hogares.
3. Ejecutar ejemplos sintéticos de compatibilidad y explicar sus motivos. En la versión gratuita Flutter abre la interfaz de Streamlit; no necesita una API de pago.
4. En un futuro piloto autorizado, orientar con zona aproximada, rango de edad y horario; usar un medio de contacto solo si se solicita respuesta.
5. La persona contacta directamente al centro. El Observatorio no envía expedientes, recaba salud ni confirma inscripción.
6. Cerrar la orientación y aplicar las reglas propuestas del aviso 1.1: 30 días para aclaraciones después del cierre; bloqueo justificado cuando proceda y respaldos de hasta 90 días como diseño sujeto a validación. No son controles de retención ya desplegados.

## Recursos y sostenibilidad

La demostración académica utiliza el repositorio, datos públicos preparados, tiempo del equipo, Firebase Hosting existente y Streamlit Community Cloud. No se vinculó facturación ni se contrató una API de pago; los servicios gratuitos pueden suspenderse por cuota o inactividad. Se necesita mantenimiento y actualización; costo monetario de alojamiento gratuito no significa ausencia de trabajo o recursos.

La operación real requeriría horas de orientación, canal institucional, formación, controles, respaldo, actualización y seguimiento. Su presupuesto está pendiente y debe separarse del costo de operar un centro de cuidado. Los $14.62 millones indicativos corresponden a un centro tipo, no al presupuesto de este portal ni de una asociación de orientación. Tampoco el reparto entre empresas demuestra disponibilidad de financiamiento.

## Indicadores y evaluación

| Indicador | Fórmula / instrumento | Estado y criterio propuesto |
| --- | --- | --- |
| Trazabilidad de fichas usadas | Fichas con fuente, periodo o advertencia explícita / fichas revisadas | Meta de diseño 100%; debe auditarse contenido, no solo columnas |
| Información de vacantes | Sedes con vacantes y fecha de corte / sedes documentadas | Base documental Iztapalapa: 0/42; registrar actualización, no interpretarlo como cero plazas |
| Restricciones del algoritmo | Recomendaciones incompatibles o exceso de cupos / recomendaciones | Cero violaciones en los casos ejecutados; no prueba centros reales |
| Sensibilidad al orden | Ganadores y cardinalidad bajo permutaciones de entradas fijas | Reportar diferencias; no prometer igualdad de acceso |
| Comprensión de límites | Guion: distinguir horario, capacidad, vacante y recomendación | Propuesta futura; no se reportan resultados de personas |
| Orientación completada | Solicitudes con respuesta y cierre / solicitudes recibidas | Solo para piloto autorizado; resultado actual no disponible |
| Tiempo de respuesta | Mediana entre recepción y primera orientación | Línea base y meta por acordar con capacidad real |
| Equidad del acceso | Revisar barreras y atención por zona con agregación y evaluación de reidentificación | No recolectar diagnósticos o empleo individual para este fin |
| Impacto en cuidado o empleo | Diseño de evaluación separado con seguimiento y referencia comparable | No medido; un antes/después aislado no acredita causalidad |

Para una evaluación futura: predefinir preguntas, instrumentos, finalidad y minimización; medir factibilidad primero. Un grupo de hasta 20 personas serviría para explorar problemas de operación y comprensión, no para afirmar eficacia causal ni rentabilidad. No abrir formularios reales hasta resolver las condiciones previas.

## Riesgos y decisión de continuidad

Riesgos: datos desactualizados, confundir recomendaciones con reservas, exclusión por afiliación empresarial, asignación dependiente del orden, reidentificación por cruces, interrupción del alojamiento y falta de sostenibilidad. Mitigaciones propuestas: fechas y advertencias visibles, acceso no condicionado al empleador, revisión del algoritmo, minimización, canal institucional y plan de actualización.

**Continuar a operación solo si** existe responsable y contacto efectivos, inventario consistente, revisión de fuentes, controles probados y criterios de acceso acordados. **Detener o corregir** ante exposición de datos, disponibilidad no acreditada presentada como real o ausencia de autorización. El equipo no declara cumplimiento jurídico completo, participantes, convenios, centros operativos ni impacto que no ha medido.

## Inclusión y apoyos

La orientación propuesta no debe excluir por discapacidad. Conserva su alcance infantil de 0 a 5 años en Iztapalapa; no ofrece un servicio especializado para otras edades. Antes de orientar habría que confirmar con cada centro las edades, accesibilidad y apoyos disponibles, sin prometer admisión o atención que no esté verificada. No se recaban diagnósticos ni expedientes médicos en esta demostración. Las personas con discapacidad pueden requerir apoyos distintos y también ser cuidadoras; no se presupone dependencia.

La estimación de costos infantiles no incorpora una valoración de adaptaciones o atención especializada. Una ampliación requeriría un diseño y presupuesto propios, con participación de personas con discapacidad.


# Trazabilidad de costos y escenarios de participación

## Fuente exacta y cotejo

Se descargaron y cotejaron cinco PDF oficiales. La página PDF se cuenta desde 1 incluyendo portadas; puede diferir de la impresa. El registro `data/analisis_cierre/fuentes_verificadas.json` conserva URL, localizador y SHA-256 de cada documento. Los boletines INPC y BMV se verifican en sus propias poblaciones y periodos; no se presentan como datos de empresas participantes.

| Fuente | Localización | Dato y alcance |
| --- | --- | --- |
| evalua_cuidados | p. impresa 99 / PDF 101; Cuadro 3.8; Iztapalapa y total CDMX | 2023; CACI públicos de jornada completa; 0–2 años; 48 establecimientos, matrícula 3,164, población 57,907, cobertura 5.5%; total CDMX 10.7%. |
| evalua_cuidados | p. impresa 144 / PDF 146; Cuadro 3.28 y párrafo anterior | Iztapalapa: 41 nuevos centros propuestos, 67,146 población potencial 0–5 años, 562.58 MDP/año; centro tipo 117 plazas; precios 2024; no incluye obra. |
| evalua_presupuesto | p. impresa 34 / PDF 34; Cuadro 2.6; Iztapalapa | Corrobora 41 espacios y 562.58 MDP operativos anuales; no es presupuesto autorizado. |
| inpc_dic_2024 | p. impresa 1/6 / PDF 1; Párrafo posterior a definición del INPC | Nivel INPC diciembre 2024: 137.949 puntos. |
| inpc_oct_2026 | p. impresa 1/7 / PDF 1; Primer párrafo de resultados | Nivel INPC octubre 2026: 147.026 puntos. |
| bmv_2025 | p. impresa 184 / PDF 184; Atracción y retención de talento / Nuevas contrataciones | 127 vacantes cubiertas: 91 contrataciones externas y 36 movimientos internos; costo promedio de contratación $33,934 MXN; sector financiero, CDMX, 2025. |


## Reconstrucción paso a paso

- Costo operativo agregado propuesto para Iztapalapa: 562.58 MDP/año, a precios de 2024, para 41 centros. Una MDP equivale a 1,000,000 MXN. Fuente: Evalúa, cuadro 3.28, p. 144 / PDF 146; corroboración cuadro 2.6 de opinión presupuestal, p. 34.
- Base por centro: 562.58 × 1,000,000 / 41 = $13,721,463.41 MXN por centro/año. Es promedio aritmético, no costeo individual por inmueble.
- Factor indicativo: 147.026 / 137.949 = 1.065799680. Fuente: INEGI, boletines 684/26 y 7/25, página 1 de cada uno.
- Actualización indicativa: costo base por centro × factor = $14,624,331.31 MXN por centro/año, expresado en la app como aproximadamente $14.62 millones.
- Plaza teórica: costo actualizado / 117 = $124,994.28 MXN/plaza/año, únicamente bajo ocupación plena y el centro tipo propuesto. No es una cuota para las familias.
- Aportación empresarial conjunta en el supuesto 25%: costo actualizado × 0.25 = $3,656,082.83. Aporte por empresa si son 40: $91,402.07 al año. El resto público es un supuesto del escenario, no un recurso asignado.
- Referencia BMV: $33,934 por contratación en 2025. Cociente aporte por empresa / 33,934 = 2.694 contrataciones equivalentes. Es comparación de magnitudes, no salidas evitadas ni punto de equilibrio demostrado.

## Supuestos que condicionan el resultado

**Mes base:** Se toma diciembre de 2024 como base del ejercicio. Evalúa solo especifica precios de 2024, sin mes; esta elección es una convención analítica, no un mes acreditado por la fuente.

**Precisión:** La cifra original está redondeada a 0.01 MDP. Los centavos de los resultados son precisión aritmética, no precisión presupuestaria. Se calcula sin redondeos intermedios y se redondea al mostrar; no se debe presentar la cifra a centavos como cotización cierta. El INPC general no es un índice específico de costos de cuidado.

**Contenido:** operación anual (personal, alimentos, materiales, administración y mantenimiento según Evalúa). Se excluye obra y no se dispone de costeo de terreno, adaptación, permisos o convenio real. Las 117 plazas y 41 centros pertenecen a una propuesta, no a instalaciones construidas ni cupos de hoy. No se obtiene oferta potencial multiplicando 67,146 por una proporción de cobertura de otra edad.

**Temporalidad:** el costo operativo se actualiza indicativamente a octubre de 2026; la referencia BMV queda identificada en pesos de 2025 y sector financiero. No se homologan silenciosamente ni se extrapola su costo a comercio, hoteles o empresas de Iztapalapa. Para una comparación económica formal se necesitarían costos propios, periodos comparables y evaluación del apoyo.

## Sensibilidad determinista

Se exploran 27 combinaciones: costo indicativo al 90%, 100% y 110%; aportación privada 25%, 50% y 75%; y 10, 20 o 40 empresas. Son supuestos elegidos para analizar sensibilidad, no intervalos de confianza ni evidencia de disposición a participar. Datos completos en `data/analisis_cierre/sensibilidad_costos.csv`.

| Privado (%) | Empresas | Aporte por empresa/año al costo base actualizado |
| --- | --- | --- |
| 25 | 10 | $365,608.28 |
| 25 | 20 | $182,804.14 |
| 25 | 40 | $91,402.07 |
| 50 | 10 | $731,216.57 |
| 50 | 20 | $365,608.28 |
| 50 | 40 | $182,804.14 |
| 75 | 10 | $1,096,824.85 |
| 75 | 20 | $548,412.42 |
| 75 | 40 | $274,206.21 |

## Interpretación B2B/B2G

El simulador B2B calcula bajas evitadas a partir de una reducción hipotética; su ahorro no es un efecto observado. Sin costo de intervención no produce beneficio neto. El módulo de coparticipación no atribuye ahorro por rotación: reparte un costo y muestra una referencia parcial de contratación.

B2G calcula flujos de una nómina bajo supuestos: ISN es impuesto, IMSS e Infonavit son aportaciones. El total de estos flujos no es recaudación adicional causada por el proyecto ni beneficio neto gubernamental. Demostrar un incremento exigiría una referencia contrafactual, empleo atribuible, costos y seguimiento; los escenarios actuales no lo proporcionan.

## Fuentes consultadas

- Evalúa CDMX. Evaluación diagnóstica y de diseño del Sistema de Cuidados en la Ciudad de México 2023. Informe final. https://www.evalua.cdmx.gob.mx/storage/app/media/2024/se/ee/cuidados/evaluacion-cuidados-vf.pdf
- Evalúa CDMX. Opinión técnica derivada de la evaluación sobre la orientación y distribución del gasto público y del Presupuesto de Egresos de la Ciudad de México 2024–2025. https://www.evalua.cdmx.gob.mx/storage/app/media/2024/se/opinion-de-presupuesto-para-2024-2025.pdf
- INEGI. INPC diciembre de 2024; boletín 7/25, publicado 9 enero 2025. https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2025/inpc/inpc_2q2025_01.pdf
- INEGI. INPC octubre de 2026; boletín 684/26, publicado 9 noviembre 2026. https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/inpc/inpc_2q2026_11.pdf
- Grupo BMV. Informe Anual Integrado 2025. https://www.bmv.com.mx/docs-pub/informeAnual/Informe%20Anual%20Integrado%20Grupo%20BMV_2025.pdf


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

# Guion de defensa y pendientes finales

## Recorrido de ocho minutos

1. Plantear la pregunta de decisión: cómo orientar una intervención de cuidado infantil en Iztapalapa con evidencia disponible.
2. Mostrar una ficha del mapa y su fuente/año; distinguir sedes de cupos y población de demanda.
3. Presentar H1, H2 y H3 por separado y asociar cada uno con su decisión.
4. Mostrar el programa: acceso sin condición de empleo, orientación y contacto directo con el centro; separar fase académica y futuro piloto.
5. Reconstruir 562.58 MDP / 41, actualización indicativa y reparto 25% / 40 empresas. Explicar la convención del mes base y las exclusiones.
6. Ejecutar búsqueda, cambiar horario y mostrar un motivo; presentar tabla de evaluación y contraejemplo de orden.
7. Ejecutar un simulador; distinguir supuesto de reducción, ahorro bruto, beneficio neto faltante y flujos de nómina sin atribución causal.
8. Abrir privacidad, descargar documentos y cerrar con límites y siguiente evaluación.

## Respuestas a preguntas previsibles

- ¿Por qué Iztapalapa si Milpa Alta tiene menor cobertura? El caso se propone por criterios separados de volumen demográfico, cobertura reportada e información disponible; no se demuestra que sea la prioridad óptima de toda la ciudad.
- ¿Dónde está la ciencia de datos? En transformar fuentes en indicadores con trazabilidad, comparar territorios, evaluar reglas y sensibilidad y comunicar límites. No se afirma aprendizaje automático entrenado.
- ¿La coparticipación demuestra rentabilidad? No; distribuye un costo indicativo. Harían falta recursos comprometidos, costos completos y medición atribuible de beneficios.
- ¿La búsqueda garantiza plaza? No; recomienda sobre oferta sintética. La disponibilidad real requiere verificación fechada y admisión del centro.
- ¿Ya cumplen toda la protección de datos? Hay un diseño coherente y controles concretos del directorio; el cotejo jurídico y la auditoría de alojamiento siguen pendientes antes de captación real.

## Relación con las UCA

| UCA | Aportación verificable de esta entrega | Límite |
| --- | --- | --- |
| Práctica Profesional I | Diagnóstico acotado, ficha de intervención, responsabilidades y evaluación propuesta | Sin piloto con participantes |
| Inteligencia de Negocios | Indicadores, visualizaciones y decisiones trazadas a hallazgos | No indicadores de impacto observado |
| Seminario de Titulación I | Pregunta, método, resultados, discusión y fuentes localizables | Revisión docente pendiente |
| Analítica para los Negocios | Comparaciones territoriales y escenarios de costos | Sin inferencia causal de ahorro |
| Leyes para la Protección de Datos | Inventario, aviso 1.1, minimización y riesgos | Sin dictamen integral ni captación habilitada |
| Herramientas y Técnicas Avanzadas | Matching explicable, evaluación reproducible y referencia de máxima cardinalidad | Sin entrenamiento predictivo ni validación poblacional |

## Criterio honesto de cierre

Queda preparada la evidencia técnica y metodológica del prototipo. Si la rúbrica exige intervención con participantes o modelo avanzado validado en población real, esas condiciones continúan abiertas y deben acordarse con el docente; no se sustituyen con una web publicada o con estos escenarios. Antes de una operación real se requieren responsable efectivo, canales, centros y controles probados. La demostración académica sigue utilizando los servicios gratuitos existentes, sin facturación vinculada.
