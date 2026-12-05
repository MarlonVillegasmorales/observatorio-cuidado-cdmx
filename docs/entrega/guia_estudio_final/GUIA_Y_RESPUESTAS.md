# Guía de estudio · Observatorio del cuidado

20 infografías. Estudia primero sin mirar las respuestas y consulta las fuentes cuando no puedas explicar una cifra. Esta guía no acredita por sí sola participación individual.

## 01. Explica el proyecto en un minuto

01 · Tu mapa para estudiar

**EL PROBLEMA**
El cuidado recae de forma desigual y la información sobre servicios está dispersa. Puede dificultar conciliar empleo y cuidado.

Datos → Evidencia → Decisión

**LO QUE CONSTRUIMOS**
Un observatorio: reúne fuentes, muestra territorio y compara opciones y escenarios.

**LO QUE PROPONEMOS**
Orientación pública y estudio de zonas; colaboración empresarial para financiar cuidado.

**FRASE DE CIERRE**
Tenemos una herramienta y una propuesta sustentada. Aún no medimos reducción de renuncias ni operamos un piloto con familias.

**Repasa sin mirar:** Explica problema, producto, propuestas y límite sin leer.

Fuente: Base: CONTEXTO_PROYECTO.md; presentación final de 12 láminas.

## 02. Quién sostiene el cuidado

02 · México, ENASIC 2022 · Personas de 15 años o más

**75.1%** — De las personas cuidadoras eran mujeres.

31.7 millones → × 75.1% → ≈ 23.8 millones

**QUÉ SIGNIFICA**
Aproximadamente 23.8 millones de mujeres cuidadoras en México. Incluye adolescentes de 15 a 17 años. No es una cifra exclusiva de CDMX ni de Iztapalapa.

**Repasa sin mirar:** ¿Cómo obtuvimos 23.8 millones y a qué población corresponde?

Fuente: INEGI, ENASIC 2022, p. 1. Cálculo con cifras publicadas redondeadas.

## 03. Discapacidad y dependencia

03 · Dos poblaciones distintas, una necesidad visible

**5.6 millones** — Personas en el grupo de discapacidad o dependencia.

2.8 millones → × 80.3% → ≈ 2.25 millones

**CUIDADORAS PRINCIPALES**
2.25 millones es una estimación de mujeres cuidadoras principales de ese grupo. No se suman a las de la lámina anterior.

**CÓMO LO INCLUIMOS**
Reconocemos esta carga y la accesibilidad. El presupuesto mostrado es infantil: no cubre automáticamente cuidado especializado de adultos ni implica que toda discapacidad sea dependencia.

**Repasa sin mirar:** ¿Por qué no sumamos 2.25 a los 23.8 millones?

Fuente: INEGI, ENASIC 2022, pp. 14 y 26. Definición de discapacidad o dependencia de la encuesta.

## 04. El vínculo con el empleo

04 · Aprende el denominador antes que el porcentaje

**9 de cada 10** — De quienes salen del mercado laboral por cuidados, son mujeres.

**SÍ PODEMOS DECIR**
Las salidas por cuidados afectan principalmente a mujeres. El conjunto observado son las personas que salen por ese motivo.

**NO SE DEDUCE DE ESA CIFRA**
Qué porcentaje de todas las renuncias femeninas se debe a cuidados. Nuestro 20% posterior es un supuesto, no sale de este dato.

**Repasa sin mirar:** ¿Nueve de cada diez mujeres renuncian? Explica por qué esa lectura es incorrecta.

Fuente: IMCO, publicación 16/10/2023, con base en ENASIC 2022.

## 05. Por qué Iztapalapa

05 · Territorio, directorio y calidad de información

**103,148** — Niñas y niños de 0 a 4 años · Censo 2020.

42 sedes → 5 fichas cotejadas → 0 vacantes fechadas

**LA DECISIÓN**
Usarlo como caso demostrativo y piloto territorial propuesto. El directorio reúne fuentes y años distintos; no es un censo actual.

