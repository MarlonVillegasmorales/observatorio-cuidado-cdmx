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
OUT=ROOT/'docs/entrega/presentacion_final/version_historia_9';ASSETS=OUT/'recursos'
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
avoided_hires=3
reference_per_hire=Decimal(cost_reference)
illustrative_gross=reference_per_hire*avoided_hires
annual_company_contribution=Decimal(central['aporte_por_empresa'])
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
# Cien figuras: cinco completas y media figura representan el 5.5% publicado.
from matplotlib.patches import Circle as PlotCircle, FancyBboxPatch, Rectangle as PlotRectangle
fig,ax=plt.subplots(figsize=(4,4))
for i in range(100):
 x=i%10; y=9-i//10
 shapes=[PlotCircle((x+.5,y+.72),.13),FancyBboxPatch((x+.29,y+.08),.42,.43,boxstyle='round,pad=0.015,rounding_size=0.09')]
 for patch in shapes:
  patch.set_facecolor('#D9D3E6');patch.set_edgecolor('none');ax.add_patch(patch)
 if i<6:
  overlay=[PlotCircle((x+.5,y+.72),.13),FancyBboxPatch((x+.29,y+.08),.42,.43,boxstyle='round,pad=0.015,rounding_size=0.09')]
  clip=PlotRectangle((x,y),.5 if i==5 else 1,1,transform=ax.transData)
  for patch in overlay:
   patch.set_facecolor('#'+B);patch.set_edgecolor('none');ax.add_patch(patch);patch.set_clip_path(clip)
ax.set_xlim(-.1,10.1);ax.set_ylim(-.1,10.1);ax.set_aspect('equal');ax.axis('off')
fig.savefig(ASSETS/'cobertura_100.png',dpi=280,bbox_inches='tight',transparent=True);plt.close(fig)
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

s=slide('¿Quién cuida\nmientras tú trabajas?','Una pregunta cotidiana · Una propuesta basada en datos',
 'Observatorio de Economía del Cuidado CDMX. Pregunta de apertura y motivación del programa, no resultado de una medición.',
 'Abrir: «¿Quién cuida mientras tú trabajas? Organizar el cuidado también forma parte de poder trabajar. Nuestro proyecto aborda una parte concreta: reunir información de servicios infantiles y comparar propuestas de orientación y financiamiento». Es una pregunta al público, no se afirma una tasa de renuncia o un efecto laboral. El programa es una propuesta y la app una demostración publicada. No estamos operando guarderías o asignando lugares.',dark=True)
text(s,.9,3.25,7.2,1.75,'Organizar el cuidado\ntambién forma parte\nde poder trabajar.',32,WHITE,True)
rect(s,8.72,3.12,3.6,1.08,'6036A6',True)
text(s,9.1,3.43,2.95,.55,'Cuidar',29,WHITE,True)
text(s,10.18,4.42,.7,.65,'↕',34,WHITE,True)
rect(s,8.72,5.18,3.6,1.08,'6036A6',True)
text(s,9.1,5.49,2.95,.55,'Trabajar',29,WHITE,True)
text(s,.94,5.85,6.7,.55,'Información + orientación + financiamiento',19,'EDE9FE')

s=slide('En Iztapalapa vivían más de 103 mil\nniñas y niños menores de cinco años','La dimensión del territorio',
 'Fuente: INEGI, Censo de Población y Vivienda 2020. Población de 0 a 4 años, agregada por alcaldía sin duplicar totales.',
 'El dato exacto preparado es 103,148 habitantes de 0 a 4 años en Iztapalapa, Censo 2020. En pantalla se redondea como más de 103 mil. Es el mayor volumen absoluto entre las 16 alcaldías del preparado y 21.49% del grupo en CDMX. No es población actual ni solicitudes de cuidado. Se usa para dimensionar el territorio, no para estimar demanda o lugares necesarios. El mapa solo resalta la alcaldía.')
text(s,.8,3.12,7.1,1.2,'103 mil',76,D,True)
text(s,.9,4.62,6.3,.85,'niñas y niños de 0 a 4 años',24,INK,True)
pill(s,.96,5.92,2.65,'CENSO 2020')
image(s,7.62,2.78,4.7,3.66,ASSETS/'mapa_iztapalapa.png')
pill(s,9.02,6.19,2.85,'IZTAPALAPA',B,WHITE)

