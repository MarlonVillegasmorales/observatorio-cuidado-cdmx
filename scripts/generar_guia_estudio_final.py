#!/usr/bin/env python3
"""Guía de estudio visual: cifras trazables, comprensión y contribución individual."""
from pathlib import Path
from decimal import Decimal
import json, textwrap, html, zipfile, hashlib
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
import fitz
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/entrega/guia_estudio_final'; OUT.mkdir(parents=True,exist_ok=True)
PNG=OUT/'infografias';PNG.mkdir(exist_ok=True)
for name,file in [('Regular','DejaVuSans.ttf'),('Bold','DejaVuSans-Bold.ttf')]:pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/'+file))
B='#7036C4';D='#4C1D95';BG='#F6F3FC';S='#EDE9FE';T='#075E55';MINT='#E1F4EF';INK='#19152F';M='#475569';WHITE='#FFFFFF';GREY='#D9D3E6'
W,H=540,720
trace=json.loads((ROOT/'docs/entrega/presentacion_final/version_narrativa_12/TRAZABILIDAD.json').read_text())
evaldata=json.loads((ROOT/'data/evaluacion_algoritmo/evaluacion.json').read_text())
assert evaldata['numero_casos']==114 and evaldata['permutaciones']['ordenes_con_distintos_ganadores']==99
fee=Decimal(trace['ejemplo']['aportacion_anual']);hire=Decimal(trace['ejemplo']['costo_referencia_por_contratacion'])
assert (hire*3-fee).quantize(Decimal('.01'))==Decimal('10399.93')
pages=[]
def page(title,sub,source,challenge):
 p={'title':title,'sub':sub,'source':source,'challenge':challenge,'blocks':[]};pages.append(p);return p
# Positions use a top-left origin; all text is measured before drawing.
def box(p,x,y,w,h,label,body,fill=WHITE):p['blocks'].append(('box',x,y,w,h,label,body,fill))
def metric(p,x,y,w,value,label,fill=S):p['blocks'].append(('metric',x,y,w,value,label,fill))
def flow(p,y,items):p['blocks'].append(('flow',y,items))
def bar(p,y,labels,values):p['blocks'].append(('bar',y,labels,values))
def people(p,y,count,colored):p['blocks'].append(('people',y,count,colored))

p=page('Explica el proyecto en un minuto','01 · Tu mapa para estudiar','Base: CONTEXTO_PROYECTO.md; presentación final de 12 láminas.','Explica problema, producto, propuestas y límite sin leer.')
box(p,32,147,476,108,'EL PROBLEMA','El cuidado recae de forma desigual y la información sobre servicios está dispersa. Puede dificultar conciliar empleo y cuidado.')
flow(p,280,['Datos','Evidencia','Decisión'])
box(p,32,358,228,127,'LO QUE CONSTRUIMOS','Un observatorio: reúne fuentes, muestra territorio y compara opciones y escenarios.')
box(p,276,358,232,127,'LO QUE PROPONEMOS','Orientación pública y estudio de zonas; colaboración empresarial para financiar cuidado.',MINT)
box(p,32,505,476,101,'FRASE DE CIERRE','Tenemos una herramienta y una propuesta sustentada. Aún no medimos reducción de renuncias ni operamos un piloto con familias.',S)

p=page('Quién sostiene el cuidado','02 · México, ENASIC 2022 · Personas de 15 años o más','INEGI, ENASIC 2022, p. 1. Cálculo con cifras publicadas redondeadas.','¿Cómo obtuvimos 23.8 millones y a qué población corresponde?')
metric(p,32,149,476,'75.1%','De las personas cuidadoras eran mujeres.')
people(p,287,4,3)
flow(p,385,['31.7 millones','× 75.1%','≈ 23.8 millones'])
box(p,32,466,476,132,'QUÉ SIGNIFICA','Aproximadamente 23.8 millones de mujeres cuidadoras en México. Incluye adolescentes de 15 a 17 años. No es una cifra exclusiva de CDMX ni de Iztapalapa.',MINT)

p=page('Discapacidad y dependencia','03 · Dos poblaciones distintas, una necesidad visible','INEGI, ENASIC 2022, pp. 14 y 26. Definición de discapacidad o dependencia de la encuesta.','¿Por qué no sumamos 2.25 a los 23.8 millones?')
metric(p,32,148,476,'5.6 millones','Personas en el grupo de discapacidad o dependencia.')
flow(p,287,['2.8 millones','× 80.3%','≈ 2.25 millones'])
box(p,32,370,476,105,'CUIDADORAS PRINCIPALES','2.25 millones es una estimación de mujeres cuidadoras principales de ese grupo. No se suman a las de la lámina anterior.',MINT)
box(p,32,496,476,110,'CÓMO LO INCLUIMOS','Reconocemos esta carga y la accesibilidad. El presupuesto mostrado es infantil: no cubre automáticamente cuidado especializado de adultos ni implica que toda discapacidad sea dependencia.')