**DISTINGUE ESTAS TRES COSAS**
Horario: cuándo atiende. Capacidad: cuántas plazas se reportan. Vacante fechada: lugar disponible con una fecha de verificación. Tener capacidad no prueba disponibilidad.

**Repasa sin mirar:** ¿Cero vacantes fechadas significa que no hay lugares disponibles?

Fuente: Censo 2020; calidad_directorio.json; auditoría de cinco fichas institucionales de 2020.

## 06. Qué propone el enfoque público

06 · Orientar y planear, sin condicionar al empleador

**41 centros** — Propuestos por Evalúa para zonas prioritarias de Iztapalapa.

Necesidad → Oferta existente → Accesibilidad

**ORIENTACIÓN GRATUITA**
Consulta → comparación → contacto directo con el centro. Sin exigir empleador o aportación empresarial.

**PLANEACIÓN TERRITORIAL**
Estudiar población, vulnerabilidad, proximidad y horarios. La app no optimiza ni autoriza predios.

**ATRIBUCIÓN CORRECTA**
Los 41 son una propuesta de Evalúa, no centros ya construidos ni sitios calculados por el equipo.

**Repasa sin mirar:** ¿Los 41 centros los ubicamos nosotros o los construyó el gobierno?

Fuente: Ficha del programa; Evalúa, pp. 142–144 del informe / PDF 144–146.

## 07. Dónde está la ciencia de datos

07 · Cada transformación debe poder explicarse

Fuentes → Limpieza → Integración

Mapa → Escenarios → Evaluación

**EJEMPLO CONCRETO**
Homologar nombres de alcaldías, conservar unidades y años, registrar faltantes e integrar datos al territorio. Después visualizar y comparar con límites explícitos.

**ETL EN PALABRAS SIMPLES**
Extraer información, transformarla para hacerla consistente y cargarla como datos preparados.

**NO EXIGE APRENDIZAJE AUTOMÁTICO**
Aquí hay análisis descriptivo, análisis geográfico, simulación y evaluación de reglas. No se entrenó un predictor de renuncias.

**Repasa sin mirar:** Explica una limpieza o decisión analítica concreta que puedas mostrar.

Fuente: ETL y GeoParquet del repositorio; fuentes, metadatos y evaluación documentados.

## 08. Cómo funciona el algoritmo

08 · Reglas explicables y una limitación demostrada

Tipo y días → Horario y radio → Cupo

**MECANISMO**
Revisa solicitudes por orden y recomienda una opción compatible cercana. Es greedy: resuelve cada paso sin optimizar el conjunto completo.

11 solicitudes → 8 compatibles → 5 recomendadas

**QUÉ PROBAMOS**
Cero violaciones de restricciones en los casos ejecutados. En 100 órdenes del caso base hubo 5 recomendaciones, pero 99 cambiaron quiénes las recibían.

**CONTRAEJEMPLO**
Dos solicitudes y dos plazas: si entra primero la flexible, se atiende 1; si entra primero la restringida, se atienden 2. No garantiza el mejor resultado global.

**Repasa sin mirar:** ¿Puede cambiar el resultado si cambia el orden de solicitudes?

Fuente: Evaluación: 114 casos sintéticos; 100 permutaciones. Motor centros-v1.

## 09. Cómo se conectan las aplicaciones

09 · Arquitectura gratuita de la demostración

**FLUTTER EN FIREBASE HOSTING**
Interfaz web de consulta: mapa, datos preparados, propuestas y navegación. Hosting publica los archivos de la aplicación.

Flutter → Enlace de sección → Streamlit

**STREAMLIT EN PYTHON**
Abre búsqueda sintética y simuladores. En el modo gratuito se usa como interfaz, no como una API llamada por Flutter.

**DATOS Y COSTOS**
La demo funciona sin una base de datos de familias. Firebase Hosting no prueba uso de Firestore. La API y persistencia opcionales del código no son un backend público operativo. Se usan planes gratuitos, sujetos a cuotas.

**Repasa sin mirar:** ¿Streamlit es la API de Flutter? ¿Firebase guarda expedientes de familias?

