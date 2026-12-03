#!/usr/bin/env python3
"""Presentación editable y PDF con el branding real y evidencia del cierre académico."""
from pathlib import Path
import json
import hashlib
from decimal import Decimal
from html import escape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/entrega/presentacion_final';OUT.mkdir(parents=True,exist_ok=True)
W,H=13.333333,7.5
BRAND='7036C4';DARK='4C1D95';SOFT='EDE9FE';PAGE='F6F3FC';INK='19152F';MUTED='475569';WHITE='FFFFFF';GREEN='E1F4EF';ORANGE='FFEAD9'

def read(path):return json.loads((ROOT/path).read_text())
COST=read('data/analisis_cierre/costos_calculados.json')
SCENARIOS=read('cliente_flutter/assets/data/comparacion_enfoques.json')['escenarios']
DIS=read('data/analisis_cierre/contexto_discapacidad.json')
SOURCES=read('data/analisis_cierre/fuentes_verificadas.json')
EVAL=read('data/evaluacion_algoritmo/evaluacion.json')
assert DIS['porcentaje_mujeres']==70.7 and EVAL['numero_casos']==114
assert [s['valores']['empresas_equilibrio'] for s in SCENARIOS]==[24,40,64]
assert abs(Decimal(COST['costo_actualizado_centro'])-Decimal('14624331.31'))<Decimal('.01')
for name,file in [('Deck','DejaVuSans.ttf'),('DeckBold','DejaVuSans-Bold.ttf')]:
 pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/'+file))

slides=[]

def slide(title,tag,source,notes,seconds=40):
 s={'title':title,'tag':tag,'source':source,'notes':notes,'seconds':seconds,'objects':[]};slides.append(s)
 rect(s,0,0,W,H,PAGE)
 rect(s,.42,.35,.12,.18,BRAND)
 text(s,.65,.31,8,.25,'OBSERVATORIO DEL CUIDADO · CDMX',12,DARK,True)
 text(s,.62,.77,12.05,1.1,title,30,INK,True)
 text(s,.64,1.92,12,.25,tag.upper(),12,BRAND,True)
 rect(s,.62,6.79,12.05,.015,'D9D3E6')
 text(s,.64,6.94,11.65,.43,source,10.5,MUTED)
 text(s,12.45,6.95,.3,.25,str(len(slides)),11,MUTED)
 return s

def rect(s,x,y,w,h,color,round=False):s['objects'].append(('rect',x,y,w,h,color,round))
def text(s,x,y,w,h,value,size=20,color=INK,bold=False):s['objects'].append(('text',x,y,w,h,str(value),size,color,bold))
def line(s,x1,y1,x2,y2,color=BRAND):s['objects'].append(('line',x1,y1,x2,y2,color))
def card(s,x,y,w,h,value,label,detail='',fill=WHITE,size=38):
 rect(s,x,y,w,h,fill,True)
 text(s,x+.22,y+.20,w-.44,.75,value,size,DARK,True)
 text(s,x+.22,y+1.03,w-.44,.7,label,18,INK,True)
 if detail:text(s,x+.22,y+1.88,w-.44,h-2.03,detail,15,MUTED)

def band(s,y,value,fill=SOFT):
 rect(s,.64,y,12.03,.57,fill,True);text(s,.86,y+.13,11.6,.34,value,15,DARK,True)

s=slide('El cuidado tiene un costo.\n¿Qué podemos hacer con los datos?', '1 · El problema documentado',
 'Evalúa, análisis ENUT 2019: p. 77 del informe / 79 del PDF. CDMX, cuidado en el propio hogar por dependencia asociada a discapacidad.',
 'APERTURA: «¿Sabían que, en CDMX, en 2019, siete de cada diez personas que cuidaban en su propio hogar a personas dependientes por discapacidad eran mujeres y adolescentes? El cuidado también plantea preguntas para las empresas. Nuestro proyecto organiza información y permite explorar cuándo una intervención podría ser sostenible». La población es de 12 años o más. Son 209,335 mujeres/adolescentes de 296,203 personas cuidadoras. No es una estadística de renuncias ni de todo el cuidado infantil. No contamos con una serie que pruebe que las renuncias estén aumentando. Este antecedente de género no cambia el alcance infantil de la propuesta.',45)
