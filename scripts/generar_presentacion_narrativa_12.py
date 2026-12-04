#!/usr/bin/env python3
"""Presentación narrativa: pregunta inicial, gráficos accesibles y dos enfoques."""
from pathlib import Path
from decimal import Decimal
import os,json,hashlib
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from pptx import Presentation
from pptx.util import Inches,Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/entrega/presentacion_final/version_narrativa_12';ASSETS=OUT/'recursos'
ASSETS.mkdir(parents=True,exist_ok=True)
B='7036C4';D='4C1D95';S='EDE9FE';BG='F6F3FC';INK='19152F';M='475569';WHITE='FFFFFF';TEAL='075E55';MINT='E1F4EF'
W,H=13.333333,7.5

def read(p):return json.loads((ROOT/p).read_text())
dis=read('data/analisis_cierre/contexto_discapacidad.json')
pop=next(x for x in read('cliente_flutter/assets/data/alcaldias.json') if x['alcaldia']=='Iztapalapa')
quality=read('cliente_flutter/assets/data/calidad_directorio.json')['territorios']['Iztapalapa']
evaluation=read('data/evaluacion_algoritmo/evaluacion.json')
comparison=read('cliente_flutter/assets/data/comparacion_enfoques.json')
public_coverage=read('data/analisis_cierre/hallazgos.json')['hallazgos'][0]['cifra']
cost_reference=read('data/analisis_cierre/costos_calculados.json')['costo_contratacion_referencia']
assert public_coverage['Iztapalapa_pct']==5.5 and public_coverage['CDMX_pct']==10.7
assert int(cost_reference)==33934
assert dis['porcentaje_mujeres']==70.7 and pop['poblacion_0_4']==103148
assert quality['sedes']==42 and evaluation['numero_casos']==114
assert comparison['supuestos']['porcentaje_publico_mixto']==75
central=next(s['valores'] for s in comparison['escenarios'] if s['id']=='central')
corporate_total=Decimal(central['mixto']['aporte_empresas'])
corporate_per_place=corporate_total/Decimal(central['ocupados'])
assert central['ocupados']==99 and central['empresas']==40
assert corporate_per_place.quantize(Decimal('.01'))==Decimal('36930.13')
avoided_resignations=3
replacements_per_resignation=Decimal('1')
reference_per_hire=Decimal(cost_reference)
illustrative_gross=reference_per_hire*avoided_resignations*replacements_per_resignation
annual_company_contribution=Decimal(central['aporte_por_empresa'])
cost_inputs=read('data/analisis_cierre/insumos_costos.json')
updated_operation=(Decimal(cost_inputs['costo_total_mdp_2024'])*1000000/Decimal(cost_inputs['centros_propuestos'])*Decimal(cost_inputs['inpc_objetivo_oct_2026'])/Decimal(cost_inputs['inpc_base_dic_2024']))
assert abs(updated_operation-Decimal(central['costo_anual']))<Decimal('.000001')
assert abs(updated_operation*Decimal('.25')/40-annual_company_contribution)<Decimal('.000001')
sensitivity=[{'renuncias_evitadas_supuestas':n,'reemplazos_no_realizados_supuestos':n,'costo_contratacion_evitable_hipotetico':str(reference_per_hire*n),'saldo_neto_hipotetico':str(reference_per_hire*n-annual_company_contribution)} for n in range(5)]
monthly_company_contribution=annual_company_contribution/12
illustrative_net=illustrative_gross-annual_company_contribution
assert illustrative_gross==Decimal('101802')
assert illustrative_net.quantize(Decimal('.01'))==Decimal('10399.93')
# Figuras de datos, sin ilustraciones que aparenten representar participantes.
os.environ.setdefault('MPLCONFIGDIR','/tmp/observatorio-matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
plt.rcParams.update({'font.family':'DejaVu Sans','savefig.transparent':True,'text.parse_math':False})
# QR de acceso directo, generado sin servicios externos.
from reportlab.graphics.barcode.qr import QrCodeWidget
from PIL import ImageDraw
qr=QrCodeWidget('https://proyecto-cuidado-21dcb.web.app/');qr.qr.make()
modules=qr.qr.modules;side=len(modules);scale=12;quiet=4
qr_image=Image.new('RGB',((side+2*quiet)*scale,(side+2*quiet)*scale),'white');draw=ImageDraw.Draw(qr_image)
for row in range(side):
 for col in range(side):
  if modules[row][col]:draw.rectangle(((col+quiet)*scale,(row+quiet)*scale,(col+quiet+1)*scale-1,(row+quiet+1)*scale-1),fill='#'+D)
qr_image.save(ASSETS/'acceso_observatorio.png')
geo=read('data/processed/mapa_alcaldias/alcaldias.geojson')
fig,ax=plt.subplots(figsize=(5,5))
for f in geo['features']:
 g=f['geometry'];parts=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
 for part in parts:
  ax.add_patch(Polygon(part[0],closed=True,facecolor='#'+(B if f['properties']['alcaldia']=='Iztapalapa' else 'DED6EF'),edgecolor='white',linewidth=1.3))
ax.autoscale_view();ax.set_aspect(1/0.944);ax.axis('off')
fig.savefig(ASSETS/'mapa_iztapalapa.png',dpi=240,bbox_inches='tight',transparent=True);plt.close(fig)

for n,f in [('Deck','DejaVuSans.ttf'),('DeckBold','DejaVuSans-Bold.ttf')]:pdfmetrics.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/'+f))
slides=[]
def rect(s,x,y,w,h,c,rounded=False):s['items'].append(('rect',x,y,w,h,c,rounded))
def text(s,x,y,w,h,t,size=22,c=INK,bold=False):s['items'].append(('text',x,y,w,h,str(t),size,c,bold))
def image(s,x,y,w,h,path):s['items'].append(('image',x,y,w,h,str(path)))
def link(s,x,y,w,h,url):s['items'].append(('link',x,y,w,h,url))
def circle(s,x,y,d,c):s['items'].append(('circle',x,y,d,c))
def slide(title,category,source,notes,dark=False):
 s={'title':title,'category':category,'source':source,'notes':notes,'items':[]};slides.append(s)
 rect(s,0,0,W,H,D if dark else BG)
 rect(s,.55,.35,.38,.38,WHITE if dark else B,True)
 text(s,.62,.39,.3,.3,'♥',16,D if dark else WHITE,True)
 text(s,1.05,.40,10,.3,'Observatorio del cuidado · CDMX',13,WHITE if dark else D,True)
 opening=len(slides)==1
 text(s,.65,1.02,11.95,1.6 if opening else 1.25,title,42 if opening else 31,WHITE if dark else INK,True)
 text(s,.68,2.74 if opening else 2.24,11.7,.3,category.upper(),12,'DED1F2' if dark else B,True)
 rect(s,.67,6.92,11.98,.012,'79609E' if dark else 'D9D3E6')
 text(s,.69,7.03,11.55,.36,source,10.3,'EDE9FE' if dark else M)
 text(s,12.3,7.04,.3,.2,str(len(slides)),10.5,'EDE9FE' if dark else M)
 return s

def pill(s,x,y,w,t,fill=S,c=D):
 rect(s,x,y,w,.5,fill,True);text(s,x+.15,y+.12,w-.3,.3,t,14,c,True)


fig,ax=plt.subplots(figsize=(5.3,3.45))
vals=[float(reference_per_hire*n-annual_company_contribution) for n in range(4)]
ax.barh(range(4),vals,color=['#D9D3E6']*3+['#075E55'],height=.52)
ax.axvline(0,color='#475569',linewidth=1)
for i,v in enumerate(vals):
 ax.text(v+(2400 if v>=0 else -2400),i,f"{'+' if v>0 else '−'}${abs(v):,.0f}",va='center',ha='left' if v>=0 else 'right',fontsize=12,fontweight='bold',color='#19152F')
ax.set_yticks(range(4),['0 casos','1 caso','2 casos','3 casos'],fontsize=12)
ax.invert_yaxis();ax.set_xlim(-155000,65000);ax.set_xticks([])
ax.set_title('Saldo anual según renuncias evitadas',fontsize=12,pad=16,fontweight='bold')
ax.spines[['top','right','left','bottom']].set_visible(False);ax.tick_params(axis='y',length=0)
fig.tight_layout();fig.savefig(ASSETS/'saldo_claro.png',dpi=260,transparent=True);plt.close(fig)
ENASIC='https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2023/ENASIC/ENASIC_23.pdf'
BMV='https://www.bmv.com.mx/docs-pub/informeAnual/Informe%20Anual%20Integrado%20Grupo%20BMV_2025.pdf'
EVALUA='https://www.evalua.cdmx.gob.mx/storage/app/media/2024/se/ee/cuidados/evaluacion-cuidados-vf.pdf'
IMCO='https://imco.org.mx/nueve-de-cada-10-personas-que-dejan-el-mercado-laboral-por-realizar-cuidados-son-mujeres/'
IFC='https://www.ifc.org/content/dam/ifc/doc/2025/family-friendly-policies-in-the-private-sector-in-mexico-en.pdf'
ALTEX='https://www.ifc.org/content/dam/ifc/doc/mgrt/202206-ifc-grupo-altex-mexico-childcare-es.pdf'
APP='https://proyecto-cuidado-21dcb.web.app/'
# Pictogramas vectoriales editables: representan proporciones, no participantes.
def person(s,x,y,c,scale=1):
 circle(s,x+.19*scale,y,.26*scale,c)
 rect(s,x+.08*scale,y+.34*scale,.48*scale,.66*scale,c,True)
 rect(s,x+.15*scale,y+.88*scale,.13*scale,.36*scale,c,True)
 rect(s,x+.36*scale,y+.88*scale,.13*scale,.36*scale,c,True)
def card(s,x,y,w,h,label,value,detail,fill=WHITE,col=D):
 rect(s,x,y,w,h,fill,True)
 text(s,x+.25,y+.22,w-.5,.32,label,13,col,True)
 text(s,x+.25,y+.79,w-.5,.9,value,45,col,True)
 text(s,x+.25,y+1.9,w-.5,h-2.0,detail,19,INK)

s=slide('¿Cuánto cuesta que una mujer\ndeje su empleo para cuidar?', 'Cuidar también hace posible trabajar',
 'Propuesta académica · Datos oficiales, casos mexicanos y escenarios financieros identificados.',
 'Abrir con la pregunta y una situación cotidiana: una mujer debe conciliar empleo y cuidado de una persona a cargo. La presentación construye una respuesta parcial: dimensión del cuidado, conexión con empleo, orientación territorial y colaboración financiera. No afirmamos una pérdida universal ni que todas las renuncias femeninas sean por cuidado. El Observatorio organiza información; no opera centros ni acredita un efecto laboral.',True)
text(s,.85,3.35,7.5,1.55,'Hacer visible el cuidado.\nAcercar opciones.\nComparar soluciones.',30,WHITE,True)
for i,(v,t) in enumerate([('01','Familias'),('02','Gobierno'),('03','Empresas')]):
 y=3.25+i*1.0;rect(s,9.0,y,3.45,.78,'6036A6',True);text(s,9.22,y+.2,.5,.4,v,19,WHITE,True);text(s,9.92,y+.2,2.35,.4,t,19,WHITE,True)
text(s,.88,5.8,7.7,.6,'Observatorio de Economía del Cuidado · CDMX',18,'EDE9FE')

s=slide('Tres de cada cuatro personas\ncuidadoras eran mujeres','México · Personas cuidadoras de 15 años o más · 2022',
 'Fuente: INEGI, ENASIC 2022, p. 1. Mujeres: 75.1% de 31.7 millones. Estimación derivada de cifras redondeadas.',
 'Dato: 31.7 millones de personas de 15 años o más brindaron cuidados; 75.1% eran mujeres. Cálculo: 31,700,000 × 0.751 = 23,806,700, aproximadamente 23.8 millones. Incluye adolescentes de 15–17 años. La expresión tres de cuatro es una aproximación; los pictogramas no son registros. No extrapolar a CDMX o Iztapalapa. Fuente: '+ENASIC)
text(s,.85,2.95,6.8,1.12,'23.8 millones',56,D,True)
text(s,.9,4.22,6.4,.95,'de mujeres sostenían\nparte del cuidado en México.',25,INK,True)
for i in range(4):person(s,8.1+i*1.02,3.05,B if i<3 else 'D9D3E6',1.25)
pill(s,8.03,5.18,4.3,'75.1% ERAN MUJERES')
text(s,.93,6.0,10.8,.5,'El cuidado es una responsabilidad social con una carga desigual.',21,TEAL,True)

s=slide('El cuidado va más allá\nde la primera infancia','México · Discapacidad o dependencia · ENASIC 2022',
 'Fuente: INEGI, ENASIC 2022, pp. 14 y 26. Cuidadoras principales: 2.8 millones × 80.3% ≈ 2.25 millones.',
 'ENASIC registró 5.6 millones de personas en el grupo de discapacidad o dependencia, según su definición operativa. No representa a toda persona con discapacidad ni implica que todas dependan de terceros. En otro universo, 2.8 millones de personas fueron cuidadoras principales de ese grupo, 80.3% mujeres: 2,248,400, aproximadamente 2.25 millones. No dividir 2.25 entre 5.6 como cobertura: son poblaciones distintas. No sumar estas mujeres a los 23.8 millones de la lámina anterior. El modelo financiero mostrado después corresponde a un centro infantil, no a servicios especializados para adultos. Fuente: '+ENASIC)
card(s,.78,2.95,5.7,3.28,'PERSONAS QUE REQUIEREN CUIDADO','5.6 millones','Con discapacidad o dependencia,\nsegún la definición de ENASIC.')
card(s,6.76,2.95,5.8,3.28,'QUIÉNES SOSTIENEN ESE CUIDADO','2.25 millones','Mujeres cuidadoras principales.\nEstimación a partir de la encuesta.',MINT,TEAL)
text(s,.95,6.44,11.65,.32,'Son dos poblaciones distintas; las cuidadoras ya forman parte del contexto anterior.',15,M)

s=slide('Salir del empleo para cuidar\nafecta principalmente a las mujeres','Una conexión documentada entre cuidado y trabajo',
 'Fuente: IMCO, publicación del 16/10/2023, con base en ENASIC 2022. El denominador son las salidas por cuidados.',
 'IMCO afirma que nueve de cada diez personas que dejan el mercado laboral por realizar cuidados son mujeres. El denominador es el conjunto de personas que salen por cuidados, no todas las mujeres ni todas sus renuncias. No es una tasa de rotación empresarial ni demuestra qué proporción de bajas femeninas tiene esa causa. Año 2023 es el de la publicación. La pregunta económica siguiente usa un escenario separado, no deducido de este 90%. Fuente original: '+IMCO)
text(s,.86,2.88,5.1,1.25,'9 de cada 10',45,D,True)
text(s,.91,4.25,4.4,1.27,'personas que dejan el\nmercado laboral por\ncuidados son mujeres.',23,INK,True)
for i in range(10):person(s,6.05+(i%5)*1.16,3.0+(i//5)*1.65,B if i<9 else 'D9D3E6',1.0)
text(s,.95,6.35,11.7,.35,'La cifra describe quién sale por cuidados; no el motivo de todas las renuncias.',16,M)

s=slide('Una renuncia puede generar\nun costo de reemplazo','Referencia publicada + ejemplo empresarial hipotético · MXN',
 'Fuente: Grupo BMV, Informe Anual Integrado 2025, p. 184. Seis casos y su reemplazo son supuestos del ejercicio.',
 'La referencia real es el costo promedio de contratación BMV 2025: $33,934. No es el costo total de una renuncia ni un costo específico femenino o de cuidado. La fuente incluye contrataciones externas e internas. Ejemplo elegido: 450 mujeres hipotéticas × tasa voluntaria femenina BMV 6.6% ≈ 30 salidas; suponemos 20% por cuidado ≈ 6. La plantilla y el 20% son supuestos; transferir la tasa del sector financiero requiere comparabilidad. No se identificó una proporción local compatible de bajas por cuidado. Si cada una de seis bajas requiriera reemplazo al costo de referencia, 6 × 33,934 = 203,604. Es un componente potencial, no dinero perdido medido. Fuente: '+BMV)
card(s,.8,2.93,5.45,3.13,'REFERENCIA REAL · BMV 2025','$33,934','Costo promedio\npor contratación.')
text(s,6.45,3.92,.6,.8,'→',35,D,True)
card(s,7.06,2.93,5.48,3.13,'6 RENUNCIAS × $33,934','$203,604','Si 6 renuncias por cuidado\nrequieren reemplazo.',MINT,TEAL)
text(s,.95,6.38,11.7,.37,'La meta es evitar renuncias por cuidado y, con ello, posibles costos de reemplazo.',17,D,True)

s=slide('El Observatorio convierte información\ndispersa en decisiones','Nuestra aportación de ciencia de datos',
 'Fuente: datos preparados, directorio y funcionalidades del repositorio. La app organiza información y compara escenarios.',
 'Flujo reproducible: reunir fuentes oficiales, limpiar y homologar nombres y unidades, integrar por territorio, visualizar servicios y población, comparar condiciones y escenarios. El directorio de Iztapalapa reúne 42 sedes de fuentes y años diversos; no mide vacantes actuales. La evaluación técnica del algoritmo tiene 114 casos sintéticos, no participantes ni validación de impacto laboral. Se muestran funciones documentadas, no un nuevo modelo predictivo. El esquema es conceptual, no una captura. En la defensa abrir la app: '+APP)
for i,(n,t,d) in enumerate([('01','Reunir','Fuentes oficiales\ny fichas documentadas.'),('02','Visualizar','Población y servicios\nen el territorio.'),('03','Comparar','Compatibilidad y\nescenarios de costos.')]):
 x=.82+i*4.12;rect(s,x,3.0,3.85,2.83,WHITE if i!=1 else S,True);pill(s,x+.25,3.24,.85,n,B,WHITE);text(s,x+.25,4.06,3.35,.5,t,26,D,True);text(s,x+.25,4.86,3.35,.82,d,19,M)
pill(s,.98,6.12,11.3,'FUENTES → DATOS ORGANIZADOS → MAPAS Y COMPARACIONES',MINT,TEAL)

s=slide('Iztapalapa: un territorio\npara empezar a planear','Caso demostrativo · Piloto territorial propuesto',
 'Fuentes: INEGI, Censo 2020 (0–4 años); directorio multianual del proyecto. Las sedes no equivalen a vacantes.',
 'Dato exacto: 103,148 niñas y niños de 0 a 4 años en Iztapalapa, Censo 2020; no es demanda actual ni solicitudes. El directorio incluye 42 sedes documentadas, multianuales. No combinar ambos datos para estimar cobertura: varían años, redes y edades. El mapa resalta la alcaldía, no propone puntos nuevos. El proyecto no ha ejecutado un piloto con familias; este es un caso demostrativo y un piloto territorial propuesto. Fuente de población: cliente_flutter/assets/data/alcaldias.json, preparada de Censo 2020. Directorio: cliente_flutter/assets/data/calidad_directorio.json.')
text(s,.85,2.97,7.0,1.1,'103 mil',67,D,True)
text(s,.93,4.19,6.5,.75,'niñas y niños de 0 a 4 años\nvivían en Iztapalapa en 2020.',23,INK,True)
pill(s,.95,5.55,5.8,'42 SEDES DOCUMENTADAS',MINT,TEAL)
text(s,.97,6.27,6.7,.4,'Población + servicios + contexto territorial.',18,M)
image(s,8.1,2.92,4.35,3.39,ASSETS/'mapa_iztapalapa.png')

s=slide('Propuesta pública: orientar hoy\ny planear nuevas opciones de cuidado','Acceso a información + planeación territorial',
 'Fuente: Evalúa, Sistema de Cuidados, pp. 142–144 / PDF 144–146. Los 41 centros son una propuesta de Evalúa.',
 'Dos componentes públicos propuestos: orientación gratuita a las familias sin condición de empleador y estudio de zonas para nuevos centros. Evalúa propuso 41 centros nuevos en zonas prioritarias de Iztapalapa. No son sitios calculados por el Observatorio ni predios autorizados. Su metodología considera bajo/muy bajo desarrollo social, proximidad de 500 m y oferta existente, entre otros criterios. Nuestra app permite explorar información territorial; no implementa optimización de sitios ni valida predios. Para decidir se necesitarían además accesibilidad, horarios, capacidad y viabilidad del inmueble. La operación infantil de referencia no incluye construcción. Fuente: '+EVALUA)
rect(s,.8,2.95,4.08,3.52,B,True)
text(s,1.08,3.17,3.5,1.18,'41',70,WHITE,True)
text(s,1.12,4.43,3.35,1.3,'nuevos centros\npara Iztapalapa.\nPropuesta de Evalúa.',20,WHITE,True)
text(s,5.26,3.0,7.15,.65,'Nuestra propuesta combina:',26,D,True)
for i,(title,detail) in enumerate([('Orientación gratuita','Consultar → comparar → contactar.'),('Zonas prioritarias','Población, vulnerabilidad y oferta.'),('Acceso viable','Proximidad, horarios y accesibilidad.')]):
 y=3.95+i*.84;circle(s,5.3,y+.05,.19,TEAL);text(s,5.7,y,6.65,.35,title,19,INK,True);text(s,5.71,y+.39,6.65,.34,detail,16,M)

s=slide('Propuesta privada: las empresas\ncomparten el esfuerzo con el gobierno','Escenario hipotético · Operación anual de un centro infantil',
 'Cálculo del proyecto: referencia Evalúa actualizada por INPC. Supuestos: 25% empresarial, 40 empresas. No incluye construcción.',
 'Costo operativo anual de referencia: (562,580,000 / 41) × (147.026 / 137.949) = 14,624,331.31 MXN. Fuente Evalúa, 2024, centro tipo de 117 lugares; actualización INPC a octubre 2026. Diciembre 2024 se eligió como base analítica, pues la fuente solo dice precios 2024. Los insumos originales están redondeados: los centavos no son precisión presupuestaria. Reparto supuesto 75% público = 10,968,248.48; 25% empresarial = 3,656,082.83. Cuarenta empresas hipotéticas: 91,402.07 por empresa/año, 7,616.84 al mes. No es inversión inicial ni costo del portal o de la orientación; excluye construcción. No existen aportaciones comprometidas ni una APP formal. No se condiciona el acceso familiar a su empleador. Fuentes: '+EVALUA+'; data/analisis_cierre/insumos_costos.json; cliente_flutter/assets/data/comparacion_enfoques.json.')
# Barra proporcional editable: mismo servicio, dos aportantes.
text(s,.9,2.92,7.2,1.1,'$7,617 al mes',52,D,True)
text(s,.96,4.12,6.65,.85,'por empresa, si participan 40\ny financian juntas el 25%.',22,INK,True)
rect(s,8.33,3.04,4.03,2.05,MINT,True);text(s,8.57,3.24,3.5,.38,'CENTRO DE REFERENCIA',13,TEAL,True);text(s,8.57,3.81,3.5,.64,'$14.62 millones',26,TEAL,True);text(s,8.59,4.53,3.4,.3,'de operación anual',15,M)
rect(s,.95,5.64,8.55,.51,B);rect(s,9.5,5.64,2.85,.51,TEAL)
text(s,.97,6.3,7.9,.35,'75% sector público',19,D,True);text(s,9.03,6.3,3.4,.35,'25% empresas',19,TEAL,True)

s=slide('La aportación se recuperaría\nsi se evitan tres renuncias del ejemplo','Escenario hipotético · Seis casos por cuidado · Un reemplazo por caso',
 'Modelo: casos evitados × $33,934 − $91,402 de aportación anual. Efecto de 50%: escenario optimista, no resultado observado.',
 'Escenario: seis renuncias por cuidado que requerirían reemplazo, de personas con acceso efectivo al apoyo. Tres evitadas implican una reducción hipotética optimista de 50%. No se estima eficacia ni se aplica automáticamente a toda la plantilla. Tres × 33,934 = 101,802; menos aportación exacta 91,402.07069 = 10,399.9293, aproximadamente 10,400. Cero evitadas: −91,402; una: −57,468; dos: −23,534; tres: +10,400. El punto de equilibrio es 2.6935 reemplazos equivalentes, al menos tres casos enteros. Supone referencia BMV comparable y completamente evitable; un costo promedio puede contener componentes fijos no evitables. No incluye ausentismo ni productividad para no inventar beneficios. El 20% de bajas por cuidado y 50% de reducción son supuestos, no efectos observados; Hipocampus publica hasta 60% comercial sin metodología causal suficiente. No se transfiere como estimación. Fuentes BMV 2025 p. 184 y modelo financiero del repositorio.')
# Barras con rótulos directos, sin depender solo del color.
text(s,.88,2.85,6.55,.75,'$10,400 netos al año',35,TEAL,True)
text(s,.95,3.74,6.25,.85,'Si se evitan 3 renuncias:\n$101,802 − $91,402.',23,INK,True)
text(s,.95,4.88,6.1,1.05,'Con 0, 1 o 2 casos evitados,\nla aportación no se recupera\ncon este costo de referencia.',21,M)
# Gráfico generado con valores calculados, no dibujados a ojo.
image(s,7.28,2.92,5.38,3.51,ASSETS/'saldo_claro.png')
text(s,.97,6.45,11.65,.29,'Condición: apoyo efectivo y costos de reemplazo aplicables y evitables. No es ahorro garantizado.',14,M)

s=slide('En México ya existen apoyos\nde cuidado vinculados al empleo','Antecedentes documentados · No estiman el efecto de nuestro programa',
 'Fuentes: IFC 2025, caso Gentera, p. 20 / PDF 22; IFC 2022, Altex–Hipocampus, p. 10. Resultados de poblaciones distintas.',
 'Gentera–Advenio opera una alianza desde 2013. IFC 2025, página 20 del informe / 22 del PDF, cita el informe Gentera 2023: entre mujeres que regresaron después de maternidad, 95% permaneció al menos doce meses. No se limita a usuarias de guardería ni identifica un efecto causal exclusivo. Como corroboración mexicana distinta: encuesta 2021 a 46 madres y padres usuarios de Altex–Hipocampus; 40% declaró haber rechazado otra oportunidad laboral para conservar el servicio. Centros en Guanajuato, Michoacán y Veracruz. No es reducción de renuncias ni muestra representativa. Se comparan antecedentes como viabilidad operativa y valor percibido, no como prueba de retorno para nuestra propuesta. Fuentes: '+IFC+' y '+ALTEX)
rect(s,.79,2.96,6.05,3.52,WHITE,True)
text(s,1.07,3.18,5.45,.4,'GENTERA–ADVENIO',18,D,True)
text(s,1.07,3.83,5.35,1.0,'95%',64,D,True)
text(s,1.1,5.06,5.32,1.08,'permanecía al menos 12 meses\nentre las mujeres que regresaban\ndespués de maternidad.',20,INK,True)
rect(s,7.14,2.96,5.4,3.52,MINT,True)
text(s,7.43,3.18,4.8,.4,'ALTEX–HIPOCAMPUS',18,TEAL,True)
text(s,7.43,3.83,4.8,1.0,'40%',64,TEAL,True)
text(s,7.46,5.05,4.75,1.15,'de 46 madres y padres usuarios\ndeclaró rechazar otra oferta\npara conservar el cuidado.',18,INK,True)

s=slide('Hacer visible el cuidado\npara decidir mejor, juntos','Información para familias · Planeación pública · Colaboración empresarial',
 'Observatorio de Economía del Cuidado CDMX · Propuesta académica. Beneficios planteados; impacto laboral no medido.',
 'Cerrar: nuestra aportación es conectar fuentes y herramientas para que las familias encuentren información, el gobierno estudie prioridades y las empresas comparen condiciones de colaboración. La orientación no sustituye ampliar oferta. El siguiente paso propuesto es validar necesidades, acceso, horarios y costos con actores del territorio y evaluar permanencia entre personas con apoyo. No se anuncia un piloto ejecutado, participantes, convenios ni ahorro realizado. Abrir la app con el QR o enlace: '+APP,True)
for i,(t,d) in enumerate([('Familias','Encontrar opciones con fuentes.'),('Gobierno','Estudiar zonas y necesidades.'),('Empresas','Evaluar aportaciones y retención.')]):
 y=3.1+i*.98;text(s,.93,y,6.9,.4,t,24,WHITE,True);text(s,.95,y+.47,7.25,.35,d,18,'EDE9FE')
image(s,9.07,3.15,2.85,2.85,ASSETS/'acceso_observatorio.png');link(s,9.07,3.15,2.85,2.85,APP)
text(s,8.83,6.2,3.65,.4,'Explora el Observatorio',16,WHITE,True)
link(s,.92,6.32,7.1,.35,APP);text(s,.95,6.35,7.25,.3,'proyecto-cuidado-21dcb.web.app',16,WHITE)

# Un mismo modelo gráfico produce formas/texto editables en PPTX y un PDF idéntico.
def wrap(value,w,size,bold):
 lines=[];font='DeckBold' if bold else 'Deck'
 for para in value.split('\n'):
  current=''
  for word in para.split():
   candidate=(current+' '+word).strip()
   if current and pdfmetrics.stringWidth(candidate,font,size)>w*72:lines.append(current);current=word
   else:current=candidate
  lines.append(current)
 return lines
prs=Presentation();prs.slide_width=Inches(W);prs.slide_height=Inches(H)
prs.core_properties.title='Observatorio del cuidado · Presentación narrativa de doce diapositivas'
prs.core_properties.author='Equipo del Observatorio'
pdf=canvas.Canvas(str(OUT/'PRESENTACION_FINAL_12.pdf'),pagesize=(W*72,H*72));pdf.setTitle(prs.core_properties.title)
for spec in slides:
 ps=prs.slides.add_slide(prs.slide_layouts[6]);ps.notes_slide.notes_text_frame.text=spec['notes']+'\n\nFUENTE VISIBLE: '+spec['source']
 for item in spec['items']:
  kind,*v=item
  if kind in ['rect','circle']:
   if kind=='circle':x,y,w,col=v;h=w;rounded=False;stype=MSO_SHAPE.OVAL
   else:x,y,w,h,col,rounded=v;stype=MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
   sh=ps.shapes.add_shape(stype,Inches(x),Inches(y),Inches(w),Inches(h))
   if rounded:sh.adjustments[0]=.12
   sh.fill.solid();sh.fill.fore_color.rgb=RGBColor.from_string(col);sh.line.fill.background()
   pdf.setFillColor(HexColor('#'+col))
   if kind=='circle':pdf.ellipse(x*72,(H-y-h)*72,(x+w)*72,(H-y)*72,stroke=0,fill=1)
   elif rounded:pdf.roundRect(x*72,(H-y-h)*72,w*72,h*72,10,stroke=0,fill=1)
   else:pdf.rect(x*72,(H-y-h)*72,w*72,h*72,stroke=0,fill=1)
  elif kind=='text':
   x,y,w,h,value,size,col,bold=v;lines=wrap(value,w,size,bold);lh=size*1.13
   assert len(lines)*lh<=h*72+3,(spec['title'],value,len(lines)*lh,h*72)
   for ln in lines:assert pdfmetrics.stringWidth(ln,'DeckBold' if bold else 'Deck',size)<=w*72+2,(spec['title'],ln)
   sh=ps.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h));tf=sh.text_frame
   tf.clear();tf.margin_top=tf.margin_bottom=tf.margin_left=tf.margin_right=0;tf.word_wrap=False;tf.vertical_anchor=MSO_ANCHOR.TOP
   for i,ln in enumerate(lines):
    pp=tf.paragraphs[0] if i==0 else tf.add_paragraph();pp.text=ln;pp.font.name='DejaVu Sans';pp.font.size=Pt(size);pp.font.bold=bold;pp.font.color.rgb=RGBColor.from_string(col)
    pp.line_spacing=Pt(lh);pp.space_after=pp.space_before=Pt(0)
   pdf.setFillColor(HexColor('#'+col));pdf.setFont('DeckBold' if bold else 'Deck',size)
   for i,ln in enumerate(lines):pdf.drawString(x*72,(H-y)*72-size-i*lh,ln)
  elif kind=='image':
   x,y,w,h,path=v;ps.shapes.add_picture(path,Inches(x),Inches(y),Inches(w),Inches(h))
   pdf.drawImage(path,x*72,(H-y-h)*72,w*72,h*72,mask='auto')
  elif kind=='link':
   x,y,w,h,url=v;sh=ps.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h));sh.fill.background();sh.line.fill.background();sh.click_action.hyperlink.address=url
   pdf.linkURL(url,(x*72,(H-y-h)*72,(x+w)*72,(H-y)*72))
 pdf.showPage()