p=page('El vínculo con el empleo','04 · Aprende el denominador antes que el porcentaje','IMCO, publicación 16/10/2023, con base en ENASIC 2022.','¿Nueve de cada diez mujeres renuncian? Explica por qué esa lectura es incorrecta.')
metric(p,32,148,476,'9 de cada 10','De quienes salen del mercado laboral por cuidados, son mujeres.')
people(p,290,10,9)
box(p,32,386,476,101,'SÍ PODEMOS DECIR','Las salidas por cuidados afectan principalmente a mujeres. El conjunto observado son las personas que salen por ese motivo.',MINT)
box(p,32,509,476,95,'NO SE DEDUCE DE ESA CIFRA','Qué porcentaje de todas las renuncias femeninas se debe a cuidados. Nuestro 20% posterior es un supuesto, no sale de este dato.')

p=page('Por qué Iztapalapa','05 · Territorio, directorio y calidad de información','Censo 2020; calidad_directorio.json; auditoría de cinco fichas institucionales de 2020.','¿Cero vacantes fechadas significa que no hay lugares disponibles?')
metric(p,32,148,476,'103,148','Niñas y niños de 0 a 4 años · Censo 2020.')
flow(p,286,['42 sedes','5 fichas cotejadas','0 vacantes fechadas'])
box(p,32,372,476,103,'LA DECISIÓN','Usarlo como caso demostrativo y piloto territorial propuesto. El directorio reúne fuentes y años distintos; no es un censo actual.',MINT)
box(p,32,495,476,112,'DISTINGUE ESTAS TRES COSAS','Horario: cuándo atiende. Capacidad: cuántas plazas se reportan. Vacante fechada: lugar disponible con una fecha de verificación. Tener capacidad no prueba disponibilidad.')

p=page('Qué propone el enfoque público','06 · Orientar y planear, sin condicionar al empleador','Ficha del programa; Evalúa, pp. 142–144 del informe / PDF 144–146.','¿Los 41 centros los ubicamos nosotros o los construyó el gobierno?')
metric(p,32,148,476,'41 centros','Propuestos por Evalúa para zonas prioritarias de Iztapalapa.')
flow(p,288,['Necesidad','Oferta existente','Accesibilidad'])
box(p,32,374,228,144,'ORIENTACIÓN GRATUITA','Consulta → comparación → contacto directo con el centro. Sin exigir empleador o aportación empresarial.',MINT)
box(p,276,374,232,144,'PLANEACIÓN TERRITORIAL','Estudiar población, vulnerabilidad, proximidad y horarios. La app no optimiza ni autoriza predios.')
box(p,32,539,476,65,'ATRIBUCIÓN CORRECTA','Los 41 son una propuesta de Evalúa, no centros ya construidos ni sitios calculados por el equipo.',S)

p=page('Dónde está la ciencia de datos','07 · Cada transformación debe poder explicarse','ETL y GeoParquet del repositorio; fuentes, metadatos y evaluación documentados.','Explica una limpieza o decisión analítica concreta que puedas mostrar.')
flow(p,159,['Fuentes','Limpieza','Integración'])
flow(p,242,['Mapa','Escenarios','Evaluación'])
box(p,32,330,476,108,'EJEMPLO CONCRETO','Homologar nombres de alcaldías, conservar unidades y años, registrar faltantes e integrar datos al territorio. Después visualizar y comparar con límites explícitos.',MINT)
box(p,32,459,228,144,'ETL EN PALABRAS SIMPLES','Extraer información, transformarla para hacerla consistente y cargarla como datos preparados.')
box(p,276,459,232,144,'NO EXIGE APRENDIZAJE AUTOMÁTICO','Aquí hay análisis descriptivo, análisis geográfico, simulación y evaluación de reglas. No se entrenó un predictor de renuncias.')

p=page('Cómo funciona el algoritmo','08 · Reglas explicables y una limitación demostrada','Evaluación: 114 casos sintéticos; 100 permutaciones. Motor centros-v1.','¿Puede cambiar el resultado si cambia el orden de solicitudes?')
flow(p,153,['Tipo y días','Horario y radio','Cupo'])
box(p,32,244,476,88,'MECANISMO','Revisa solicitudes por orden y recomienda una opción compatible cercana. Es greedy: resuelve cada paso sin optimizar el conjunto completo.')
flow(p,355,['11 solicitudes','8 compatibles','5 recomendadas'])
box(p,32,438,228,164,'QUÉ PROBAMOS','Cero violaciones de restricciones en los casos ejecutados. En 100 órdenes del caso base hubo 5 recomendaciones, pero 99 cambiaron quiénes las recibían.',MINT)
box(p,276,438,232,164,'CONTRAEJEMPLO','Dos solicitudes y dos plazas: si entra primero la flexible, se atiende 1; si entra primero la restringida, se atienden 2. No garantiza el mejor resultado global.')