text(s,.8,2.65,4,1.35,'70.7%',74,DARK,True)
text(s,5.0,2.65,7.2,.75,'Mujeres y adolescentes',27,INK,True)
text(s,5.0,3.45,7.2,1.0,'Entre quienes cuidaban en su hogar a personas dependientes por discapacidad.',21,INK)
text(s,.85,4.65,11.6,.7,'CDMX · 2019 · Personas cuidadoras de 12 años o más',20,MUTED)
band(s,5.65,'Nuestra pregunta: ¿cómo orientar decisiones y evaluar una propuesta sostenible?')

s=slide('El costo empresarial es una pregunta\nque podemos poner a prueba','2 · Referencia real, sin prometer ahorro',
 'Grupo BMV, Informe Anual Integrado 2025: contratación p. 184; Sala de Lactancia p. 198. Autorreporte empresarial.',
 'Grupo BMV reporta un costo promedio de contratación de $33,934 en 2025 y una Sala de Lactancia. Es evidencia de que una empresa publica costos de contratación y apoyos relacionados con cuidados. No vincula causalmente ambos datos. El costo es sectorial: financiero; no es el costo completo de reemplazar a cualquier persona ni de empresas de Iztapalapa. No se utiliza para calcular el ejemplo sintético posterior. Transición: «Para saber qué podría aportar nuestro proyecto, primero delimitamos dónde actuar y con qué información».',35)
card(s,.65,2.5,5.8,2.95,'$33,934','Costo promedio de contratación','Referencia publicada por Grupo BMV · 2025',size=46)
card(s,6.7,2.5,5.97,2.95,'Un antecedente','Sala de Lactancia reportada','Muestra un apoyo existente; no demuestra retorno.',fill=SOFT,size=30)
band(s,5.8,'Hipótesis a evaluar: si se evitan bajas, ¿el ahorro supuesto cubriría la intervención?')

s=slide('¿Por qué estudiar Iztapalapa?','3 · Dos indicadores separados que justifican el territorio',
 'Evalúa: cobertura 2023, p. 99 / PDF 101. INEGI: Censo 2020, datos abiertos agregados por alcaldía.',
 'Primer criterio: cobertura de CACI públicos de jornada completa para niñas y niños de 0 a 2 años en 2023: 5.5% frente a 10.7% de CDMX. Son 5.2 puntos porcentuales de diferencia sobre cifras redondeadas; no afirma que Iztapalapa sea la de menor cobertura. Segundo: 103,148 habitantes de 0 a 4 años en 2020, 21.49% del grupo en CDMX y mayor volumen absoluto en el preparado. No combinamos años ni edades para calcular demanda o déficit actual. Esta delimitación no prueba una prioridad óptima.',45)
rect(s,.65,2.45,6.5,3.75,WHITE,True)
text(s,.9,2.68,5.9,.5,'Cobertura pública · 0–2 años · 2023',20,INK,True)
for y,name,v,col in [(3.55,'Iztapalapa',5.5,BRAND),(4.65,'CDMX',10.7,'A78BFA')]:
 text(s,.95,y,1.7,.35,name,17)
 rect(s,2.8,y+.02,3.1*v/12,.28,col)
 text(s,2.8+3.1*v/12+.12,y-.04,1,.4,f'{v:.1f}%',19,DARK,True)
card(s,7.4,2.45,5.27,3.75,'103,148','Habitantes de 0 a 4 años','Censo 2020 · 21.49% del grupo en CDMX. No equivale a demanda.',fill=SOFT,size=43)

s=slide('Antes de prometer lugares,\nhay que conocer la información','4 · Calidad documental como resultado del proyecto',
 'Directorio multianual del proyecto. Cinco fichas cotejadas con documento del Congreso CDMX de 2020, PDF pp. 4–5.',
 'En Iztapalapa hay 42 sedes compiladas, 37 con horario y ninguna con vacantes fechadas incorporadas. No tener ese dato no significa que no haya lugares. Revisamos cinco fichas de una misma fuente histórica de 2020: muestra intencional, no representativa. Ejemplo Apolocalco: Camino Real esquina Michoacán, colonia San Francisco Apolocalco, horario documentado 09:00–13:00. No hubo llamada o visita. No acreditamos operación actual, edades, accesibilidad, coordenadas ni cupos. La aportación es trazabilidad de información.',40)
card(s,.65,2.5,3.85,2.6,'42','Sedes documentadas','Compilación; no censo actual.',size=48)
card(s,4.75,2.5,3.85,2.6,'37 / 42','Con horario incorporado','88.1% del directorio local.',fill=SOFT,size=43)
card(s,8.85,2.5,3.82,2.6,'0','Con vacantes fechadas','Dato desconocido ≠ cero lugares.',fill=ORANGE,size=48)
text(s,.88,5.5,11.5,.85,'Cotejamos 5 fichas históricas: nombre, domicilio y horario.\nEjemplo demostrable: Apolocalco · fuente institucional de 2020.',20,INK,True)