pdf.save();prs.save(OUT/'PRESENTACION_FINAL_12.pptx')

# Documentos de defensa: cifras, universos y supuestos fuera del recorrido visual.
import csv
spoken=[
 'Cuidar y trabajar pueden entrar en conflicto. Queremos mostrar cómo la información y la colaboración pueden ayudar a estudiar soluciones.',
 'En México, tres de cada cuatro personas cuidadoras eran mujeres. La dimensión estimada es de 23.8 millones: el cuidado tiene una carga desigual.',
 'La necesidad también incluye discapacidad o dependencia. Son 5.6 millones de personas en ese grupo y aproximadamente 2.25 millones de mujeres cuidadoras principales.',
 'Entre quienes dejan el mercado laboral por cuidados, nueve de cada diez son mujeres. Esa es la conexión que queremos atender; no significa que toda renuncia sea por cuidado.',
 'Una renuncia que requiere reemplazo puede traer un costo de contratación. Usamos una referencia publicada de $33,934 y calculamos qué representarían seis casos hipotéticos.',
 'Nuestra herramienta reúne fuentes, organiza servicios por territorio y compara opciones. La ciencia de datos permite convertir información dispersa en una consulta más útil.',
 'Elegimos Iztapalapa como caso demostrativo: en 2020 vivían allí más de 103 mil menores de cinco años y reunimos un directorio de 42 sedes documentadas.',
 'Proponemos orientar a las familias y estudiar zonas prioritarias. Evalúa ya planteó 41 centros nuevos en Iztapalapa: retomamos esa evidencia para apoyar la planeación.',
 'El gobierno y las empresas podrían compartir la operación de un centro. Con el reparto y número de empresas de nuestro escenario, la aportación sería de unos $7,617 mensuales por empresa.',
 'Si el apoyo evitara tres renuncias que requerían reemplazo, el componente de contratación evitado superaría la aportación en unos $10,400 anuales. Con menos casos, no se recuperaría por este concepto.',
 'La colaboración en cuidado ya tiene antecedentes mexicanos. Gentera reporta permanencia después de maternidad y Altex documenta el valor que sus usuarios dan al cuidado; esto apoya estudiar la propuesta, sin garantizar sus resultados.',
 'Queremos conectar información para familias, planeación pública y evaluación empresarial. La app es el punto de encuentro; el siguiente paso es validar necesidades y evaluar el apoyo en el territorio.'
]
assert len(slides)==len(spoken)==12
md=['# Presentación final · Guion y fuentes','', '12 láminas · Duración sugerida: 10–12 minutos. El PDF y el PowerPoint contienen el mismo recorrido. Las notas del PowerPoint incluyen la defensa técnica.','']
for i,(s,speech) in enumerate(zip(slides,spoken),1):
 md += [f"## {i}. {s['title'].replace(chr(10),' ')}",'', '**Para decir:** '+speech,'','**Respaldo y límites:** '+s['notes'],'','**Fuente visible:** '+s['source'],'']
