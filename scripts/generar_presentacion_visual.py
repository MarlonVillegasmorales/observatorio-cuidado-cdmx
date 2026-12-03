#!/usr/bin/env python3
"""Versión visual de ocho láminas, basada en datos existentes y branding Flutter."""
from pathlib import Path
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
OUT=ROOT/'docs/entrega/presentacion_final/version_visual_8';ASSETS=OUT/'recursos'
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

s=slide('Iztapalapa concentra una parte\nimportante de la población infantil','Un territorio de amplio alcance',
 'Fuente: INEGI, Censo de Población y Vivienda 2020. Agregado por alcaldía; mapa de límites del repositorio.',
 'Iztapalapa registra 103,148 habitantes de 0 a 4 años en los datos preparados del Censo 2020, el mayor volumen absoluto entre las 16 alcaldías. Equivale al 21.49% del grupo de CDMX. No es población actual ni demanda efectiva y no se mezcla con la cobertura 0–2 de 2023. Fuente digital INEGI ITER, sin página. El mapa usa las geometrías preparadas del proyecto y resalta la alcaldía sin inventar domicilios.')
text(s,.76,3.0,6.7,1.2,'103,148',68,D,True)
text(s,.8,4.5,6.35,.8,'Niñas y niños de 0 a 4 años',25,INK,True)
pill(s,.82,5.6,2.3,'CENSO 2020')
image(s,7.3,2.6,5.1,3.97,ASSETS/'mapa_iztapalapa.png')
pill(s,9.05,6.15,2.65,'IZTAPALAPA',B,WHITE)

s=slide('Los datos ayudan a acercar\nla información de cuidado','Directorio documental de Iztapalapa',
 'Fuente: directorio institucional multianual del proyecto. Ejemplos: Congreso CDMX, documento de 2020, pp. 4–5 del PDF.',
 'Tenemos 42 sedes documentadas, no 42 centros recién abiertos o lugares disponibles. El directorio es una compilación multianual y no un censo actual. Apolocalco, La Norma y Yunuén son tres de las cinco fichas cotejadas con un documento institucional de 2020. Domicilios y horarios históricos no acreditan operación vigente. La aportación que defendemos es la organización y trazabilidad de la información; no asignamos plazas. No se presentan vacantes como conocidas.')
rect(s,.7,2.95,4.1,3.55,B,True)
text(s,1.05,3.2,3.4,1.35,'42',85,WHITE,True)
text(s,1.08,4.95,3.3,1.05,'sedes\ndocumentadas',26,WHITE,True)
for i,(name,desc) in enumerate([('Apolocalco','San Francisco Apolocalco'),('La Norma','Barrio de San Miguel'),('Yunuén','Miguel de la Madrid')]):
 y=2.97+i*1.19;rect(s,5.15,y,7.43,1.02,WHITE,True)
 circle(s,5.42,y+.23,.49,S);text(s,6.15,y+.15,5.95,.4,name,22,D,True);text(s,6.15,y+.6,5.95,.3,desc,16,M)

s=slide('Transformamos información dispersa\nen una herramienta accesible','Localizar · Comparar · Explorar',
 'Fuente: funcionalidades del Observatorio y cierre técnico registrado el 01/12/2026. Demostración académica publicada.',
 'El producto integra mapa y directorio, comparación territorial y simuladores con reglas explícitas. Se puede mostrar la app de forma breve desde el enlace final. Las pantallas son una demostración académica y los ejemplos de compatibilidad usan solicitudes ficticias. Dos interfaces: Flutter/Firebase y Streamlit. Esta presentación muestra funciones mediante un esquema, no una captura nueva ni una verificación de disponibilidad de hoy.')
for i,(name,desc,icon,fill) in enumerate([('Localizar','Servicios y fichas\ncon fuentes.','●',WHITE),('Comparar','Datos territoriales\ncon contexto.','↔',S),('Explorar','Escenarios y reglas\nde compatibilidad.','→',WHITE)]):
 x=.7+i*4.07;rect(s,x,2.98,3.8,3.45,fill,True)
 circle(s,x+.27,3.23,.8,B);text(s,x+.44,3.35,.55,.5,icon,28,WHITE,True)
 text(s,x+.3,4.43,3.2,.55,name,28,D,True)
 text(s,x+.3,5.25,3.2,.9,desc,21,M)

s=slide('La brecha de cobertura sustenta\nel enfoque público','Cobertura reportada · CACI públicos de jornada completa',
 'Fuente: Evalúa, Sistema de Cuidados 2023, p. 99 del informe / 101 del PDF. Población de 0 a 2 años; sin preescolar.',
 'La cifra publicada es 5.5% en Iztapalapa frente a 10.7% en CDMX, cobertura de CACI públicos de jornada completa para 0–2 años en 2023. La diferencia es 5.2 puntos porcentuales sobre datos redondeados. Se reportan 48 establecimientos, matrícula de 3,164 y población de referencia de 57,907 para Iztapalapa. No es demanda efectiva ni cobertura de todas las modalidades. No se afirma que Iztapalapa tenga la menor cobertura. El hallazgo apoya estudiar su cobertura y organizar información territorial; la orientación no crea por sí sola nuevas plazas. El directorio reúne 42 sedes de otro universo multianual: no compararlas como si fueran una variación histórica de las 48. La propuesta pública es orientación gratuita para personas adultas que buscan cuidado infantil 0–5, sin condición de empleador. Su efecto en acceso todavía no se ha medido.')