s=slide('De cada 100 menores de tres años,\nentre 5 y 6 estaban inscritos','Servicios públicos infantiles de jornada completa',
 'Fuente: Evalúa, Sistema de Cuidados 2023, p. 99 / PDF 101. Indicador publicado: 5.5%. CACI públicos, 0–2 años; sin preescolar.',
 'El informe publica cobertura de 5.5% en Iztapalapa para niñas y niños de 0 a 2 años en CACI públicos de jornada completa, sin preescolar, en 2023. Lo explicamos como entre 5 y 6 de cada 100. El gráfico tiene 100 figuras: cinco moradas y media sexta, para conservar el 5.5% original. No son registros individuales. Las grises no equivalen a niños sin ningún cuidado: este indicador solo cuenta una modalidad. No afirmar que el resto carece de cuidado, que son familias buscando lugar ni que se mide demanda actual. El comparativo CDMX 10.7% queda en el respaldo, sin cargar la lámina.')
text(s,.86,3.02,6.7,1.48,'Entre 5 y 6\nde cada 100',44,D,True)
text(s,.92,4.83,6.15,1.1,'En servicios públicos infantiles\nde jornada completa.\nIztapalapa · 2023',20,INK,True)
text(s,.97,6.25,6.15,.35,'Morado: matrícula en esa modalidad.',16,M)
image(s,7.88,2.8,4.05,4.05,ASSETS/'cobertura_100.png')

s=slide('Reunimos información para facilitar\nla búsqueda de cuidado','Nuestra respuesta · Un observatorio académico publicado',
 'Fuente: directorio multianual de Iztapalapa y funcionalidades del proyecto. Evidencia técnica registrada al 01/12/2026.',
 'El directorio reúne 42 sedes documentadas en Iztapalapa. La app permite localizar servicios, consultar fichas con fuentes y comparar información. Es una compilación de años y redes distintos, no censo actual o lugares disponibles. Los ejemplos cotejados incluyen Apolocalco, La Norma y Yunuén en documento institucional 2020. Mostrar el mapa en la app si el tiempo lo permite. En esta lámina las funciones son un esquema y no una captura nueva de la aplicación. No se asignan plazas ni se confirma inscripción.')
rect(s,.72,2.98,3.5,3.55,B,True)
text(s,1.08,3.24,2.9,1.3,'42',85,WHITE,True)
text(s,1.12,4.92,2.83,1.0,'sedes\ndocumentadas',24,WHITE,True)
for i,(title,detail) in enumerate([('Localizar','Servicios por territorio.'),('Consultar','Fichas con fuentes.'),('Comparar','Información con contexto.')]):
 yy=3.02+i*1.17;rect(s,4.6,yy,7.96,1.0,WHITE if i!=1 else S,True)
 circle(s,4.91,yy+.25,.43,B);text(s,5.63,yy+.13,6.4,.4,title,23,D,True);text(s,5.66,yy+.6,6.25,.3,detail,16,M)

s=slide('Orientación gratuita para que\nla información llegue a las familias','Enfoque público · Programa social propuesto',
 'Fuente: Ficha del programa “Orientación informada para el cuidado infantil en Iztapalapa”. Actividades propuestas, no piloto ejecutado.',
 'El programa propone orientación voluntaria y gratuita a personas adultas de Iztapalapa que buscan cuidado infantil de 0 a 5 años. Se justifica por el diagnóstico territorial y la información fragmentada. La consulta orienta hacia opciones documentadas; el contacto, requisitos e inscripción se gestionan directamente con el centro. El acceso no dependería del empleador o aportación empresarial. No se presenta la orientación como creación de plazas ni se atribuye un aumento de cobertura medido. Consulta sin registro familiar; no solicitamos diagnósticos.')
pill(s,.87,2.97,6.67,'Acceso sin condición de empleador',MINT,TEAL)
for x,title,desc in [(.84,'Necesidad\nde cuidado','Zona, edad y horario.'),(4.94,'Consulta\nde opciones','Información documentada.'),(9.04,'Contacto\ncon el centro','Gestión directa de admisión.')]:
 rect(s,x,4.02,3.45,2.31,WHITE,True)
 text(s,x+.22,4.32,3.03,.95,title,24,D,True)
 text(s,x+.24,5.55,2.98,.53,desc,16,M)
text(s,4.35,4.82,.52,.5,'→',28,B,True);text(s,8.45,4.82,.52,.5,'→',28,B,True)

s=slide('Evitar contrataciones también\npuede evitar costos','Referencia publicada + escenario ilustrativo',
 'Fuente: Grupo BMV, Informe Anual Integrado 2025, p. 184. Tres contrataciones evitadas es una condición hipotética, no un resultado observado.',
 'Esta lámina conecta la referencia de contratación con un cálculo ilustrativo. Grupo BMV reporta $33,934 de costo promedio por contratación en 2025, en el sector financiero. Si tres contrataciones de reemplazo se evitaran y ese costo promedio fuera aplicable y completamente evitable, el ahorro bruto hipotético sería 3 × $33,934 = $101,802. No es resultado de BMV ni ahorro de nuestro programa. La fuente publica 127 vacantes cubiertas, 91 contrataciones externas y 36 movimientos internos; el promedio no es costo universal o costo completo de reemplazo. No sabemos cuánto de ese promedio sería marginalmente evitable en una empresa concreta. No se asume una reducción observada de bajas. La sala de lactancia permanece como antecedente en el guion, pero se retira de la pantalla para centrar el argumento. Este ejemplo utiliza BMV, no el costo sintético $30,800 de ESC_001.')