Fuente: docs/ARQUITECTURA.md; README.md. No se comprueba de nuevo la disponibilidad pública al crear esta guía.

## 10. De dónde sale el costo del centro

10 · Operación anual, no construcción ni costo del portal

**$14.62 millones** — Operación anual indicativa de un centro infantil tipo.

$562.58 millones → ÷ 41 centros → Precio base 2024

**ACTUALIZACIÓN POR INPC**
($562,580,000 ÷ 41) × (147.026 ÷ 137.949) = $14,624,331.31. INPC objetivo: octubre 2026; base elegida: diciembre 2024.

**QUÉ ESTAMOS COSTEANDO**
Centro de referencia de 117 lugares. Excluye construcción. No es presupuesto del observatorio, del programa de orientación o de atención especializada. Los insumos de Evalúa están redondeados.

**Repasa sin mirar:** Reconstruye la cuenta y explica por qué los centavos no son precisión presupuestaria.

Fuente: Evalúa, p. 144 / PDF 146; insumos_costos.json; INPC del modelo.

## 11. Cómo se repartiría el financiamiento

11 · Porcentajes y empresas son decisiones de escenario

75% público / 25% empresas

$14.62 millones → × 25% → ÷ 40 empresas

**$7,617 al mes** — Por empresa · $91,402.07 al año · Escenario hipotético.

**QUÉ DEBE QUEDAR CLARO**
No hay empresas comprometidas ni convenio formal. Compartir el financiamiento no reduce por sí solo el costo del servicio. No se condiciona el acceso de una familia a su empleador.

**Repasa sin mirar:** ¿El 25% ya lo aportan empresas? ¿Es una asociación formal?

Fuente: comparacion_enfoques.json; costo operativo actualizado del centro.

## 12. De dónde salen los seis casos

12 · Sigue la cadena: referencia → supuesto → resultado

450 mujeres → × 6.6% → ≈ 30 salidas

**PRIMER PASO**
450 es una plantilla hipotética. El 6.6% es rotación voluntaria femenina reportada por BMV, no un promedio de CDMX.

30 salidas → × 20% → 6 por cuidado

**SEGUNDO PASO**
20% por cuidado es un supuesto sin estimación local compatible. No se deduce del dato 9 de cada 10.

6 casos → × 50% → 3 evitados

**Repasa sin mirar:** Identifica qué parte de cada cuenta está publicada y qué parte elegimos.

Fuente: BMV 2025, p. 184; investigación mexicana adicional; escenario financiero.

## 13. Cuándo habría ahorro empresarial

13 · Resultado condicional, no promesa

**+$10,400** — Saldo anual hipotético si se evitan 3 renuncias con reemplazo.

3 × $33,934 → $101,802 bruto → − $91,402 aporte

**SI NO SE LOGRAN 3**
0 casos: −$91,402
1 caso: −$57,468
2 casos: −$23,534
3 casos: +$10,400

**PUNTO DE EQUILIBRIO**
$91,402.07 ÷ $33,934 = 2.6935 casos equivalentes. Al menos tres casos enteros bajo estas condiciones.

**CONDICIONES**
50% es un efecto optimista supuesto. Debe haber acceso efectivo al apoyo, un reemplazo por caso y costo comparable y evitable.

**Repasa sin mirar:** Calcula el saldo con dos casos evitados y explica por qué puede ser negativo.

Fuente: BMV $33,934 por contratación; aportación anual exacta $91,402.07.

## 14. Qué aportan los casos mexicanos

14 · Antecedentes de operación y permanencia

**95% · Gentera** — Permanencia ≥12 meses entre mujeres que regresaron de maternidad.

**QUÉ DEMUESTRA**
Hay una alianza operativa Gentera–Advenio y permanencia reportada. El dato no aísla la causa ni corresponde solo a usuarias de guardería.

**40% · Altex** — De 46 usuarios declaró rechazar otra oferta para conservar el cuidado.

**QUÉ NO DEMUESTRA**
Encuesta 2021 a usuarios: no es reducción de renuncias ni eficacia validada de nuestro programa.