p=page('Cómo se conectan las aplicaciones','09 · Arquitectura gratuita de la demostración','docs/ARQUITECTURA.md; README.md. No se comprueba de nuevo la disponibilidad pública al crear esta guía.','¿Streamlit es la API de Flutter? ¿Firebase guarda expedientes de familias?')
box(p,32,147,476,103,'FLUTTER EN FIREBASE HOSTING','Interfaz web de consulta: mapa, datos preparados, propuestas y navegación. Hosting publica los archivos de la aplicación.',S)
flow(p,278,['Flutter','Enlace de sección','Streamlit'])
box(p,32,364,476,105,'STREAMLIT EN PYTHON','Abre búsqueda sintética y simuladores. En el modo gratuito se usa como interfaz, no como una API llamada por Flutter.',MINT)
box(p,32,492,476,115,'DATOS Y COSTOS','La demo funciona sin una base de datos de familias. Firebase Hosting no prueba uso de Firestore. La API y persistencia opcionales del código no son un backend público operativo. Se usan planes gratuitos, sujetos a cuotas.')

p=page('De dónde sale el costo del centro','10 · Operación anual, no construcción ni costo del portal','Evalúa, p. 144 / PDF 146; insumos_costos.json; INPC del modelo.','Reconstruye la cuenta y explica por qué los centavos no son precisión presupuestaria.')
metric(p,32,148,476,'$14.62 millones','Operación anual indicativa de un centro infantil tipo.')
flow(p,286,['$562.58 millones','÷ 41 centros','Precio base 2024'])
box(p,32,374,476,100,'ACTUALIZACIÓN POR INPC','($562,580,000 ÷ 41) × (147.026 ÷ 137.949) = $14,624,331.31. INPC objetivo: octubre 2026; base elegida: diciembre 2024.',MINT)
box(p,32,496,476,111,'QUÉ ESTAMOS COSTEANDO','Centro de referencia de 117 lugares. Excluye construcción. No es presupuesto del observatorio, del programa de orientación o de atención especializada. Los insumos de Evalúa están redondeados.')

p=page('Cómo se repartiría el financiamiento','11 · Porcentajes y empresas son decisiones de escenario','comparacion_enfoques.json; costo operativo actualizado del centro.','¿El 25% ya lo aportan empresas? ¿Es una asociación formal?')
bar(p,164,['75% público','25% empresas'],[75,25])
flow(p,277,['$14.62 millones','× 25%','÷ 40 empresas'])
metric(p,32,363,476,'$7,617 al mes','Por empresa · $91,402.07 al año · Escenario hipotético.',MINT)
box(p,32,505,476,101,'QUÉ DEBE QUEDAR CLARO','No hay empresas comprometidas ni convenio formal. Compartir el financiamiento no reduce por sí solo el costo del servicio. No se condiciona el acceso de una familia a su empleador.')

p=page('De dónde salen los seis casos','12 · Sigue la cadena: referencia → supuesto → resultado','BMV 2025, p. 184; investigación mexicana adicional; escenario financiero.','Identifica qué parte de cada cuenta está publicada y qué parte elegimos.')
flow(p,157,['450 mujeres','× 6.6%','≈ 30 salidas'])
box(p,32,242,476,82,'PRIMER PASO','450 es una plantilla hipotética. El 6.6% es rotación voluntaria femenina reportada por BMV, no un promedio de CDMX.')
flow(p,349,['30 salidas','× 20%','6 por cuidado'])
box(p,32,432,476,73,'SEGUNDO PASO','20% por cuidado es un supuesto sin estimación local compatible. No se deduce del dato 9 de cada 10.',S)
flow(p,534,['6 casos','× 50%','3 evitados'])

p=page('Cuándo habría ahorro empresarial','13 · Resultado condicional, no promesa','BMV $33,934 por contratación; aportación anual exacta $91,402.07.','Calcula el saldo con dos casos evitados y explica por qué puede ser negativo.')
metric(p,32,148,476,'+$10,400','Saldo anual hipotético si se evitan 3 renuncias con reemplazo.',MINT)
flow(p,286,['3 × $33,934','$101,802 bruto','− $91,402 aporte'])
box(p,32,373,228,139,'SI NO SE LOGRAN 3','0 casos: −$91,402\n1 caso: −$57,468\n2 casos: −$23,534\n3 casos: +$10,400')
box(p,276,373,232,139,'PUNTO DE EQUILIBRIO','$91,402.07 ÷ $33,934 = 2.6935 casos equivalentes. Al menos tres casos enteros bajo estas condiciones.',S)
box(p,32,535,476,73,'CONDICIONES','50% es un efecto optimista supuesto. Debe haber acceso efectivo al apoyo, un reemplazo por caso y costo comparable y evitable.')

p=page('Qué aportan los casos mexicanos','14 · Antecedentes de operación y permanencia','IFC 2025, Gentera p. 20 / PDF 22; IFC 2022, Altex–Hipocampus p. 10.','¿Por qué el 40% de Altex no sirve como reducción anual de renuncias?')
metric(p,32,148,476,'95% · Gentera','Permanencia ≥12 meses entre mujeres que regresaron de maternidad.')
box(p,32,288,476,90,'QUÉ DEMUESTRA','Hay una alianza operativa Gentera–Advenio y permanencia reportada. El dato no aísla la causa ni corresponde solo a usuarias de guardería.')
metric(p,32,405,476,'40% · Altex','De 46 usuarios declaró rechazar otra oferta para conservar el cuidado.',MINT)
box(p,32,545,476,65,'QUÉ NO DEMUESTRA','Encuesta 2021 a usuarios: no es reducción de renuncias ni eficacia validada de nuestro programa.')

