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