md += ['## Acceso a la app','',APP,'','## Alcance','', 'Las cifras nacionales no se extrapolan a Iztapalapa. El modelo de costo es infantil; no financia automáticamente atención especializada de adultos. El directorio es multianual. No se ejecutó un piloto con familias ni se midió ahorro laboral. Los supuestos no se presentan como hallazgos empíricos.','']
(OUT/'GUION_Y_FUENTES.md').write_text('\n'.join(md))
with (OUT/'ESCENARIOS_EMPRESA.csv').open('w',newline='') as f:
 writer=csv.DictWriter(f,fieldnames=list(sensitivity[0]));writer.writeheader();writer.writerows(sensitivity)
manifest={'diapositivas':12,'version':'narrativa-12-datos-mexicanos','marca':{'morado':B,'verde':TEAL,'fondo':BG},
 'datos_enasic':{'cuidadores_15_mas_millones':'31.7','mujeres_pct':'75.1','mujeres_estimadas':str(Decimal('31700000')*Decimal('.751')),'poblacion_discapacidad_dependencia_millones':'5.6','cuidadores_principales_millones':'2.8','mujeres_principales_pct':'80.3','mujeres_principales_estimadas':str(Decimal('2800000')*Decimal('.803'))},
 'ejemplo':{'plantilla_femenina_supuesta':450,'tasa_voluntaria_referencia_bmv':'0.066','salidas_referencia_sin_redondear':'29.7','salidas_ejercicio_redondeadas':30,'fraccion_cuidado_supuesta':'0.20','casos_cuidado_supuestos':6,'reduccion_optimista_supuesta':'0.50','casos_evitados_supuestos':3,'reemplazos_por_caso_supuestos':1,'costo_referencia_por_contratacion':str(reference_per_hire),'costo_seis_reemplazos_hipoteticos':str(reference_per_hire*6),'bruto_evitable':str(illustrative_gross),'aportacion_anual':str(annual_company_contribution),'aportacion_mensual':str(monthly_company_contribution),'saldo_neto_hipotetico':str(illustrative_net)},
 'formula_centro':{'base_mxn':'562580000','centros':41,'inpc_base':'137.949','inpc_objetivo':'147.026','costo_operativo_actualizado':str(updated_operation),'construccion_incluida':False,'fraccion_empresarial_supuesta':'0.25','empresas_supuestas':40},
 'sensibilidad':sensitivity,'fuentes':{'ENASIC':ENASIC,'IMCO':IMCO,'BMV':BMV,'Evalua':EVALUA,'Gentera_IFC':IFC,'Altex_IFC':ALTEX},
 'criterios':['95% Gentera: entre mujeres que volvieron después de maternidad, permanencia al menos 12 meses; no efecto causal de guardería.', '40% Altex: declaración de 46 usuarios encuestados en 2021; no reducción de renuncias.','20% por cuidado y 50% de efecto son hipótesis.','No piloto social ejecutado; no ahorros observados.'],
 'sha256_insumos':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [ROOT/'data/analisis_cierre/insumos_costos.json',ROOT/'cliente_flutter/assets/data/comparacion_enfoques.json',ROOT/'docs/entrega/presentacion_final/investigacion_nueva_historia/evidencia_mexico/FUENTES_MEXICO_ADICIONALES.json',ROOT/'docs/entrega/presentacion_final/investigacion_nueva_historia/FUENTES_Y_HALLAZGOS.json']}}