s=slide('Nuestra respuesta: un observatorio\npara decisiones informadas','5 · Producto publicado y programa social propuesto',
 'Aplicaciones verificadas en el cierre técnico del 01/12/2026. La orientación con familias sigue siendo una propuesta.',
 'Mostrar la app, no todas las pestañas: Mapa → Iztapalapa → calidad → Apolocalco; después Alianza o Simuladores si hay tiempo. El usuario consulta datos públicos, compara indicadores y explora compatibilidad con solicitudes ficticias. El programa propuesto es Orientación informada para el cuidado infantil en Iztapalapa: personas adultas que buscan servicios para 0 a 5 años. La aplicación no administra centros, inscribe, reserva ni confirma disponibilidad. Tiene dos interfaces gratuitas: Flutter/Firebase y Streamlit para búsqueda y simuladores. URLs en la última diapositiva. Si la nube está en pausa, usar el recorrido en PDF como respaldo, sin afirmar ejecución en vivo.',40)
for x,n,title,desc in [( .65,'01','Localizar','Mapa y fichas con fuentes.'),(4.75,'02','Comparar','Territorio, cobertura y límites.'),(8.85,'03','Explorar','Escenarios y compatibilidad ficticia.')]:
 card(s,x,2.55,3.82,3.1,n,title,desc,fill=SOFT if n=='02' else WHITE,size=43)
band(s,6.0,'Orientar no es asignar: la disponibilidad y admisión se confirman con el centro.')

s=slide('Dos enfoques. El mismo servicio\ncomo referencia de comparación.','6 · Quién financia y quién orienta son decisiones distintas',
 'Ficha del programa social y modelo de escenarios del proyecto. No existen convenios o aportaciones comprometidas.',
 'El enfoque público propone acceso transparente y planeación territorial; en el modelo financiero recibe financiamiento público del 100% del costo central. La colaboración supone 75% público y 25% empresarial en la base central. La asociación privada hipotética que orientaría es diferente de la decisión de financiar un centro. No se compara calidad de gestión privada y pública ni se crea una APP formal. La orientación sería gratuita y no dependería del empleador. La cooperación redistribuye pagos, no reduce por sí sola el costo del mismo servicio.',45)
card(s,.65,2.5,5.85,3.38,'Enfoque público','Acceso y planeación territorial','Presupuesto público hipotético.\nOrientación gratuita, sin condición de empleador.',size=31)
card(s,6.75,2.5,5.92,3.38,'Colaboración','Participación empresarial','Base central: 75% público + 25% empresas.\nSin convenios acreditados.',fill=SOFT,size=33)
band(s,6.07,'La colaboración cambia quién paga; el costo del servicio sigue existiendo.')

s=slide('¿De dónde sale el costo del centro?','7 · Presupuesto de referencia, no inversión autorizada',
 'Evalúa: costo p. 144 / PDF 146 y opinión presupuestaria p. 34. INEGI: INPC diciembre 2024 y octubre 2026, p. 1.',
 'Evalúa propone 41 nuevos centros en Iztapalapa y $562.58 millones de operación anual a precios de 2024, con centro tipo de 117 lugares y sin obra. Dividimos entre 41 y actualizamos con INPC: 147.026 / 137.949. Diciembre 2024 es una convención porque la fuente no precisa mes. El resultado es $14,624,331.31 anuales; 14.62 millones redondeados. Es un índice general, no específico de cuidados. No corresponde al portal ni al programa de orientación. La inversión inicial, terreno, obra, adecuaciones y apoyos especializados requieren presupuesto propio. Los centavos son precisión aritmética, no presupuesto cotizado.',45)
card(s,.65,2.45,3.85,2.82,'$562.58 M','41 centros propuestos','Operación conjunta · precios de 2024.',size=36)
card(s,4.75,2.45,3.85,2.82,'× 1.0658','Actualización con INPC','Después de dividir el total entre 41.',fill=SOFT,size=35)
card(s,8.85,2.45,3.82,2.82,'$14.62 M','Por centro al año','Centro tipo de 117 lugares.',size=38)
text(s,.92,5.65,11.5,.8,'No es costo de construir, costo del portal ni inversión inicial total.\nLa apertura real exige cotizaciones y un presupuesto adicional.',20,INK,True)