p=page('Qué hacemos con los datos','15 · Privacidad: situación actual y diseño futuro','Aviso integral v1.1, informe v1.1 y arquitectura. Aviso académico, no habilitación operativa.','¿Una empresa que aporta dinero puede recibir nombres o diagnósticos?')
flow(p,158,['Fuentes públicas','Datos agregados','Ejemplos sintéticos'])
box(p,32,243,476,102,'HOY','Consulta del mapa sin registrar familias. No se solicitan expedientes clínicos ni diagnósticos. El aviso se consulta dentro de la aplicación.',MINT)
box(p,32,367,228,147,'EN UN PILOTO FUTURO','Solo criterios mínimos de orientación y contacto si hace falta respuesta. Los centros tramitarían la inscripción por separado. No se envían expedientes al empleador.')
box(p,276,367,232,147,'RESPONSABLE Y DERECHOS','El responsable privado del aviso es hipotético. ARCO: acceso, rectificación, cancelación y oposición. Debe existir identidad y canal real antes de captar datos.')
box(p,32,536,476,70,'NO CONFUNDIR DOCUMENTO CON CONTROL','Los plazos de conservación de 30/90 días son diseño propuesto, no borrado automático implementado. No hay certificación ISO acreditada.',S)

p=page('Qué sí podemos demostrar','16 · Clasifica cada afirmación antes de usarla','Presentación narrativa; ficha del programa; evidencia técnica y fuentes.','Di un resultado real, un cálculo, un supuesto y una evaluación pendiente.')
box(p,32,148,476,91,'1 · DATO PUBLICADO','75.1% de cuidadoras; 103,148 menores en Iztapalapa; $33,934 por contratación. Cada dato conserva su fuente, año y población.',MINT)
box(p,32,259,476,91,'2 · RESULTADO CALCULADO','23.8 millones de mujeres; aportación de $7,617 al mes; saldo de $10,400. Debemos explicar las cuentas y sus entradas.')
box(p,32,370,476,91,'3 · SUPUESTO','450 mujeres, 20% por cuidado, 50% de reducción, 40 empresas y reparto 75/25. Definen el ejercicio, no describen resultados observados.',S)
box(p,32,481,476,125,'4 · NO MEDIDO O NO EJECUTADO','No piloto con familias, convenios, nuevas obras ni reducción real de renuncias. No sumar cifras de años o edades distintas ni presentar nómina B2G como recaudación adicional causada por el proyecto.')

p=page('Defiende tu aportación individual','17 · La evidencia debe corresponder a trabajo real','Criterios enviados por la jefa de carrera; registros reales del proyecto.','Completa una ficha de tu trabajo y explica un archivo o una decisión sin ayuda.')
flow(p,157,['Lo que hice','La evidencia','Lo que aprendí'])
box(p,32,246,476,109,'COMPLETA CON TUS PROPIAS ACCIONES','Participé en…\nTomé o discutí esta decisión…\nPuedo mostrar este archivo, versión, revisión o ejercicio…',MINT)
box(p,32,377,476,109,'PREPARA UNA DEMOSTRACIÓN','Explica qué problema resolviste, por qué elegiste esa opción y cómo verificaste el resultado. Reproduce una cuenta o localiza la fuente frente al docente.')
box(p,32,508,476,99,'LÍMITE DE LA EVIDENCIA','Un commit identifica una cuenta, no prueba por sí solo toda la autoría intelectual. Conserva también borradores, correcciones y razones. No inventes participación ni reconstruyas una bitácora como si fuera histórica.',S)

p=page('Explica el uso de IA y el aprendizaje','18 · Transparencia, criterio y dominio propio','Criterios de evaluación recibidos; documentación y colaboración de este proyecto.','¿Qué hizo la IA, qué decidiste tú y qué puedes comprobar?')
box(p,32,148,476,119,'RECONOCE EL ALCANCE REAL','En este proceso se usó IA para investigar, redactar, programar y preparar materiales. Explica con precisión qué adoptaste, qué revisaste y qué puedes defender; no lo reduzcas a corrección de estilo si fue más amplio.',S)
flow(p,295,['Verificar fuente','Rehacer cuenta','Justificar decisión'])
box(p,32,381,476,100,'INTEGRACIÓN DE APRENDIZAJES','Conecta métodos con las UCA que realmente cursaste: análisis de datos → preparación; programación → app; finanzas → escenarios; ética/derecho → privacidad; evaluación → pruebas.')
box(p,32,503,476,105,'SI TODAVÍA NO LO DOMINAS','No afirmes que ya lo revisaste. Abre la fuente, identifica la población, repite el cálculo y explícalo sin leer. Estudiar mejora la defensa; no sustituye aportaciones que no se realizaron.',MINT)