for x,heading,amount,desc,fill in [(.77,'REFERENCIA PUBLICADA',f'${reference_per_hire:,.0f}','por contratación\nreportada por BMV en 2025.',WHITE),(7.01,'3 CONTRATACIONES EVITADAS',f'${illustrative_gross:,.0f}','Ahorro bruto hipotético.',MINT)]:
 rect(s,x,2.99,5.54,3.0,fill,True)
 text(s,x+.27,3.24,5.0,.4,heading,15,D,True)
 text(s,x+.27,3.95,5.0,.87,amount,48,D,True)
 text(s,x+.3,5.05,4.91,.8,desc,20,INK,True)
text(s,6.39,4.05,.47,.6,'→',29,B,True)
text(s,.98,6.34,11.6,.38,'Si el apoyo evita reemplazos, podría evitar sus costos asociados.',18,D,True)

s=slide('Una aportación podría compensarse\ncon contrataciones evitadas','Ejemplo anual para una empresa · Escenario ilustrativo',
 'Fuente: referencia BMV y aportación del escenario central del proyecto. Cifras redondeadas; costo supuesto aplicable y completamente evitable.',
 'Aportación por empresa del escenario central: $91,402.0706928 anuales, aproximadamente $7,616.84 al mes (en pantalla $7,617). Con tres contrataciones evitadas al año y referencia de $33,934 por contratación, el ahorro bruto hipotético es $101,802. Restar la aportación da $10,399.9293072, presentado como $10,400 netos hipotéticos. Se trata de una nueva ilustración condicionada, no un resultado observado ni una predicción del número de contrataciones. Se supone que el costo promedio BMV aplica a la empresa del ejemplo y puede evitarse completamente. La aportación procede del 25% del costo central del centro de referencia dividido entre 40 empresas hipotéticas: $14,624,331.31 × 25% ÷ 40. No es costo por persona ni presupuesto del portal u orientación. El centro tiene 117 lugares teóricos y el perfil central 99 ocupados supuestos. Si no se evita ninguna contratación, el saldo sería −$91,402.07 bajo estas reglas. No hay empresas comprometidas. No se mezcla este ejemplo con los $30,800 por baja de ESC_001.')
rect(s,.77,3.0,4.85,3.6,B,True)
text(s,1.08,3.35,4.18,1.06,f'${illustrative_net:,.0f}',58,WHITE,True)
text(s,1.14,4.74,4.1,.85,'netos hipotéticos\nal año',25,WHITE,True)
text(s,1.15,5.95,4.08,.4,'Si se evitan 3 contrataciones.',15,WHITE)
for yy,label,amount in [(3.08,'Ahorro bruto hipotético',illustrative_gross),(4.36,'Aportación anual',annual_company_contribution)]:
 rect(s,5.98,yy,6.57,1.0,WHITE,True)
 text(s,6.19,yy+.15,3.68,.63,label,19,INK,True)
 text(s,10.12,yy+.26,2.2,.5,f'${amount:,.0f}',23,D,True)
text(s,6.18,5.91,6.1,.48,f'≈ ${monthly_company_contribution:,.0f} mensuales de aportación.',21,D,True)

s=slide('Una colaboración con beneficios\nconcretos para cada parte','Beneficios propuestos · Familias, sector público y empresas',
 'Fuente: objetivos del programa, funciones y escenarios del proyecto. Colaboración propuesta; no ahorro o impacto observado.',
 'Familias: consultar opciones de cuidado en una misma plataforma, con ubicación, información documentada y fuentes. El directorio y mapa son funciones existentes; no se garantiza lugar o inscripción. Sector público: propuesta de orientación gratuita y alternativa de colaboración para compartir el financiamiento del centro de referencia, sin atribuir convenios o presupuesto aprobado. Empresas: explorar apoyos al cuidado y comparar su aportación con posibles costos de contratación evitados, bajo condiciones explícitas. No se afirma que el apoyo cause reducción de bajas o ahorro por persona. La ciencia de datos integra fuentes, revisa periodos y calidad y calcula escenarios explicables. El simulador es un respaldo para la exploración, no una prueba de eficacia. Cierre oral: «El programa conecta la necesidad de cuidado con una propuesta de orientación y colaboración financiera».')