s=slide('¿Qué pasa si cambia la participación?','8 · Simulación: gasto y aportaciones no están garantizados',
 'Modelo del proyecto: presupuesto mixto público y cuota por empresa fijos; perfiles exploratorios, sin probabilidades.',
 'La aportación pública mixta queda en $10,968,248.48 y la cuota anual por empresa en $91,402.07, calculada como 25% del costo central entre 40. Favorable: costo −10%, 60 empresas, umbral 24 y saldo positivo. Central: costo base, 40, umbral 40, equilibrio. Adverso: +15%, 20, umbral 64 y faltante mixto $4,021,691.11. Son 44 empresas adicionales al supuesto adverso, no empresas que aceptarán. El faltante público adverso es $2,193,649.70. El mixto agrega además $1,828,041.41 por menores aportaciones respecto de 40. No hay ahorro observado ni gasto autorizado por un saldo positivo.',50)
for x,scenario,fill in zip([.65,4.75,8.85],SCENARIOS,[WHITE,SOFT,ORANGE]):
 v=scenario['valores'];name=scenario['nombre']
 rect(s,x,2.45,3.82,3.45,fill,True)
 text(s,x+.22,2.67,3.38,.4,name,23,DARK,True)
 text(s,x+.22,3.28,3.38,.5,str(v['empresas'])+' empresas',26,INK,True)
 text(s,x+.22,4.00,3.38,.8,'Mínimo para equilibrar:\n'+str(v['empresas_equilibrio']),19)
 label='Sin faltante' if Decimal(v['mixto']['faltante'])==0 else 'Faltan $4.02 M/año'
 text(s,x+.22,5.1,3.38,.5,label,19,DARK,True)
band(s,6.05,'Cuota fija: $91,402 por empresa al año. En el adverso faltarían 44 empresas.')

s=slide('Un ahorro posible no es\nun ahorro demostrado','9 · Ejemplo empresarial completamente sintético',
 'ESC_001 del simulador: 2 bajas/año × $30,800 por baja × reducción supuesta de 20%. No utiliza el costo de BMV.',
 'Dos bajas al año y un costo sintético por baja de $30,800. Los componentes son 6,000 reclutamiento, 4,500 capacitación, 16,800 productividad y 3,500 administrativo. Suponer reducción de 20% produce 0.4 bajas evitadas esperadas, no una persona observada, y $12,320 de ahorro bruto. Con intervención de $10,000, el neto sería $2,320. Se necesitan 16.23% de reducción para equilibrar. Con efecto cero el saldo es −$10,000. Con intervención $100,000 la reducción necesaria es 162.34%, imposible por esta vía bajo los supuestos. Una fórmula de equilibrio no predice efecto. B2G estima flujos de nómina; no son recaudación adicional causada por el proyecto.',50)
card(s,.65,2.5,3.85,2.72,'$10,000','Costo de intervención','Supuesto anual explícito.',size=40)
card(s,4.75,2.5,3.85,2.72,'$12,320','Ahorro bruto supuesto','Si la reducción fuera de 20%.',fill=SOFT,size=40)
card(s,8.85,2.5,3.82,2.72,'$2,320','Beneficio neto hipotético','Ahorro bruto menos intervención.',size=40)
band(s,5.65,'Si el efecto fuera cero: resultado neto de −$10,000.',fill=ORANGE)

s=slide('Aquí está la ciencia de datos','10 · Preparación, análisis y evaluación reproducible',
 'Archivos del repositorio: hallazgos, costos y evaluación centros-v1. Casos sintéticos; no validación poblacional.',
 'Integramos fuentes, agregamos a alcaldías sin duplicar totales, distinguimos faltantes, calculamos indicadores y modelamos escenarios. El algoritmo filtra tipo, días/horario, radio geográfico y cupo, después cercanía. Se evaluó en 114 escenarios, incluyendo 100 permutaciones del mismo conjunto base con semilla 42. Siempre 5 recomendaciones en esas permutaciones, pero cambiaron los ganadores respecto del orden base en 99. No es una tasa de discriminación. Además se contrastó con máxima cardinalidad y se comprobó la referencia exhaustivamente en 30 casos pequeños. La conclusión es que el orden importa; no tenemos garantía de justicia distributiva ni impacto real.',45)
steps=[('Fuentes','Periodo y población'),('Preparación','Alcaldías y faltantes'),('Análisis','Indicadores y costos'),('Simulación','Reglas y escenarios')]
for i,(name,desc) in enumerate(steps):
 x=.65+i*3.08;rect(s,x,2.5,2.8,1.3,SOFT,True);text(s,x+.16,2.7,2.5,.4,name,21,DARK,True);text(s,x+.16,3.18,2.5,.35,desc,14,MUTED)