p=page('Ensayo de preguntas difíciles','19 · Responde primero sin consultar la guía','Respuestas completas y preguntas adicionales en REPASO_INTERACTIVO.html.','Grábate: 45–60 segundos por respuesta, con una cifra y su límite.')
for i,(q,a) in enumerate([
 ('¿Por qué invertiría una empresa?','Por un posible beneficio de retención. En nuestro escenario, al menos tres casos con reemplazo cubrirían el aporte; no garantizamos lograrlos.'),
 ('¿Por qué debe participar el gobierno?','Porque proponemos acceso y planeación territorial sin depender del empleador, apoyados en necesidades y oferta documentadas.'),
 ('¿No es solamente una página web?','El producto integra fuentes, calidad, territorio, escenarios y evaluación de reglas. Debemos mostrar ese proceso y sus decisiones.'),
 ('¿Qué les falta para demostrar impacto?','Operación autorizada, datos actuales, participantes, seguimiento y un diseño de comparación. Una app publicada no demuestra efecto causal.')]):
 box(p,32,148+i*116,476,98,q,a,MINT if i%2==0 else WHITE)

p=page('Tu ruta de repaso antes del lunes','20 · Comprender, practicar, demostrar','Guía de estudio; presentación de 12 láminas; respaldo de datos y cálculos.','Haz la presentación completa sin leer y revisa solo los puntos que aún confundes.')
box(p,32,148,476,96,'SESIÓN 1 · 45 MINUTOS','Fichas 1–9: explica problema, datos, territorio, algoritmo y app. Abre ENASIC y localiza una cifra. Practica navegar a mapa, propuesta y privacidad.')
box(p,32,266,476,96,'SESIÓN 2 · 45 MINUTOS','Fichas 10–16: reconstruye costo, aportación y saldo. Cambia de tres a dos casos evitados. Distingue dato, cálculo y supuesto.',MINT)
box(p,32,384,476,96,'SESIÓN 3 · 30 MINUTOS','Fichas 17–19: prepara tu evidencia individual, explica el uso real de IA y contesta el repaso interactivo. Lo que no puedas explicar requiere revisión.')
box(p,32,502,476,104,'ENSAYO FINAL · 15 MINUTOS','Presenta en 10–12 minutos y responde tres preguntas al azar. Lleva PDF local, PowerPoint y respaldo de fuentes. Si una cifra no la recuerdas, consulta su fuente; no improvises un dato.',S)