**Repasa sin mirar:** ¿Por qué el 40% de Altex no sirve como reducción anual de renuncias?

Fuente: IFC 2025, Gentera p. 20 / PDF 22; IFC 2022, Altex–Hipocampus p. 10.

## 15. Qué hacemos con los datos

15 · Privacidad: situación actual y diseño futuro

Fuentes públicas → Datos agregados → Ejemplos sintéticos

**HOY**
Consulta del mapa sin registrar familias. No se solicitan expedientes clínicos ni diagnósticos. El aviso se consulta dentro de la aplicación.

**EN UN PILOTO FUTURO**
Solo criterios mínimos de orientación y contacto si hace falta respuesta. Los centros tramitarían la inscripción por separado. No se envían expedientes al empleador.

**RESPONSABLE Y DERECHOS**
El responsable privado del aviso es hipotético. ARCO: acceso, rectificación, cancelación y oposición. Debe existir identidad y canal real antes de captar datos.

**NO CONFUNDIR DOCUMENTO CON CONTROL**
Los plazos de conservación de 30/90 días son diseño propuesto, no borrado automático implementado. No hay certificación ISO acreditada.

**Repasa sin mirar:** ¿Una empresa que aporta dinero puede recibir nombres o diagnósticos?

Fuente: Aviso integral v1.1, informe v1.1 y arquitectura. Aviso académico, no habilitación operativa.

## 16. Qué sí podemos demostrar

16 · Clasifica cada afirmación antes de usarla

**1 · DATO PUBLICADO**
75.1% de cuidadoras; 103,148 menores en Iztapalapa; $33,934 por contratación. Cada dato conserva su fuente, año y población.

**2 · RESULTADO CALCULADO**
23.8 millones de mujeres; aportación de $7,617 al mes; saldo de $10,400. Debemos explicar las cuentas y sus entradas.

**3 · SUPUESTO**
450 mujeres, 20% por cuidado, 50% de reducción, 40 empresas y reparto 75/25. Definen el ejercicio, no describen resultados observados.

**4 · NO MEDIDO O NO EJECUTADO**
No piloto con familias, convenios, nuevas obras ni reducción real de renuncias. No sumar cifras de años o edades distintas ni presentar nómina B2G como recaudación adicional causada por el proyecto.

**Repasa sin mirar:** Di un resultado real, un cálculo, un supuesto y una evaluación pendiente.

Fuente: Presentación narrativa; ficha del programa; evidencia técnica y fuentes.

## 17. Defiende tu aportación individual

17 · La evidencia debe corresponder a trabajo real

Lo que hice → La evidencia → Lo que aprendí

**COMPLETA CON TUS PROPIAS ACCIONES**
Participé en…
Tomé o discutí esta decisión…
Puedo mostrar este archivo, versión, revisión o ejercicio…

**PREPARA UNA DEMOSTRACIÓN**
Explica qué problema resolviste, por qué elegiste esa opción y cómo verificaste el resultado. Reproduce una cuenta o localiza la fuente frente al docente.

**LÍMITE DE LA EVIDENCIA**
Un commit identifica una cuenta, no prueba por sí solo toda la autoría intelectual. Conserva también borradores, correcciones y razones. No inventes participación ni reconstruyas una bitácora como si fuera histórica.

**Repasa sin mirar:** Completa una ficha de tu trabajo y explica un archivo o una decisión sin ayuda.

Fuente: Criterios enviados por la jefa de carrera; registros reales del proyecto.

## 18. Explica el uso de IA y el aprendizaje

18 · Transparencia, criterio y dominio propio

**RECONOCE EL ALCANCE REAL**
En este proceso se usó IA para investigar, redactar, programar y preparar materiales. Explica con precisión qué adoptaste, qué revisaste y qué puedes defender; no lo reduzcas a corrección de estilo si fue más amplio.

Verificar fuente → Rehacer cuenta → Justificar decisión

**INTEGRACIÓN DE APRENDIZAJES**
Conecta métodos con las UCA que realmente cursaste: análisis de datos → preparación; programación → app; finanzas → escenarios; ética/derecho → privacidad; evaluación → pruebas.