text(s,.85,4.28,11.6,.7,'114 escenarios sintéticos del algoritmo',30,DARK,True)
text(s,.88,5.18,11.6,.95,'En 100 órdenes: 5 recomendaciones siempre;\nlos ganadores cambiaron frente al orden base en 99.',21,INK,True)

s=slide('Orientación inclusiva,\ncon datos mínimos','11 · Programa propuesto y privacidad',
 'Ficha del programa social; aviso e informe v1.1. Controles operativos y responsable efectivo pendientes antes de captar familias.',
 'El programa de diseño atiende a personas adultas de Iztapalapa que buscan servicios infantiles de 0 a 5 años. No se condicionaría al empleo o aportaciones. El dato de discapacidad amplía la comprensión del cuidado, pero no acredita servicios especializados. Se deben confirmar edades, accesibilidad y apoyos directamente con cada centro. La consulta pública no exige registro familiar; la búsqueda usa ejemplos ficticios. No pedimos diagnósticos, CURP ni expedientes de menores. No se enviarían expedientes identificables a empleadores. El aviso está en la app; no equivale a certificación legal. No se ha realizado un piloto con personas.',35)
card(s,.65,2.5,3.85,3.25,'Acceso','Sin condición de empleador','Orientación propuesta para cuidado infantil de 0 a 5 años.',size=32)
card(s,4.75,2.5,3.85,3.25,'Inclusión','Confirmar apoyos','Sin prometer accesibilidad o atención especializada.',fill=GREEN,size=32)
card(s,8.85,2.5,3.82,3.25,'Privacidad','Consulta sin registro familiar','Sin diagnósticos ni expedientes para empresas.',fill=SOFT,size=31)

s=slide('De datos dispersos\na decisiones que se pueden explicar','12 · Cierre: qué demostramos y qué sigue',
 'Cierre documental y técnico al 01/12/2026. Sin piloto humano ni evaluación de impacto causal.',
 'CIERRE: «Demostramos que podemos reunir información trazable, comparar formas de financiamiento y explicar bajo qué supuestos una intervención se equilibraría. Tenemos una herramienta publicada y una propuesta social delimitada. El siguiente paso es confirmar oferta vigente, formalizar responsables y acuerdos, y evaluar con personas antes de afirmar impacto». No afirmar que ya redujimos renuncias, abrimos centros o atendimos familias. La publicación y las pruebas técnicas no sustituyen impacto. Los servicios gratuitos pueden pausarse; no se incorpora facturación. Equipo: Marlon integración, Karla datos/GIS y aportación jurídica, Azael simuladores/análisis empresarial. Enlace principal Firebase y complementario Streamlit.',35)
rect(s,.65,2.4,7.4,3.9,WHITE,True)
text(s,.9,2.67,6.9,.5,'Ya podemos defender',24,DARK,True)
text(s,.92,3.42,6.85,1.65,'Datos con fuentes y límites.\nEscenarios que se pueden reconstruir.\nPrototipo publicado y evaluado técnicamente.',23)
text(s,.92,5.47,6.85,.6,'Falta medir comprensión e impacto con personas.',17,MUTED,True)
rect(s,8.3,2.4,4.37,3.9,SOFT,True)
text(s,8.57,2.68,3.85,.5,'Ver el Observatorio',23,DARK,True)
text(s,8.57,3.48,3.85,1.3,'proyecto-cuidado-\n21dcb.web.app',22,DARK,True)
text(s,8.57,5.18,3.85,.8,'Marlon · Karla · Azael\nEntrega académica',17,MUTED)

# Respaldo: no forma parte del tiempo principal.
s=slide('Respaldo · Cada cifra tiene un universo','A · Para responder sin mezclar años o poblaciones',
 'Fuentes completas en las láminas D y E. No sumar universos ni extrapolar cifras históricas al presente.',
 'Usar esta lámina si preguntan por comparabilidad. La población objetivo del programa 0–5 es una decisión de diseño y no un total estimado con estos indicadores.',0)