# Preguntas para recuperación activa: respuestas ocultas al abrir el HTML.
qa=[
 ('¿Cuál es la propuesta en una frase?','Organizar evidencia de cuidado para orientar a familias, apoyar planeación pública y comparar colaboración empresarial; no administrar centros o asegurar plazas.'),
 ('¿Cómo obtuvimos los 23.8 millones?','31.7 millones de personas cuidadoras de 15 años o más × 75.1% = 23,806,700 ≈ 23.8 millones de mujeres. México, ENASIC 2022, p. 1; entradas redondeadas.'),
 ('¿De dónde salen los 2.25 millones?','2.8 millones de personas cuidadoras principales de personas con discapacidad o dependencia × 80.3% = 2,248,400. ENASIC 2022, p. 26. No se suman a los 23.8 millones.'),
 ('¿Qué significa nueve de cada diez?','Entre quienes salen del mercado laboral por cuidados, nueve de cada diez son mujeres. No estima la proporción de todas las renuncias femeninas por esa causa.'),
 ('¿Por qué Iztapalapa?','Caso territorial con 103,148 habitantes de 0–4 años en 2020 y un directorio de 42 sedes documentadas. Además, Evalúa presenta propuestas de ampliación allí. No es prueba de demanda actual.'),
 ('¿Qué significa cero vacantes fechadas?','No hay información incorporada con una vacante y su fecha. No significa que los centros tengan cero lugares. Capacidad, horario y disponibilidad son campos distintos.'),
 ('¿Quién propuso los 41 centros?','Evalúa, no el equipo. Son centros propuestos para zonas prioritarias de Iztapalapa, no obras realizadas, predios autorizados o ubicaciones optimizadas por nuestra app.'),
 ('¿Dónde está la ciencia de datos?','En integrar fuentes, limpiar y homologar, conservar metadatos y universos, analizar territorio y calidad, simular escenarios y evaluar reglas reproducibles. No se entrenó un predictor de renuncias.'),
 ('¿Qué hace el matching?','Filtra por verificación sintética, tipo, días, horario, radio y cupo, procesa solicitudes por orden y usa distancia haversiana como referencia. No calcula tiempos reales de viaje ni admisión.'),
 ('¿Qué limitación encontramos?','El orden puede cambiar quién recibe recomendación y cuántas se logran. El contraejemplo de dos casos produce 1 o 2 recomendaciones. Las 100 permutaciones del caso base mantuvieron 5, pero 99 cambiaron el conjunto seleccionado.'),
 ('¿Los 114 casos son personas?','No: 14 escenarios controlados y 100 permutaciones sintéticas. Evalúan propiedades técnicas; no eficacia social o justicia distributiva.'),
 ('¿Cómo se conectan Firebase y Streamlit?','Flutter está publicado como archivos en Firebase Hosting y abre herramientas Python en Streamlit mediante enlaces. Streamlit es una interfaz, no la API de Flutter en esta configuración.'),
 ('¿De dónde salen los $14.62 millones?','($562,580,000 ÷ 41) × (147.026 ÷ 137.949) = $14,624,331.31. Operación anual infantil de referencia Evalúa actualizada por INPC; no construcción, costo del portal ni presupuesto completo del programa.'),
 ('¿Cómo llegamos a $7,617 por mes?','$14,624,331.31 × 25% ÷ 40 empresas ÷ 12 meses = $7,616.84 ≈ $7,617. 25% y 40 empresas son supuestos. No hay aportaciones comprometidas.'),
 ('¿Las 30 salidas están observadas?','No. Elegimos una empresa hipotética con 450 mujeres y aplicamos 6.6%, referencia BMV de rotación voluntaria femenina: 29.7 ≈ 30. No es un pronóstico representativo de Iztapalapa.'),
 ('¿El 20% por cuidado y el 50% de reducción son reales?','Son supuestos. No encontramos una fracción local compatible para el 20%. El 50% es un escenario optimista, no eficacia demostrada. La publicidad de un proveedor no lo valida causalmente.'),
 ('¿$33,934 es el costo de una renuncia?','Es el costo promedio de contratación reportado por BMV en 2025, p. 184. Es una referencia parcial y sectorial, no el costo total de cada renuncia. Su uso supone comparabilidad y evitabilidad.'),
 ('¿Cómo calculamos $10,400?','3 casos por cuidado evitados que requerían reemplazo × $33,934 = $101,802. Menos $91,402.07 de aportación anual = $10,399.93 ≈ $10,400 netos hipotéticos.'),
 ('¿Qué pasa si solo se evitan dos casos?','2 × $33,934 − $91,402.07 = −$23,534.07. El aporte no se recupera por este componente. Con cero casos el saldo es −$91,402.07.'),
 ('¿A cuántos casos equivale el equilibrio?','$91,402.07 ÷ $33,934 = 2.6935 casos equivalentes; al menos 3 casos enteros bajo el modelo. No demuestra que el apoyo los vaya a lograr.'),
 ('¿Qué reporta Gentera?','Entre mujeres que regresaban de maternidad, 95% permanecía al menos 12 meses. IFC 2025 cita a Gentera. No se limita a usuarias de guardería ni prueba un efecto causal exclusivo del cuidado.'),
 ('¿Qué reporta Altex–Hipocampus?','En encuesta 2021 a 46 madres y padres usuarios, 40% declaró rechazar otra oferta para conservar el servicio. Es conducta declarada de una muestra seleccionada, no una caída de 40% de las renuncias.'),
 ('¿Una persona con discapacidad queda fuera?','La orientación no debe excluir por discapacidad y debe confirmar accesibilidad y apoyos. El alcance operativo propuesto sigue siendo infantil 0–5; no hay servicio especializado de adultos ni captación de diagnósticos.'),
 ('¿Qué reciben las empresas sobre familias?','En el diseño solo indicadores públicos agregados o escenarios sintéticos, no listas, contactos, salud o expedientes. Aportar dinero no autoriza acceso a datos familiares.'),
 ('¿Quién es el responsable del aviso?','El aviso 1.1 describe una asociación privada hipotética. No es una entidad constituida ni un canal operativo. Financiamiento público no cambia automáticamente el régimen jurídico del responsable.'),
 ('¿Qué significan 5.5% y 10.7% en la app?', 'Evalúa reportó para 2023 cobertura en CACI públicos de jornada completa para niñas y niños de 0–2 años: 5.5% en Iztapalapa y 10.7% en CDMX, sin preescolar. El resto no equivale a población sin ningún cuidado. No se combina con el Censo 0–4 de 2020 como una misma población.'),
 ('¿Qué pasa en el escenario financiero adverso?', 'Con costo 15% mayor y 20 empresas, manteniendo el presupuesto público de referencia y la aportación por empresa, el faltante mixto es $4,021,691.11. Se requerirían 64 empresas en total, 44 más que las 20 de ese perfil. Son umbrales del modelo, no empresas confirmadas.'),
 ('¿Por qué el simulador de la app muestra otros números?', 'La app también conserva ESC_001, con costos sintéticos propios. El ejemplo de la presentación usa BMV $33,934 y una aportación calculada para el centro. Son ejercicios distintos: no mezclar sus parámetros ni sumar beneficios entre ellos.'),
 ('¿Cómo demostrar tu participación?','Mostrar una acción real, su evidencia y la razón de una decisión; explicar un archivo o repetir un cálculo. No atribuirte trabajo ajeno ni presentar commits como prueba suficiente de toda autoría.'),
 ('¿Cómo explicar el uso de IA?','Describir honestamente qué investigación, programación, redacción y materiales produjo con apoyo de IA, qué revisaste tú, qué decisiones tomaste y qué sabes explicar. No inventar validaciones o minimizar su alcance.'),
 ('¿Qué harías para probar impacto?','Validar operación y fuentes; definir participantes con acceso efectivo, indicadores y seguimiento; construir una comparación adecuada y revisar sesgos. Publicar una app o observar un antes/después aislado no acredita causalidad.')
]