**SI TODAVÍA NO LO DOMINAS**
No afirmes que ya lo revisaste. Abre la fuente, identifica la población, repite el cálculo y explícalo sin leer. Estudiar mejora la defensa; no sustituye aportaciones que no se realizaron.

**Repasa sin mirar:** ¿Qué hizo la IA, qué decidiste tú y qué puedes comprobar?

Fuente: Criterios de evaluación recibidos; documentación y colaboración de este proyecto.

## 19. Ensayo de preguntas difíciles

19 · Responde primero sin consultar la guía

**¿Por qué invertiría una empresa?**
Por un posible beneficio de retención. En nuestro escenario, al menos tres casos con reemplazo cubrirían el aporte; no garantizamos lograrlos.

**¿Por qué debe participar el gobierno?**
Porque proponemos acceso y planeación territorial sin depender del empleador, apoyados en necesidades y oferta documentadas.

**¿No es solamente una página web?**
El producto integra fuentes, calidad, territorio, escenarios y evaluación de reglas. Debemos mostrar ese proceso y sus decisiones.

**¿Qué les falta para demostrar impacto?**
Operación autorizada, datos actuales, participantes, seguimiento y un diseño de comparación. Una app publicada no demuestra efecto causal.

**Repasa sin mirar:** Grábate: 45–60 segundos por respuesta, con una cifra y su límite.

Fuente: Respuestas completas y preguntas adicionales en REPASO_INTERACTIVO.html.

## 20. Tu ruta de repaso antes del lunes

20 · Comprender, practicar, demostrar

**SESIÓN 1 · 45 MINUTOS**
Fichas 1–9: explica problema, datos, territorio, algoritmo y app. Abre ENASIC y localiza una cifra. Practica navegar a mapa, propuesta y privacidad.

**SESIÓN 2 · 45 MINUTOS**
Fichas 10–16: reconstruye costo, aportación y saldo. Cambia de tres a dos casos evitados. Distingue dato, cálculo y supuesto.

**SESIÓN 3 · 30 MINUTOS**
Fichas 17–19: prepara tu evidencia individual, explica el uso real de IA y contesta el repaso interactivo. Lo que no puedas explicar requiere revisión.

**ENSAYO FINAL · 15 MINUTOS**
Presenta en 10–12 minutos y responde tres preguntas al azar. Lleva PDF local, PowerPoint y respaldo de fuentes. Si una cifra no la recuerdas, consulta su fuente; no improvises un dato.

**Repasa sin mirar:** Haz la presentación completa sin leer y revisa solo los puntos que aún confundes.

Fuente: Guía de estudio; presentación de 12 láminas; respaldo de datos y cálculos.

## Referencias originales

- ENASIC: https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2023/ENASIC/ENASIC_23.pdf
- IMCO: https://imco.org.mx/nueve-de-cada-10-personas-que-dejan-el-mercado-laboral-por-realizar-cuidados-son-mujeres/
- BMV: https://www.bmv.com.mx/docs-pub/informeAnual/Informe%20Anual%20Integrado%20Grupo%20BMV_2025.pdf
- Evalua: https://www.evalua.cdmx.gob.mx/storage/app/media/2024/se/ee/cuidados/evaluacion-cuidados-vf.pdf
- Gentera_IFC: https://www.ifc.org/content/dam/ifc/doc/2025/family-friendly-policies-in-the-private-sector-in-mexico-en.pdf
- Altex_IFC: https://www.ifc.org/content/dam/ifc/doc/mgrt/202206-ifc-grupo-altex-mexico-childcare-es.pdf

## Respuestas para el ensayo

### ¿Cuál es la propuesta en una frase?

Organizar evidencia de cuidado para orientar a familias, apoyar planeación pública y comparar colaboración empresarial; no administrar centros o asegurar plazas.

### ¿Cómo obtuvimos los 23.8 millones?