rows=[('70.7%','2019 · CDMX','Cuidadoras de 12+ en su hogar por dependencia asociada a discapacidad.'),('5.5% / 10.7%','2023 · Iztapalapa / CDMX','Cobertura de 0–2 años, CACI públicos de jornada completa.'),('103,148','2020 · Iztapalapa','Población residente de 0–4; no demanda ni población actual.'),('$33,934','2025 · Grupo BMV','Costo promedio de contratación; no reemplazo completo.'),('42 / 37 / 0','Multianual · directorio','Sedes / con horario / con vacantes fechadas; no oferta actual.')]
for i,(n,year,desc) in enumerate(rows):
 y=2.4+i*.78;rect(s,.65,y,12.02,.69,WHITE if i%2==0 else SOFT,True)
 text(s,.84,y+.14,2.3,.4,n,20,DARK,True);text(s,3.13,y+.13,3.0,.43,year,15,INK,True);text(s,6.13,y+.1,6.28,.5,desc,14)

s=slide('Respaldo · Reconstruir las cuentas','B · Fórmulas, supuestos y costos pendientes',
 'Evalúa + INPC; modelo financiero y simulador empresarial del repositorio.',
 'Si preguntan por el monto por empresa: 14,624,331.31 × 25% / 40 = 91,402.07 anuales. Público mixto 75% = 10,968,248.48. Umbral adverso ceil((16,817,981.01 − 10,968,248.48) / 91,402.07) = 64; usar decimales completos en el código. Faltante: 16,817,981.01 − (10,968,248.48 + 20 × 91,402.07) = 4,021,691.11 con precisión interna. Obra y presupuesto de orientación pendientes. Mes base elegido, INPC general y fuente redondeada limitan precisión.',0)
for i,(title,formula) in enumerate([
 ('Operación anual del centro','($562,580,000 ÷ 41) × (147.026 ÷ 137.949) = $14,624,331.31'),
 ('Cuota por empresa','25% del costo central ÷ 40 = $91,402.07 al año'),
 ('Umbral de empresas','Redondear hacia arriba: (costo del perfil − aporte público mixto) ÷ cuota'),
 ('Beneficio empresarial sintético','2 × $30,800 × 20% − $10,000 = $2,320; equilibrio: 16.23%')]):
 y=2.4+i*.86;text(s,.82,y,11.7,.3,title,17,DARK,True);text(s,.84,y+.34,11.6,.43,formula,18)
band(s,6.05,'Presupuestos distintos: portal, orientación y centro. La inversión inicial no está cotizada.')

s=slide('Respaldo · Preguntas del jurado','C · Respuestas honestas y breves',
 'Evidencia interna: programa, privacidad, evaluación del algoritmo y cierre técnico.',
 'Respuesta sobre método: análisis descriptivo y territorial, simulación, evaluación de reglas; no aprendizaje automático predictivo. Sobre participantes: cero; no reemplazar con casos publicados. Sobre causalidad: se necesita diseño y seguimiento propios.',0)
qas=[('¿Ya redujeron renuncias?','No. Calculamos escenarios; falta medir el efecto de una intervención.'),('¿La alianza cuesta menos?','No por sí sola. Redistribuye quién paga el mismo servicio.'),('¿Tienen empresas o lugares confirmados?','No hay convenios ni vacantes fechadas acreditadas.'),('¿Por qué esos porcentajes y empresas?','Son perfiles exploratorios, no estimaciones calibradas ni probabilidades.'),('¿Es inteligencia artificial?','Usamos análisis, simulación y reglas de compatibilidad; no modelo predictivo.'),('¿Cómo validaron con personas?','No hubo participantes. La evaluación realizada es técnica y documental.')]
for i,(q,a) in enumerate(qas):
 y=2.4+i*.65;text(s,.8,y,11.8,.25,q,17,DARK,True);text(s,.83,y+.28,11.75,.3,a,16)