c=canvas.Canvas(str(OUT/'GUIA_VISUAL_ESTUDIO.pdf'),pagesize=(W,H));c.setTitle('Guía visual de estudio · Observatorio del cuidado');c.setAuthor('Equipo del Observatorio')
def rect(x,y,w,h,color,r=12):c.setFillColor(HexColor(color));c.roundRect(x,H-y-h,w,h,r,stroke=0,fill=1)
def lines(value,width,size,bold=False):
 font='Bold' if bold else 'Regular';result=[]
 for para in value.split('\n'):
  row=''
  for word in para.split():
   t=(row+' '+word).strip()
   if row and pdfmetrics.stringWidth(t,font,size)>width:result.append(row);row=word
   else:row=t
  result.append(row)
 return result
records=[]
def txt(x,y,w,h,value,size=14,bold=False,color=INK):
 wrapped=lines(value,w,size,bold);leading=size*1.28
 assert leading*len(wrapped)<=h+1,(len(records)+1,value,len(wrapped)*leading,h)
 c.setFont('Bold' if bold else 'Regular',size);c.setFillColor(HexColor(color))
 for i,row in enumerate(wrapped):c.drawString(x,H-y-size-i*leading,row)
for n,p in enumerate(pages,1):
 rect(0,0,W,H,BG,0);rect(32,26,25,25,B,7);txt(37,29,18,22,'♥',15,True,WHITE)
 txt(66,31,442,20,'Observatorio del cuidado · CDMX | Guía de estudio',10,True,D)
 txt(32,68,476,58,p['title'],22,True)
 txt(32,126,476,23,p['sub'],10,True,B)
 for typ,*args in p['blocks']:
  if typ=='box':
   x,y,w,h,label,body,fill=args;rect(x,y,w,h,fill);txt(x+15,y+12,w-30,40 if w<250 else 23,label,11,True,T if fill==MINT else D)
   ly=len(lines(label,w-30,11,True))*14.08
   txt(x+15,y+14+ly,w-30,h-20-ly,body,12.3)
  elif typ=='metric':
   x,y,w,value,label,fill=args;rect(x,y,w,118,fill);txt(x+18,y+12,w-36,57,value,36,True,T if fill==MINT else D);txt(x+18,y+72,w-36,40,label,13,True)
  elif typ=='flow':
   y,items=args;gap=16;ww=(476-(len(items)-1)*gap)/len(items)
   for i,it in enumerate(items):
    x=32+i*(ww+gap);rect(x,y,ww,56,B if i==0 else S,9);ls=lines(it,ww-12,12,True);txt(x+6,y+((56-len(ls)*15.36)/2)-1,ww-12,50,it,12,True,WHITE if i==0 else D)
    if i<len(items)-1:txt(x+ww+2,y+18,14,22,'→',12,True,D)
  elif typ=='people':
   y,count,colored=args;step=43 if count==10 else 74;start=(W-count*step)/2
   for i in range(count):
    x=start+i*step;c.setFillColor(HexColor(B if i<colored else GREY));c.circle(x+step/2,H-y-10,8,stroke=0,fill=1);rect(x+step/2-9,y+23,18,34,B if i<colored else GREY,5)
   if count==4:txt(32,y+67,476,20,'Tres figuras resaltadas ≈ tres de cada cuatro.',11,False,M)
  elif typ=='bar':
   y,labels,values=args;xx=32
   for label,v,col in zip(labels,values,[B,T]):
    ww=476*v/100;rect(xx,y,ww,54,col,0);xx+=ww
   txt(32,y+70,300,30,labels[0],18,True,D);txt(345,y+70,163,30,labels[1],17,True,T)
 txt(32,627,476,35,p['source'],8.3,False,M)
 rect(32,666,476,35,MINT,8);txt(42,674,456,25,'SIN MIRAR: '+p['challenge'],8.9,True,T)
 txt(490,704,26,15,f'{n:02}',8,True,M);c.showPage();records.append(p)
c.save()
# Imágenes verticales para estudiar desde el teléfono.
doc=fitz.open(OUT/'GUIA_VISUAL_ESTUDIO.pdf');assert len(doc)==20
for n,p in enumerate(doc,1):p.get_pixmap(matrix=fitz.Matrix(1.65,1.65),alpha=False).save(PNG/f'{n:02}.png')
# Texto accesible y editable, con las mismas fichas y las referencias completas.
md=['# Guía de estudio · Observatorio del cuidado','', '20 infografías. Estudia primero sin mirar las respuestas y consulta las fuentes cuando no puedas explicar una cifra. Esta guía no acredita por sí sola participación individual.','']
for n,p in enumerate(pages,1):
 md += [f"## {n:02}. {p['title']}",'',p['sub'],'']
 for typ,*args in p['blocks']:
  if typ=='box':md += ['**'+args[4]+'**',args[5],'']
  elif typ=='metric':md += ['**'+args[3]+'** — '+args[4],'']
  elif typ=='flow':md += [' → '.join(args[1]),'']
  elif typ=='bar':md += [' / '.join(args[1]),'']
 md+=['**Repasa sin mirar:** '+p['challenge'],'','Fuente: '+p['source'],'']