31.7 millones de personas cuidadoras de 15 años o más × 75.1% = 23,806,700 ≈ 23.8 millones de mujeres. México, ENASIC 2022, p. 1; entradas redondeadas.

### ¿De dónde salen los 2.25 millones?

2.8 millones de personas cuidadoras principales de personas con discapacidad o dependencia × 80.3% = 2,248,400. ENASIC 2022, p. 26. No se suman a los 23.8 millones.

### ¿Qué significa nueve de cada diez?

Entre quienes salen del mercado laboral por cuidados, nueve de cada diez son mujeres. No estima la proporción de todas las renuncias femeninas por esa causa.

### ¿Por qué Iztapalapa?

Caso territorial con 103,148 habitantes de 0–4 años en 2020 y un directorio de 42 sedes documentadas. Además, Evalúa presenta propuestas de ampliación allí. No es prueba de demanda actual.

### ¿Qué significa cero vacantes fechadas?

No hay información incorporada con una vacante y su fecha. No significa que los centros tengan cero lugares. Capacidad, horario y disponibilidad son campos distintos.

### ¿Quién propuso los 41 centros?

Evalúa, no el equipo. Son centros propuestos para zonas prioritarias de Iztapalapa, no obras realizadas, predios autorizados o ubicaciones optimizadas por nuestra app.

### ¿Dónde está la ciencia de datos?

En integrar fuentes, limpiar y homologar, conservar metadatos y universos, analizar territorio y calidad, simular escenarios y evaluar reglas reproducibles. No se entrenó un predictor de renuncias.

### ¿Qué hace el matching?

Filtra por verificación sintética, tipo, días, horario, radio y cupo, procesa solicitudes por orden y usa distancia haversiana como referencia. No calcula tiempos reales de viaje ni admisión.

### ¿Qué limitación encontramos?

El orden puede cambiar quién recibe recomendación y cuántas se logran. El contraejemplo de dos casos produce 1 o 2 recomendaciones. Las 100 permutaciones del caso base mantuvieron 5, pero 99 cambiaron el conjunto seleccionado.

### ¿Los 114 casos son personas?

No: 14 escenarios controlados y 100 permutaciones sintéticas. Evalúan propiedades técnicas; no eficacia social o justicia distributiva.

### ¿Cómo se conectan Firebase y Streamlit?

Flutter está publicado como archivos en Firebase Hosting y abre herramientas Python en Streamlit mediante enlaces. Streamlit es una interfaz, no la API de Flutter en esta configuración.

### ¿De dónde salen los $14.62 millones?

($562,580,000 ÷ 41) × (147.026 ÷ 137.949) = $14,624,331.31. Operación anual infantil de referencia Evalúa actualizada por INPC; no construcción, costo del portal ni presupuesto completo del programa.

### ¿Cómo llegamos a $7,617 por mes?

$14,624,331.31 × 25% ÷ 40 empresas ÷ 12 meses = $7,616.84 ≈ $7,617. 25% y 40 empresas son supuestos. No hay aportaciones comprometidas.

### ¿Las 30 salidas están observadas?

No. Elegimos una empresa hipotética con 450 mujeres y aplicamos 6.6%, referencia BMV de rotación voluntaria femenina: 29.7 ≈ 30. No es un pronóstico representativo de Iztapalapa.

### ¿El 20% por cuidado y el 50% de reducción son reales?

Son supuestos. No encontramos una fracción local compatible para el 20%. El 50% es un escenario optimista, no eficacia demostrada. La publicidad de un proveedor no lo valida causalmente.

### ¿$33,934 es el costo de una renuncia?

Es el costo promedio de contratación reportado por BMV en 2025, p. 184. Es una referencia parcial y sectorial, no el costo total de cada renuncia. Su uso supone comparabilidad y evitabilidad.

### ¿Cómo calculamos $10,400?

3 casos por cuidado evitados que requerían reemplazo × $33,934 = $101,802. Menos $91,402.07 de aportación anual = $10,399.93 ≈ $10,400 netos hipotéticos.

### ¿Qué pasa si solo se evitan dos casos?