for part,items in [('D',[0,1,2,3]),('E',[4,5])]:
 s=slide('Respaldo · Fuentes y acceso',part+' · Documentos utilizados y localización',
 'Evidencia conservada en docs/entrega/cierre_final. Corte de datos del informe: 01/12/2026.',
 'Los números de página del informe y del visor se distinguen. En INEGI Censo se trata de datos digitales sin página. El repositorio conserva huellas de PDFs y archivos, no atribuye confirmación vigente a documentos históricos.',0)
 refs=[
 ('Evalúa · Sistema de Cuidados 2023',SOURCES[0]['url'],'Cobertura: p. 99 / PDF 101; costos: 144 / 146; discapacidad: 77 / 79.'),
 ('Evalúa · Opinión presupuestaria 2024–2025',SOURCES[1]['url'],'Página 34: corrobora 41 centros y $562.58 M operativos.'),
 ('INEGI · INPC diciembre 2024',SOURCES[2]['url'],'Boletín 7/25, p. 1: 137.949 puntos.'),
 ('INEGI · INPC octubre 2026',SOURCES[3]['url'],'Boletín 684/26, p. 1: 147.026 puntos.'),
 ('Grupo BMV · Informe Anual Integrado 2025',SOURCES[4]['url'],'P. 184: contratación; p. 198: Sala de Lactancia.'),
 ('INEGI · Censo 2020, resultados por localidad','https://www.inegi.org.mx/contenidos/programas/ccpv/2020/datosabiertos/iter/iter_00_cpv2020_csv.zip','Población de 0–4 agregada por alcaldía, sin duplicar totales.')]
 for i,k in enumerate(items):
  title,url,note=refs[k];y=2.35+i*1.0
  text(s,.8,y,11.75,.32,title,19,DARK,True);text(s,.82,y+.35,11.65,.25,note,14)
  text(s,.82,y+.63,11.6,.3,url,10.5,MUTED)
 if part=='E':
  text(s,.8,4.55,11.7,.33,'Congreso CDMX · Directorio histórico 2020 · PDF pp. 4–5',19,DARK,True)
  text(s,.82,5.02,11.6,.45,'https://www.congresocdmx.gob.mx/media/documentos/526a065dea38ebc3ef31cee809413210963f632a.pdf',11,MUTED)
  text(s,.82,5.78,11.6,.5,'App: https://proyecto-cuidado-21dcb.web.app/\nComplemento: https://observatorio-cuidado-cdmx-9tklh8utkwwfn6kgsjwtsf.streamlit.app/',12,DARK)

# Ajuste de líneas con métricas reales; falla en vez de ocultar desbordamientos.
def wrap(value,width,size,bold):
 font='DeckBold' if bold else 'Deck';lines=[]
 for para in value.split('\n'):
  current=''
  for word in para.split(' '):
   candidate=(current+' '+word).strip()
   if pdfmetrics.stringWidth(candidate,font,size)>width*72 and current:
    lines.append(current);current=word
   else:current=candidate
  lines.append(current)
 return lines

prs=Presentation();prs.slide_width=Inches(W);prs.slide_height=Inches(H)
prs.core_properties.title='Observatorio del Cuidado CDMX · Presentación final'
prs.core_properties.author='Equipo del Observatorio'
pdf=canvas.Canvas(str(OUT/'PRESENTACION_FINAL.pdf'),pagesize=(W*72,H*72))
pdf.setTitle('Observatorio del Cuidado CDMX · Presentación final')
for spec in slides:
 pptslide=prs.slides.add_slide(prs.slide_layouts[6])
 pptslide.notes_slide.notes_text_frame.text=spec['notes']+'\n\nFUENTE VISIBLE: '+spec['source']
 for obj in spec['objects']:
  kind,*v=obj
  if kind=='rect':
   x,y,w,h,color,rounded=v
   shape=pptslide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE, Inches(x),Inches(y),Inches(w),Inches(h))
   if rounded:shape.adjustments[0]=.12
   shape.fill.solid();shape.fill.fore_color.rgb=RGBColor.from_string(color);shape.line.fill.background()
   pdf.setFillColor(HexColor('#'+color));pdf.setStrokeColor(HexColor('#'+color))
   if rounded:pdf.roundRect(x*72,(H-y-h)*72,w*72,h*72,8,stroke=0,fill=1)
   else:pdf.rect(x*72,(H-y-h)*72,w*72,h*72,stroke=0,fill=1)
  elif kind=='text':
   x,y,w,h,value,size,color,bold=v
   lines=wrap(value,w,size,bold);lineheight=size*1.13
   assert len(lines)*lineheight<=h*72+3,(spec['title'],value,len(lines)*lineheight,h*72)
   for ln in lines:assert pdfmetrics.stringWidth(ln,'DeckBold' if bold else 'Deck',size)<=w*72+2,(spec['title'],ln)
   box=pptslide.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h))
   tf=box.text_frame;tf.clear();tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0;tf.word_wrap=False
   tf.vertical_anchor=MSO_ANCHOR.TOP
   for i,ln in enumerate(lines):
    p=tf.paragraphs[0] if i==0 else tf.add_paragraph();p.text=ln
    p.font.name='DejaVu Sans';p.font.size=Pt(size);p.font.bold=bold;p.font.color.rgb=RGBColor.from_string(color)
    p.space_before=p.space_after=Pt(0);p.line_spacing=Pt(lineheight)
   url=value if value.startswith('https://') else ('https://proyecto-cuidado-21dcb.web.app/' if value=='proyecto-cuidado-\n21dcb.web.app' else None)
   if url:
    # Los enlaces de las láminas finales funcionan en PPTX y PDF.
    box.click_action.hyperlink.address=url.split('\n')[0]
    pdf.linkURL(url.split('\n')[0],(x*72,(H-y-h)*72,(x+w)*72,(H-y)*72),relative=0)
   pdf.setFillColor(HexColor('#'+color));pdf.setFont('DeckBold' if bold else 'Deck',size)
   for i,ln in enumerate(lines):pdf.drawString(x*72,(H-y)*72-size-i*lineheight,ln)
 pdf.showPage()