rect(s,.72,2.95,6.6,3.55,WHITE,True)
text(s,1.0,3.2,6.0,.45,'Niñas y niños de 0 a 2 años · 2023',20,INK,True)
for yy,label,value,color in [(4.07,'Iztapalapa',5.5,B),(5.16,'CDMX',10.7,'A78BFA')]:
 text(s,1.0,yy,1.8,.45,label,19,INK,True)
 rect(s,3.05,yy+.08,2.8*value/12,.25,color)
 text(s,3.17+2.8*value/12,yy-.06,1.1,.5,f'{value:.1f}%',23,D,True)
text(s,7.78,3.18,4.8,1.0,'Una necesidad\nterritorial documentada',25,D,True)
text(s,7.8,4.6,4.6,1.4,'Propuesta: orientación\ninfantil gratuita e información\norganizada por territorio.',22,INK)
pill(s,7.8,6.0,4.6,'Sin condición de empleador',MINT,TEAL)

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

s=slide('La ciencia de datos permite\ncomparar decisiones','Datos reales · Escenarios explícitos · Evaluación técnica',
 'Fuente: evaluación centros-v1 del repositorio, 114 escenarios sintéticos. Resultados reproducibles; no resultados de participantes.',
 'Integramos datos públicos, agregamos indicadores evitando duplicar totales, revisamos faltantes y conservamos fuentes y periodos. Calculamos escenarios financieros y evaluamos reglas de compatibilidad en 114 casos sintéticos, incluyendo sensibilidad a horario, radio, capacidad y orden. En 100 permutaciones del conjunto base se mantuvieron 5 recomendaciones, pero los ganadores variaron frente al orden base en 99. La cifra de 114 describe escenarios, no personas. No se entrenó un modelo causal ni se demostró ahorro o efecto laboral. Los insumos institucionales son reales y las entradas de simulación están identificadas como sintéticas.')
rect(s,.7,2.95,4.35,3.55,D,True);text(s,1.04,3.2,3.65,1.3,'114',79,WHITE,True)
text(s,1.08,4.9,3.5,1.15,'escenarios sintéticos\npara evaluar\nreglas del algoritmo',21,WHITE,True)
for i,(title,desc) in enumerate([('Datos','Fuentes, periodos y territorio'),('Análisis','Indicadores y calidad documental'),('Escenarios','Costos y reglas de compatibilidad')]):
 y=3.08+i*1.1;circle(s,5.5,y+.05,.25,B);text(s,6.0,y,6.1,.4,title,24,D,True);text(s,6.03,y+.48,6.1,.42,desc,18,M)

s=slide('Una plataforma para conectar\ninformación, cuidado y decisiones','Observatorio de Economía del Cuidado CDMX',
 'Equipo: Marlon · Karla · Azael. Aplicaciones y evidencia del cierre técnico: 01/12/2026.',
 'Cierre: «Convertimos información dispersa en una herramienta que se puede consultar, explicar y utilizar para comparar propuestas. El enfoque público plantea orientación accesible; el empresarial explora cómo compartir el financiamiento. La ciencia de datos conecta ambos». Tenemos aplicaciones publicadas, fuentes identificadas y escenarios comparables. No afirmar reducción de renuncias, creación de centros, familias atendidas ni impacto causal. El enlace principal es Firebase; el complemento de búsqueda y simulación está en Streamlit. Los originales y el informe consolidado conservan la investigación.',dark=True)
for x,label in [(.82,'Información'),(4.95,'Orientación'),(9.07,'Escenarios')]:
 rect(s,x,3.1,3.45,.88,'6036A6',True);text(s,x+.22,3.33,3.0,.5,label,23,WHITE,True)
text(s,.86,4.55,11.6,.95,'Datos trazables. Propuestas comparables.\nUna herramienta publicada.',27,WHITE,True)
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
pdf=canvas.Canvas(str(OUT/'PRESENTACION_VISUAL.pdf'),pagesize=(W*72,H*72));pdf.setTitle(prs.core_properties.title)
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
pdf.save();prs.save(OUT/'PRESENTACION_VISUAL.pptx')
md=['# Guion de la presentación visual','', 'Ocho diapositivas principales, 5–7 minutos orientativos. Fuentes y matices en notas del PowerPoint; sin láminas adicionales en el recorrido. La evidencia conserva su corte del 1 de diciembre de 2026.','']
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
manifest={'diapositivas':8,'corte_evidencia':'2026-12-01','version':'visual-8-evidencia-enfoques','sha256_insumos':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
(OUT/'TRAZABILIDAD.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
import runpy
runpy.run_path(str(ROOT/'scripts/generar_defensa_enfoques.py'),run_name='__main__')
print('Generados: PRESENTACION_VISUAL.pptx, PRESENTACION_VISUAL.pdf y GUION_Y_FUENTES.md (8 diapositivas).')