2 × $33,934 − $91,402.07 = −$23,534.07. El aporte no se recupera por este componente. Con cero casos el saldo es −$91,402.07.

### ¿A cuántos casos equivale el equilibrio?

$91,402.07 ÷ $33,934 = 2.6935 casos equivalentes; al menos 3 casos enteros bajo el modelo. No demuestra que el apoyo los vaya a lograr.

### ¿Qué reporta Gentera?

Entre mujeres que regresaban de maternidad, 95% permanecía al menos 12 meses. IFC 2025 cita a Gentera. No se limita a usuarias de guardería ni prueba un efecto causal exclusivo del cuidado.

### ¿Qué reporta Altex–Hipocampus?

En encuesta 2021 a 46 madres y padres usuarios, 40% declaró rechazar otra oferta para conservar el servicio. Es conducta declarada de una muestra seleccionada, no una caída de 40% de las renuncias.

### ¿Una persona con discapacidad queda fuera?

La orientación no debe excluir por discapacidad y debe confirmar accesibilidad y apoyos. El alcance operativo propuesto sigue siendo infantil 0–5; no hay servicio especializado de adultos ni captación de diagnósticos.

### ¿Qué reciben las empresas sobre familias?

En el diseño solo indicadores públicos agregados o escenarios sintéticos, no listas, contactos, salud o expedientes. Aportar dinero no autoriza acceso a datos familiares.

### ¿Quién es el responsable del aviso?

El aviso 1.1 describe una asociación privada hipotética. No es una entidad constituida ni un canal operativo. Financiamiento público no cambia automáticamente el régimen jurídico del responsable.

### ¿Qué significan 5.5% y 10.7% en la app?

Evalúa reportó para 2023 cobertura en CACI públicos de jornada completa para niñas y niños de 0–2 años: 5.5% en Iztapalapa y 10.7% en CDMX, sin preescolar. El resto no equivale a población sin ningún cuidado. No se combina con el Censo 0–4 de 2020 como una misma población.

### ¿Qué pasa en el escenario financiero adverso?

Con costo 15% mayor y 20 empresas, manteniendo el presupuesto público de referencia y la aportación por empresa, el faltante mixto es $4,021,691.11. Se requerirían 64 empresas en total, 44 más que las 20 de ese perfil. Son umbrales del modelo, no empresas confirmadas.

### ¿Por qué el simulador de la app muestra otros números?

La app también conserva ESC_001, con costos sintéticos propios. El ejemplo de la presentación usa BMV $33,934 y una aportación calculada para el centro. Son ejercicios distintos: no mezclar sus parámetros ni sumar beneficios entre ellos.

### ¿Cómo demostrar tu participación?

Mostrar una acción real, su evidencia y la razón de una decisión; explicar un archivo o repetir un cálculo. No atribuirte trabajo ajeno ni presentar commits como prueba suficiente de toda autoría.

### ¿Cómo explicar el uso de IA?

Describir honestamente qué investigación, programación, redacción y materiales produjo con apoyo de IA, qué revisaste tú, qué decisiones tomaste y qué sabes explicar. No inventar validaciones o minimizar su alcance.

### ¿Qué harías para probar impacto?

Validar operación y fuentes; definir participantes con acceso efectivo, indicadores y seguimiento; construir una comparación adecuada y revisar sesgos. Publicar una app o observar un antes/después aislado no acredita causalidad.

## Mi aportación real · ficha para completar

No es una bitácora histórica ni una atribución automática. Completa solo acciones que realizaste.

| Acción o decisión propia | Fecha real si se conoce | Archivo, versión o evidencia | Cómo la verifiqué | Qué puedo explicar |
| --- | --- | --- | --- | --- |
| | | | | |
| | | | | |
| | | | | |

Según la carta recibida, el uso de IA no constituye por sí mismo una falta; se evalúan la aportación intelectual y los aprendizajes. La deducción indicada es individual, no automática para el equipo.

Relaciona cada acción con el nombre real de tu UCA y un aprendizaje concreto. Si no participaste en una tarea, estudia su fundamento sin atribuirte la ejecución.
