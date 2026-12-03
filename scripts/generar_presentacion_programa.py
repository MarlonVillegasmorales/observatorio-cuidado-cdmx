#!/usr/bin/env python3
"""Presentación centrada en el valor del programa, con cifras de alcance explícito."""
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
OUT=ROOT/'docs/entrega/presentacion_final/version_valor_programa';ASSETS=OUT/'recursos'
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
# Figuras de datos, sin ilustraciones que aparenten representar participantes.
os.environ.setdefault('MPLCONFIGDIR','/tmp/observatorio-matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
plt.rcParams.update({'font.family':'DejaVu Sans','savefig.transparent':True,'text.parse_math':False})
for name,vals,cols in [('cuidados',[dis['mujeres'],dis['hombres']],[B,'D9D3E6']),('financiamiento',[75,25],[B,TEAL])]:
 fig,ax=plt.subplots(figsize=(4,4));ax.pie(vals,colors=['#'+c for c in cols],startangle=90,counterclock=False,wedgeprops={'width':.19,'edgecolor':'white','linewidth':3});ax.axis('equal')
 fig.savefig(ASSETS/(name+'.png'),dpi=240,bbox_inches='tight',transparent=True);plt.close(fig)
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
 text(s,.65,1.02,11.95,1.25,title,31,WHITE if dark else INK,True)
 text(s,.68,2.24,11.7,.3,category.upper(),12,'DED1F2' if dark else B,True)
 rect(s,.67,6.92,11.98,.012,'79609E' if dark else 'D9D3E6')
 text(s,.69,7.03,11.55,.36,source,10.3,'EDE9FE' if dark else M)
 text(s,12.3,7.04,.3,.2,str(len(slides)),10.5,'EDE9FE' if dark else M)
 return s

def pill(s,x,y,w,t,fill=S,c=D):
 rect(s,x,y,w,.5,fill,True);text(s,x+.15,y+.12,w-.3,.3,t,14,c,True)

s=slide('El cuidado tiene\nrostro de mujer','El contexto de nuestra propuesta',
 'Fuente: Evalúa, análisis ENUT 2019. P. 77 del informe / 79 del PDF. CDMX; personas cuidadoras de 12 años o más.',
 'Apertura: «En CDMX, en 2019, las mujeres y adolescentes representaron el 70.7% de quienes cuidaban en su hogar a personas dependientes por discapacidad. Este contexto nos llevó a desarrollar una propuesta enfocada en orientación para el cuidado infantil». El universo es específico: 209,335 mujeres y adolescentes de 296,203 personas de 12 años o más; no cuenta personas con discapacidad ni todos los tipos de cuidado. No demuestra renuncias o su aumento. La fuente es Evalúa, tabla 2.25, p. 77 / PDF 79. El dato es contexto de género y no modifica el alcance infantil del programa.')
text(s,.72,2.95,6.3,1.4,'70.7%',86,D,True)
text(s,.8,4.55,5.95,.5,'Mujeres y adolescentes',24,INK,True)
text(s,.82,5.25,6.15,1.05,'Entre quienes cuidaban en su hogar\na personas dependientes por discapacidad.\nCDMX · 2019',19,M)
image(s,7.7,2.62,4.3,4.3,ASSETS/'cuidados.png')
text(s,8.66,4.25,2.6,.7,'CUIDAR',27,D,True)

s=slide('Iztapalapa tiene una necesidad\ndocumentada de cuidado infantil','Un territorio con brecha de cobertura reportada',
 'Fuente: Evalúa, Sistema de Cuidados 2023. P. 99 del informe / 101 del PDF. CACI públicos de jornada completa, 0–2 años; sin preescolar.',
 'La cobertura reportada en Iztapalapa es 5.5%, frente a 10.7% de CDMX, para CACI públicos de jornada completa y población 0–2 años en 2023. La relación 5.5/10.7 es aproximadamente 51.4%: por eso decimos cerca de la mitad, sin convertir la razón en una caída histórica. Es una diferencia de cobertura para ese universo, no demanda efectiva ni todas las modalidades. No equivale a población actual o déficit de lugares; tampoco afirma que Iztapalapa tenga la cobertura más baja. La orientación organiza información y no crea plazas por sí sola.')
text(s,.85,3.05,5.55,.95,'Cerca de la mitad',38,D,True)
text(s,.9,4.32,5.35,1.0,'del promedio de cobertura\npública infantil de CDMX.',23,INK)
pill(s,.94,5.83,4.75,'POBLACIÓN DE 0 A 2 AÑOS · 2023')
rect(s,6.68,2.95,5.9,3.55,WHITE,True)
for yy,label,value,color in [(3.62,'Iztapalapa',5.5,B),(4.95,'CDMX',10.7,'A78BFA')]:
 text(s,7.02,yy,4.85,.38,label,20,INK,True)
 rect(s,7.02,yy+.6,3.7*value/12,.26,color)
 text(s,7.2+3.7*value/12,yy+.48,1.2,.55,f'{value:.1f}%',24,D,True)

s=slide('Los datos ayudan a acercar\nla información de cuidado','Directorio documental de Iztapalapa',
 'Fuente: directorio institucional multianual del proyecto. Ejemplos: Congreso CDMX, documento de 2020, pp. 4–5 del PDF.',
 'Tenemos 42 sedes documentadas, no 42 centros recién abiertos o lugares disponibles. El directorio es una compilación multianual y no un censo actual. Apolocalco, La Norma y Yunuén son tres de las cinco fichas cotejadas con un documento institucional de 2020. Domicilios y horarios históricos no acreditan operación vigente. La aportación que defendemos es la organización y trazabilidad de la información; no asignamos plazas. No se presentan vacantes como conocidas.')
rect(s,.7,2.95,4.1,3.55,B,True)
text(s,1.05,3.2,3.4,1.35,'42',85,WHITE,True)
text(s,1.08,4.95,3.3,1.05,'sedes\ndocumentadas',26,WHITE,True)
for i,(name,desc) in enumerate([('Apolocalco','San Francisco Apolocalco'),('La Norma','Barrio de San Miguel'),('Yunuén','Miguel de la Madrid')]):
 y=2.97+i*1.19;rect(s,5.15,y,7.43,1.02,WHITE,True)
 circle(s,5.42,y+.23,.49,S);text(s,6.15,y+.15,5.95,.4,name,22,D,True);text(s,6.15,y+.6,5.95,.3,desc,16,M)

s=slide('Los costos de contratación justifican\nevaluar el enfoque empresarial','Referencia publicada · Grupo BMV · 2025',
 'Fuente: Grupo BMV, Informe Anual Integrado 2025. P. 184: costo promedio de contratación; p. 198: Sala de Lactancia.',
 'Grupo BMV publica un costo promedio de contratación de $33,934 en 2025, en su sector financiero. La página 184 reporta 127 vacantes cubiertas, 91 contrataciones externas y 36 movimientos internos. La página 198 reporta Sala de Lactancia como práctica relacionada con necesidades de las mujeres. Son dos antecedentes del mismo informe; no existe una relación causal medida entre ambos. El monto no es un costo universal ni el costo completo de reemplazo. No se extrapola a Iztapalapa y no se sustituye por el costo sintético de $30,800 del simulador. Esto permite fundamentar una evaluación empresarial, no asegurar que el apoyo reducirá bajas o que se recuperará. La herramienta calcula condiciones: beneficio neto hipotético = bajas × reducción supuesta × costo por baja − costo de intervención. El reparto 75/25 es una hipótesis propia de financiamiento del centro y se conserva solo en las notas y en la defensa, no como evidencia real. No hay empresas comprometidas ni rentabilidad observada.')
text(s,.82,3.12,6.3,1.18,'$33,934',65,D,True)
text(s,.9,4.48,5.7,1.2,'Costo promedio de contratación\nreportado por Grupo BMV.',23,INK,True)
rect(s,7.25,2.97,5.35,2.96,S,True)
text(s,7.55,3.25,4.75,.4,'UN APOYO DOCUMENTADO',14,D,True)
text(s,7.55,3.92,4.65,.95,'Sala de Lactancia',29,D,True)
text(s,7.57,4.98,4.65,.6,'Práctica empresarial reportada\nen el mismo informe.',18,M)
text(s,.9,6.19,11.7,.48,'Propuesta: comparar el costo del apoyo con un ahorro hipotético.',19,D,True)

s=slide('La colaboración comparte\nla carga del financiamiento público','Escenario central · Mismo centro infantil de referencia',
 'Fuente: modelo financiero del proyecto sobre costos Evalúa e INPC. Aportación empresarial hipotética, no recursos comprometidos.',
 'El escenario central calcula una operación anual de $14,624,331.31 para un centro de referencia de 117 lugares. En la alternativa mixta 75% es presupuesto público y 25% empresarial: $3,656,082.83 anuales de empresas. Esa suma sustituye parte del financiamiento exclusivamente público del mismo servicio, sin reducir su costo. No es ahorro observado, presupuesto autorizado o dinero obtenido. No equivale al presupuesto del portal o de orientación. Hay 40 empresas y 99 lugares ocupados supuestos. El costo se deriva de Evalúa ($562.58 millones/41 centros, precios 2024) y el INPC octubre 2026/diciembre 2024; sin obra. El mes base es convención analítica y los insumos redondeados limitan precisión.')
text(s,.8,3.06,7.0,1.32,'$3.66 millones',60,D,True)
text(s,.9,4.64,6.9,.95,'de aportación empresarial\nal año, en el escenario central.',24,INK,True)
pill(s,.94,5.95,5.2,'FINANCIAMIENTO COMPARTIDO',MINT,TEAL)
image(s,8.35,2.77,3.85,3.85,ASSETS/'financiamiento.png')
text(s,9.05,4.32,2.8,.58,'ALIANZA',23,D,True)

s=slide('El financiamiento puede explicarse\npor lugar de atención','Aportación empresarial calculada · Escenario central',
 'Fuente: escenario central del modelo. $3,656,082.83 de aportación empresarial anual ÷ 99 lugares ocupados supuestos.',
 'El aporte empresarial total $3,656,082.8277 se divide entre los 99 lugares ocupados del perfil central. Resultado: $36,930.13 anuales por lugar ocupado. Es una imputación promedio de la contribución empresarial, no el costo completo ni una tarifa o ahorro por persona. El costo total por lugar ocupado es $147,720.52, del que $110,790.39 se imputa a la aportación pública. Lugar no equivale a una persona empleada: no hay correspondencia familiar o laboral medida. La cuota por empresa es diferente: $91,402.07 al año, unos $7,616.84 al mes. No se pueden intercambiar estos denominadores. Si cambia la ocupación, cambia el aporte imputado por lugar.')
rect(s,.72,2.96,7.25,3.5,B,True)
text(s,1.04,3.25,6.55,1.12,f'${corporate_per_place:,.0f}',65,WHITE,True)
text(s,1.11,4.83,6.25,.9,'anuales por lugar ocupado\nde participación empresarial.',24,WHITE,True)
text(s,8.48,3.28,3.85,.52,'99 lugares',31,D,True)
text(s,8.52,4.14,3.7,1.12,'ocupados en el\nescenario central.',23,INK)
pill(s,8.5,5.71,3.95,'APORTACIÓN, NO AHORRO')

s=slide('La conveniencia empresarial depende\ndel costo del apoyo y del efecto logrado','Evaluación económica condicional',
 'Fuente: referencia BMV y fórmulas del proyecto. No se ha medido reducción de contrataciones causada por el programa.',
 'Si un apoyo evita una contratación, podría evitarse su costo asociado, pero el beneficio neto depende del gasto de intervención y del efecto real. Los $33,934 de BMV son una referencia parcial y sectorial, no un costo universal ni ahorro del programa. El aporte por lugar $36,930.13 del escenario central supera esa referencia de una contratación: no se promete ganancia por cada persona atendida. La diferencia $2,996.13 no acredita inviabilidad porque las magnitudes no forman una evaluación empresarial propia, pero impide afirmar un retorno unitario automático. La mención al simulador es secundaria: permite explorar condiciones; no acredita que el apoyo produzca el efecto. Distinguimos datos publicados, cálculos y supuestos; esa es parte del método de ciencia de datos.')
for i,(title,detail,fill) in enumerate([('Costo del apoyo','Lo que se invertiría\nen la intervención.',WHITE),('Contratación','El gasto que podría\nevitarse.',S),('Efecto logrado','Las contrataciones\nrealmente evitadas.',WHITE)]):
 x=.72+i*4.05;rect(s,x,3.0,3.76,2.9,fill,True)
 circle(s,x+.28,3.26,.28,B)
 text(s,x+.3,3.94,3.16,.95,title,26,D,True)
 text(s,x+.32,4.98,3.12,.7,detail,18,M)
text(s,.95,6.25,11.7,.4,'Simulador: exploración de costos y condiciones de equilibrio.',17,M)

s=slide('Información para las familias.\nDecisiones para financiar el cuidado.','Observatorio de Economía del Cuidado CDMX',
 'Equipo: Marlon · Karla · Azael. Aplicaciones y evidencia del cierre técnico: 01/12/2026.',
 'Cierre: «Convertimos información dispersa en una herramienta que se puede consultar, explicar y utilizar para comparar propuestas. El enfoque público plantea orientación accesible; el empresarial explora cómo compartir el financiamiento. La ciencia de datos conecta ambos». Tenemos aplicaciones publicadas, fuentes identificadas y escenarios comparables. No afirmar reducción de renuncias, creación de centros, familias atendidas ni impacto causal. El enlace principal es Firebase; el complemento de búsqueda y simulación está en Streamlit. Los originales y el informe consolidado conservan la investigación.',dark=True)
for x,label in [(.82,'Familias'),(4.95,'Sector público'),(9.07,'Empresas')]:
 rect(s,x,3.1,3.45,.88,'6036A6',True);text(s,x+.22,3.33,3.0,.5,label,23,WHITE,True)
text(s,.86,4.55,11.6,.95,'Información organizada. Financiamiento comparable.\nUna herramienta publicada.',27,WHITE,True)
rect(s,.87,5.83,7.5,.67,WHITE,True);text(s,1.1,6.02,7.05,.4,'Explora: proyecto-cuidado-21dcb.web.app',21,D,True)
link(s,.87,5.83,7.5,.67,'https://proyecto-cuidado-21dcb.web.app/')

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
prs.core_properties.title='Observatorio del cuidado · Presentación visual de ocho diapositivas'
prs.core_properties.author='Equipo del Observatorio'
pdf=canvas.Canvas(str(OUT/'PRESENTACION_PROGRAMA.pdf'),pagesize=(W*72,H*72));pdf.setTitle(prs.core_properties.title)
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
pdf.save();prs.save(OUT/'PRESENTACION_PROGRAMA.pptx')
md=['# Guion de la presentación visual','', 'Ocho diapositivas principales, 6–8 minutos orientativos. Fuentes y matices en notas del PowerPoint; sin láminas adicionales en el recorrido. La evidencia conserva su corte del 1 de diciembre de 2026.','']
for i,s in enumerate(slides):md += [f"## {i+1}. {s['title'].replace(chr(10),' ')}",'',s['notes'],'','Fuente: '+s['source'],'']
md += ['## Fuentes para preparar la defensa','',
 'Grupo BMV, Informe Anual Integrado 2025, páginas 184 y 198: https://www.bmv.com.mx/docs-pub/informeAnual/Informe%20Anual%20Integrado%20Grupo%20BMV_2025.pdf','',
 'Evalúa, Sistema de Cuidados 2023: https://www.evalua.cdmx.gob.mx/storage/app/media/2024/se/ee/cuidados/evaluacion-cuidados-vf.pdf',
 '', 'INEGI Censo 2020: https://www.inegi.org.mx/contenidos/programas/ccpv/2020/datosabiertos/iter/iter_00_cpv2020_csv.zip',
 '', 'Congreso CDMX, directorio 2020: https://www.congresocdmx.gob.mx/media/documentos/526a065dea38ebc3ef31cee809413210963f632a.pdf',
 '', 'Modelo de financiamiento: cliente_flutter/assets/data/comparacion_enfoques.json; evaluación: data/evaluacion_algoritmo/evaluacion.json.',
 '', 'Programa: docs/entrega/FICHA_PROGRAMA_SOCIAL.md. Evidencia de publicación: docs/entrega/cierre_final/VALIDACION.json.',
 '', 'No se atribuyen renuncias crecientes, ahorro causado, convenios, vacantes actuales o participantes. Estas precisiones no se reemplazan por afirmaciones positivas sin evidencia.']
(OUT/'GUION_Y_FUENTES.md').write_text('\n'.join(md)+'\n')
paths=['cliente_flutter/lib/main.dart','data/analisis_cierre/contexto_discapacidad.json','cliente_flutter/assets/data/alcaldias.json','cliente_flutter/assets/data/calidad_directorio.json','cliente_flutter/assets/data/comparacion_enfoques.json','data/evaluacion_algoritmo/evaluacion.json','data/analisis_cierre/fuentes_verificadas.json','data/analisis_cierre/hallazgos.json','data/analisis_cierre/costos_calculados.json','data/processed/mapa_alcaldias/alcaldias.geojson','data/auditoria/cotejo_cinco_fichas.json','docs/entrega/FICHA_PROGRAMA_SOCIAL.md','docs/entrega/cierre_final/VALIDACION.json']
manifest={'diapositivas':8,'corte_evidencia':'2026-12-01','version':'valor-programa-8',
 'calculos_centrales':{'aporte_empresarial_anual':str(corporate_total),
                       'lugares_ocupados_supuestos':central['ocupados'],
                       'aporte_empresarial_anual_por_lugar':str(corporate_per_place),
                       'unidad':'MXN; aportaciones hipotéticas, no ahorro observado'},
 'sha256_insumos':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
(OUT/'TRAZABILIDAD.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')

print('Generados: PRESENTACION_PROGRAMA.pptx, PRESENTACION_PROGRAMA.pdf y GUION_Y_FUENTES.md (8 diapositivas).')