for i,(title,desc,col) in enumerate([('Familias','Opciones de cuidado\nen una misma plataforma,\ncon ubicación y fuentes.',WHITE),('Sector público','Orientación gratuita\ny una alternativa para\ncompartir financiamiento.',S),('Empresas','Comparar su aportación\ncon posibles costos de\ncontratación evitados.',MINT)]):
 x=.74+i*4.04;rect(s,x,3.01,3.75,3.05,col,True)
 circle(s,x+.27,3.24,.28,B if i<2 else TEAL)
 text(s,x+.29,3.91,3.17,.58,title,25,D,True)
 text(s,x+.31,4.75,3.14,1.18,desc,17.5,M)
text(s,.97,6.38,11.5,.35,'Conectamos el cuidado con orientación y colaboración financiera.',17,D,True)

s=slide('Conectamos información,\ncuidado y decisiones','Observatorio de Economía del Cuidado CDMX',
 'Equipo: Marlon · Karla · Azael. Aplicaciones y evidencia del cierre técnico: 01/12/2026.',
 'Cerrar: «El Observatorio reúne información para las familias y permite comparar propuestas para apoyar el cuidado. Desde lo público planteamos orientación gratuita; desde lo empresarial exploramos participación financiera. Nuestra contribución es información trazable y decisiones explicables». Mostrar el enlace o QR de la app; Streamlit complementa búsquedas y simuladores. No atribuir convenios, operación con familias, ahorro causado o impacto laboral. La evidencia técnica está registrada al 01/12/2026, no es una nueva prueba del estado de la web al generar la presentación. Mantener una copia local por las pausas de alojamiento gratuito.',dark=True)
text(s,.9,3.06,7.3,1.7,'Datos para orientar.\nPropuestas para colaborar.',33,WHITE,True)
text(s,.98,5.03,7.0,.75,'Aplicación publicada · Fuentes identificadas\nCálculos que se pueden reconstruir',20,'EDE9FE')
rect(s,.99,6.08,7.43,.6,WHITE,True);text(s,1.16,6.25,7.05,.36,'proyecto-cuidado-21dcb.web.app',21,D,True)
link(s,.99,6.08,7.43,.6,'https://proyecto-cuidado-21dcb.web.app/')
image(s,9.06,3.03,3.15,3.15,ASSETS/'acceso_observatorio.png')
text(s,9.18,6.4,3.0,.35,'Explora el Observatorio',15,WHITE,True)
link(s,9.06,3.03,3.15,3.15,'https://proyecto-cuidado-21dcb.web.app/')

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
prs.core_properties.title='Observatorio del cuidado · Presentación narrativa de nueve diapositivas'
prs.core_properties.author='Equipo del Observatorio'
pdf=canvas.Canvas(str(OUT/'PRESENTACION_FINAL_9.pdf'),pagesize=(W*72,H*72));pdf.setTitle(prs.core_properties.title)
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
pdf.save();prs.save(OUT/'PRESENTACION_FINAL_9.pptx')
md=['# Guion de la presentación narrativa','', 'Nueve diapositivas principales, 7–9 minutos orientativos. Fuentes y matices en notas del PowerPoint; sin láminas adicionales en el recorrido. La evidencia conserva su corte del 1 de diciembre de 2026.','']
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
manifest={'diapositivas':9,'corte_evidencia':'2026-12-01','version':'historia-accesible-9-revision-678',
 'cifras_de_referencia':{'poblacion_0_4_iztapalapa_2020':pop['poblacion_0_4'],
                    'cobertura_0_2_modalidad_publica_2023_pct':public_coverage['Iztapalapa_pct'],
                    'directorio_sedes_iztapalapa':quality['sedes'],
                    'referencia_contratacion_bmv_2025_mxn':cost_reference,
                    'aporte_empresarial_anual_central_mxn':str(corporate_total)},
 'ejemplo_empresarial':{'tipo':'Escenario ilustrativo; no impacto observado',
                        'contrataciones_evitadas_supuestas':avoided_hires,
                        'referencia_bmv_por_contratacion_mxn':str(reference_per_hire),
                        'ahorro_bruto_hipotetico_mxn':str(illustrative_gross),
                        'aportacion_anual_empresa_mxn':str(annual_company_contribution),
                        'aportacion_mensual_empresa_mxn':str(monthly_company_contribution),
                        'neto_hipotetico_mxn':str(illustrative_net),
                        'condiciones':'Referencia BMV aplicable y completamente evitable; tres contrataciones efectivamente evitadas por el apoyo.'},
 'grafico_cobertura':{'figuras':100,'completas_resaltadas':5,'fraccion_sexta':0.5,
                     'interpretacion':'Matrícula en la modalidad indicada; gris no implica ausencia de cualquier cuidado.'},
 'qr_url':'https://proyecto-cuidado-21dcb.web.app/',
 'sha256_insumos':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
(OUT/'TRAZABILIDAD.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')

print('Generados: PRESENTACION_FINAL_9.pptx, PRESENTACION_FINAL_9.pdf y GUION_Y_FUENTES.md (9 diapositivas).')