(OUT/'TRAZABILIDAD.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
# PDF de consulta para preguntas del jurado, separado de las 12 láminas.
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from xml.sax.saxutils import escape
styles={
 'title':ParagraphStyle('title',fontName='DeckBold',fontSize=19,leading=25,spaceAfter=16),
 'head':ParagraphStyle('head',fontName='DeckBold',fontSize=12,leading=17,spaceBefore=12,spaceAfter=7),
 'body':ParagraphStyle('body',fontName='Deck',fontSize=10,leading=15,spaceAfter=8),
 'small':ParagraphStyle('small',fontName='Deck',fontSize=8,leading=12,spaceAfter=8,splitLongWords=True)}
story=[]
def para(t,style='body'):story.append(Paragraph(escape(t).replace('\n','<br/>'),styles[style]))
def source(t,url):
 para(t,'small');story.append(Paragraph('<link href="'+escape(url)+'" color="#4C1D95">'+escape(url)+'</link>',styles['small']))
para('Respaldo de la presentación final','title')
para('1. Las cifras sociales: qué significan','head')
for n in [1,2,3,6,7]:
 para(slides[n]['title'].replace('\n',' '),'head');para(slides[n]['notes'])
story.append(PageBreak())
para('2. Cómo calculamos el dinero','title')
para('Empresa del ejemplo: tamaño y salidas','head')
para('450 mujeres (plantilla elegida) × 6.6% (rotación voluntaria femenina BMV 2025) = 29.7 ≈ 30 salidas de referencia. Se supone que 20% están relacionadas con cuidado: 30 × 20% = 6. El 20% no es una estimación mexicana comprobada; se explora como supuesto. La tasa BMV es una referencia del sector financiero, no un promedio de CDMX.')
para('Costo operativo anual y aportación','head')
para('(562,580,000 ÷ 41) × (147.026 ÷ 137.949) = $14,624,331.31 por centro al año. La fuente de operación es Evalúa, precios 2024, centro tipo de 117 lugares, sin construcción. La actualización usa INPC octubre 2026; diciembre 2024 es una convención analítica de base.\n$14,624,331.31 × 25% ÷ 40 = $91,402.07 por empresa/año.\n$91,402.07 ÷ 12 = $7,616.84 ≈ $7,617 por mes.\nEl reparto 75/25 y las 40 empresas son supuestos. Es operación de un centro de referencia, no costo del portal ni presupuesto de orientación. No hay recursos comprometidos.')
para('Ahorro condicional y punto de equilibrio','head')
para('Seis renuncias con reemplazo × $33,934 = $203,604 de contratación de referencia. Si se evitan tres (50%, escenario optimista), el componente evitable es $101,802. Restando $91,402.07 de aportación, el saldo sería $10,399.93 ≈ $10,400. Supone un reemplazo por renuncia y que el costo de referencia sea comparable y completamente evitable. No se demuestra que el apoyo vaya a evitar esos casos.')
rows=[['Renuncias evitadas\n(supuesto)','Costo de contratación\nevitable (MXN)','Saldo tras aporte\n(MXN)']]
for n in range(5):rows.append([str(n),f'${reference_per_hire*n:,.0f}',f'${reference_per_hire*n-annual_company_contribution:,.0f}'])
table=Table(rows,colWidths=[140,180,180]);table.setStyle(TableStyle([('FONTNAME',(0,0),(-1,-1),'Deck'),('FONTNAME',(0,0),(-1,0),'DeckBold'),('FONTSIZE',(0,0),(-1,-1),9),('LEADING',(0,0),(-1,-1),13),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#eeeeee')),('LINEBELOW',(0,0),(-1,0),.6,colors.grey),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8)]));story.append(table)
para('Equilibrio: $91,402.07 ÷ $33,934 = 2.6935 reemplazos equivalentes, o al menos tres casos enteros. Solo se considera beneficio de personas con acceso efectivo al apoyo; un lugar infantil no equivale automáticamente a una trabajadora. No se incorporan beneficios de productividad ni ausentismo sin datos.')
story.append(PageBreak());para('3. Antecedentes mexicanos y fuentes','title')
para(slides[10]['notes'])
para('Referencia comercial, sin transferencia de eficacia','head')
para('Hipocampus anuncia hasta 60% de reducción de rotación en su sitio ROI; no se localizó una metodología causal suficiente para usarlo como eficacia esperada. El 50% del ejemplo sigue siendo un escenario optimista, no una medición. Los resultados negativos se conservan en la gráfica.')
source('INEGI · ENASIC 2022, pp. 1, 14 y 26.',ENASIC)
source('IMCO · Publicación 16/10/2023; salidas del mercado laboral por cuidado.',IMCO)
source('BMV · Informe Anual Integrado 2025, p. 184: tasa voluntaria femenina y costo promedio de contratación.',BMV)
source('Evalúa · Sistema de Cuidados, pp. 142–144 (PDF 144–146): propuesta territorial y costo operativo.',EVALUA)
source('IFC 2025 · Gentera, p. 20 (PDF 22).',IFC)
source('IFC 2022 · Altex–Hipocampus, pp. 8–11; encuesta en p. 10.',ALTEX)
source('Hipocampus · Referencia comercial, no calibración causal.','https://www.hipocampus.mx/roi')
para('Fuentes locales e insumos reproducibles','head')
para('Población: cliente_flutter/assets/data/alcaldias.json (Censo 2020). Directorio: cliente_flutter/assets/data/calidad_directorio.json. Costos e INPC: data/analisis_cierre/insumos_costos.json y fuentes_verificadas.json. Modelo financiero: cliente_flutter/assets/data/comparacion_enfoques.json. Registros de investigación: docs/entrega/presentacion_final/investigacion_nueva_historia/. TRAZABILIDAD.json y ESCENARIOS_EMPRESA.csv acompañan esta entrega.','small')
SimpleDocTemplate(str(OUT/'RESPALDO_DATOS_Y_CALCULOS.pdf'),pagesize=(595.276,841.89),rightMargin=48,leftMargin=48,topMargin=45,bottomMargin=45).build(story)
(OUT/'README.md').write_text('# Presentación final · 12 láminas\n\n- PRESENTACION_FINAL_12.pdf: presentación para proyectar.\n- PRESENTACION_FINAL_12.pptx: versión editable con notas y fuentes.\n- GUION_Y_FUENTES.md: texto sugerido y defensa de cada lámina.\n- RESPALDO_DATOS_Y_CALCULOS.pdf: consulta para responder preguntas, fuera del recorrido.\n- ESCENARIOS_EMPRESA.csv y TRAZABILIDAD.json: cálculos y procedencia.\n\nRegenerar: `python scripts/generar_presentacion_narrativa_12.py`.\n\nSe preservan las versiones anteriores. Los escenarios no son ahorros observados.\n')
print('Generados: PDF y PPTX de 12 láminas, guion, respaldo, CSV y trazabilidad.')