pdf.save();prs.save(OUT/'PRESENTACION_FINAL.pptx')

# Guion y mapa de evidencia: no depender de las notas ocultas del PowerPoint.
md=['# Presentación final · estructura y guion','',
 'Propuesta: 12 diapositivas principales, aproximadamente 8–10 minutos, más 5 de respaldo. Formato 16:9. Colores exactos de la aplicación: #7036C4, #4C1D95, #EDE9FE y #F6F3FC. Corte de evidencia: 1 diciembre 2026; no se afirma una nueva verificación de las aplicaciones.',
 '', '## Apertura sugerida', '', '«¿Sabían que, en CDMX, en 2019, siete de cada diez personas que cuidaban en su propio hogar a personas dependientes por discapacidad eran mujeres y adolescentes? El cuidado también plantea preguntas para las empresas. Nuestro proyecto organiza información y permite explorar cuándo una intervención podría ser sostenible».',
 '', 'No usar “cada vez más mujeres renuncian”: no tenemos una serie que demuestre ese aumento. Tampoco “ya reducimos costos”: solo hay escenarios hipotéticos. El dato inicial es de cuidado por dependencia asociada a discapacidad; sirve como contexto de género, no como medida del cuidado infantil o de renuncias.',
 '', '## Estructura y tiempos','', '| Diapositiva | Mensaje | Tiempo orientativo |','| --- | --- | --- |']
for i,s in enumerate(slides[:12]):md.append(f"| {i+1} | {s['title'].replace(chr(10),' ')} | {s['seconds']} s |")
md += ['',f"Tiempo oral previsto: {sum(s['seconds'] for s in slides[:12])//60} min {sum(s['seconds'] for s in slides[:12])%60} s, más transiciones y una demostración opcional breve."]
for i,s in enumerate(slides):
 md += ['',f"## {i+1}. {s['title'].replace(chr(10),' ')}",'', '**Qué se muestra:** '+s['tag'], '', '**Guion y defensa:** '+s['notes'],'','**Fuente:** '+s['source']]
md += ['', '## Uso y defensa', '',
 'Una persona del equipo puede abrir y delimitar el problema; otra explicar datos, territorio y privacidad; otra defender costos, escenarios y evaluación. Ajustar el reparto al dominio real de cada integrante, no a una atribución inventada.',
 '', 'Si se dispone de menos de siete minutos: omitir el antecedente BMV (2) y explicar el costo (7) en una sola frase; mantener 1, 3–6, 8–12. Si la app está pausada, continuar con las láminas: no hace falta recorrer todas las pestañas.',
 '', 'Las cinco láminas finales son para preguntas. No presentarlas como parte del recorrido principal. No se han realizado encuestas, pruebas con participantes ni evaluación causal.']
(OUT/'ESTRUCTURA_Y_GUION.md').write_text('\n'.join(md)+'\n')
inputs=['cliente_flutter/lib/main.dart','data/analisis_cierre/contexto_discapacidad.json','data/analisis_cierre/hallazgos.json','data/analisis_cierre/costos_calculados.json','data/analisis_cierre/fuentes_verificadas.json','cliente_flutter/assets/data/comparacion_enfoques.json','cliente_flutter/assets/data/calidad_directorio.json','data/evaluacion_algoritmo/evaluacion.json','docs/entrega/cierre_final/VALIDACION.json']
manifest={'corte_evidencia':'2026-12-01','diapositivas_principales':12,'diapositivas_respaldo':5,'segundos_orales':sum(s['seconds'] for s in slides[:12]),'branding':'cliente_flutter/lib/main.dart, constantes de color','sha256_insumos':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in inputs}}
(OUT/'TRAZABILIDAD.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print('Generadas 12 láminas principales + 5 de respaldo: PPTX, PDF y guion.')