md+=['## Referencias originales','']
for k,v in trace['fuentes'].items():md += ['- '+k+': '+v]
md+=['','## Respuestas para el ensayo','']
for q,a in qa:md += ['### '+q,'',a,'']
md+=['## Mi aportación real · ficha para completar','', 'No es una bitácora histórica ni una atribución automática. Completa solo acciones que realizaste.','', '| Acción o decisión propia | Fecha real si se conoce | Archivo, versión o evidencia | Cómo la verifiqué | Qué puedo explicar |','| --- | --- | --- | --- | --- |','| | | | | |','| | | | | |','| | | | | |','', 'Según la carta recibida, el uso de IA no constituye por sí mismo una falta; se evalúan la aportación intelectual y los aprendizajes. La deducción indicada es individual, no automática para el equipo.\n\nRelaciona cada acción con el nombre real de tu UCA y un aprendizaje concreto. Si no participaste en una tarea, estudia su fundamento sin atribuirte la ejecución.']
(OUT/'GUIA_Y_RESPUESTAS.md').write_text('\n'.join(md)+'\n')
css='''body{margin:0;background:#f6f3fc;color:#19152f;font:18px/1.6 system-ui,sans-serif}main{max-width:900px;margin:auto;padding:24px}h1,h2{color:#4c1d95;line-height:1.2}a{color:#4c1d95}details{background:white;margin:14px 0;padding:20px;border-radius:14px;border-left:5px solid #7036c4}summary{font-weight:700;cursor:pointer}details p{background:#e1f4ef;padding:15px;border-radius:10px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px}.grid img{width:100%;height:auto;border-radius:12px}.tip{background:#ede9fe;padding:18px;border-radius:12px}nav a{margin-right:15px}button{padding:12px;background:#7036c4;color:white;border:0;border-radius:8px;font:inherit}@media print{details{break-inside:avoid}details p{display:block}.grid{display:none}}'''
web=['<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Repaso · Observatorio del cuidado</title><style>'+css+'</style><main><h1>Estudia, explica y comprueba</h1><p>Guía del Observatorio del cuidado · 20 infografías y 31 preguntas. Funciona sin conexión después de extraer el ZIP.</p><nav><a href="#fichas">Infografías</a><a href="#preguntas">Preguntas</a><a href="GUIA_VISUAL_ESTUDIO.pdf">PDF</a><a href="GUIA_Y_RESPUESTAS.md">Fuentes y ficha individual</a></nav><p class="tip">Responde sin abrir la solución. Después comprueba cifra, fuente, población y límite. Comprender esta guía no sustituye una contribución individual que no realizaste.</p><h2 id="fichas">Infografías para repasar</h2><div class="grid">']
for n,p in enumerate(pages,1):web.append(f'<a href="infografias/{n:02}.png"><img loading="lazy" src="infografias/{n:02}.png" alt="{html.escape(p["title"])}"><span>{n:02}. {html.escape(p["title"])}</span></a>')
web+=['</div><h2 id="preguntas">Ensayo de defensa oral</h2><p>Intenta responder en 45–60 segundos. Abrir una respuesta no es evidencia de dominio; repítela después con tus palabras.</p>']
for i,(q,a) in enumerate(qa,1):web.append('<details><summary>'+str(i)+'. '+html.escape(q)+'</summary><p>'+html.escape(a)+'</p></details>')
web+=['<h2>Fuentes originales</h2>']
for k,v in trace['fuentes'].items():web.append('<p><a href="'+html.escape(v,quote=True)+'">'+html.escape(k)+'</a></p>')
web+=['<p>Consulta la ficha individual en el texto editable. No se publican ni se inventan nombres, testimonios o registros de participación.</p></main></html>']
(OUT/'REPASO_INTERACTIVO.html').write_text(''.join(web))
# Paquete local completo; conserva las rutas de las imágenes.
with zipfile.ZipFile(OUT/'KIT_ESTUDIO_OFFLINE.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in [OUT/'GUIA_VISUAL_ESTUDIO.pdf',OUT/'GUIA_Y_RESPUESTAS.md',OUT/'REPASO_INTERACTIVO.html',*sorted(PNG.glob('*.png'))]:z.write(f,f.relative_to(OUT))
(OUT/'README.md').write_text('# Guía de estudio final\n\n20 infografías, PDF, texto accesible y 31 preguntas de recuperación activa. El kit ZIP funciona sin conexión tras extraerlo y abrir REPASO_INTERACTIVO.html.\n\nBasado en la presentación narrativa de 12 láminas, las fuentes cotejadas, la arquitectura, el aviso 1.1 y la evaluación sintética. No acredita participación individual ni reemplaza la revisión de las fuentes. No atribuye a estudiantes tareas o verificaciones no comprobadas.\n\nRegenerar: `python scripts/generar_guia_estudio_final.py`.\n')
print(json.dumps({'infografias':len(doc),'preguntas':len(qa),'directorio':str(OUT)},ensure_ascii=False))
