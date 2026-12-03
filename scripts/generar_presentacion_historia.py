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
fig,ax=plt.subplots(figsize=(7.0,2.9))
values=[float(Decimal(row['saldo_neto_hipotetico']))/1000 for row in sensitivity]
colors=['#D9D3E6','#D9D3E6','#D9D3E6','#'+B,'#'+TEAL]
bars=ax.bar(range(5),values,width=.58,color=colors)
ax.axhline(0,color='#'+INK,linewidth=1)
for i,(bar,value) in enumerate(zip(bars,values)):
 ax.annotate(f'{value:+.1f}',(bar.get_x()+bar.get_width()/2,value),textcoords='offset points',xytext=(0,5 if value>=0 else -14),ha='center',fontsize=12,fontweight='bold',color='#'+INK)
ax.set_ylim(-120,70);ax.set_yticks([-100,-50,0,50]);ax.set_xticks(range(5))
ax.set_xlabel('Renuncias por cuidado evitadas al año (supuestas)',fontsize=11)
ax.set_ylabel('Saldo neto anual\n(miles de MXN)',fontsize=11)
ax.tick_params(labelsize=11);ax.spines[['top','right','left']].set_visible(False);ax.spines['bottom'].set_color('#D9D3E6')
ax.grid(axis='y',alpha=.12);ax.set_axisbelow(True)
fig.tight_layout(pad=.9)
fig.savefig(ASSETS/'saldo_por_renuncias.png',dpi=260,bbox_inches='tight',transparent=True);plt.close(fig)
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

s=slide('El apoyo al cuidado busca\nprevenir renuncias laborales','Objetivo del programa · Ruta de beneficio hipotética',
 'Referencia: Grupo BMV, Informe Anual Integrado 2025, p. 184. El vínculo entre apoyo y renuncias es una hipótesis, no un efecto observado.',
 'El objetivo es prevenir renuncias relacionadas con responsabilidades de cuidado. Si el apoyo permite que alguien permanezca en su empleo y la empresa habría reemplazado su salida, podría evitarse un costo de reemplazo. Esa cadena no ha sido medida por el programa. Para ilustrar solamente el componente de contratación usamos $33,934, costo promedio reportado por Grupo BMV en 2025, página 184. No es un costo de renuncia publicado ni costo total de reemplazo; la fuente no atribuye bajas a cuidados ni mide retención por una intervención. Reporta 127 vacantes cubiertas (91 externas y 36 internas), con promedio sectorial financiero. El escenario supone que esa referencia resulta aplicable y completamente evitable y que cada renuncia evitada elimina un reemplazo que habría ocurrido. No se pretende frenar nuevas contrataciones de crecimiento. Los datos de la fuente y los supuestos de la cadena se distinguen.')
for x,title in [(.83,'Apoyo\nal cuidado'),(4.96,'Renuncia\nevitada'),(9.08,'Reemplazo\nevitado')]:
 rect(s,x,3.0,3.42,1.45,WHITE,True)
 text(s,x+.23,3.29,2.98,.95,title,25,D,True)
text(s,4.37,3.41,.43,.58,'→',28,B,True);text(s,8.49,3.41,.43,.58,'→',28,B,True)
text(s,.96,4.78,11.3,.4,'SI EL APOYO PERMITE QUE LA PERSONA PERMANEZCA EN SU EMPLEO',14,D,True)
text(s,.94,5.44,4.55,.9,f'${reference_per_hire:,.0f}',47,D,True)
text(s,5.72,5.48,6.63,.95,'Referencia publicada por contratación.\nSirve para valorar un posible reemplazo evitado.',20,INK,True)

s=slide('Así calculamos la aportación\nanual por empresa','Financiamiento del centro de referencia · Escenario central',
 'Fuentes: Evalúa, p. 144 / PDF 146; opinión presupuestaria p. 34; INPC, p. 1. Cifras redondeadas; 25% y 40 empresas son supuestos.',
 'La cadena de cálculo parte de $562.58 millones anuales para 41 centros propuestos a precios de 2024 (Evalúa, p. 144 / PDF 146; corroboración en opinión presupuestaria p. 34). Por centro son $13,721,463.41. Se actualiza con INPC 147.026 de octubre 2026 / 137.949 de diciembre 2024: factor 1.06579968 y costo actualizado $14,624,331.31 al año. El mes base es convención analítica porque Evalúa solo dice precios 2024; índice general, no específico de cuidado. La propuesta reparte el 25% de ese costo entre 40 empresas hipotéticas: $14,624,331.3108468 × 0.25 / 40 = $91,402.0706928 al año, o $7,616.8392244 mensuales. En pantalla se redondean precios, pero la cuota se calcula con decimales completos. No es costo del portal o del programa de orientación, ni inversión inicial, tarifa aprobada o compromiso de una empresa. La referencia centro tiene 117 lugares, sin construcción; el perfil central supone 99 ocupados. El porcentaje y número de empresas son decisiones exploratorias, no resultados empíricos.')
for x,value,desc in [(.84,'$14.62 M','Operación anual\npor centro de referencia'),(4.94,'25%','Participación empresarial\nsupuesta'),(9.04,'40','Empresas\nhipotéticas')]:
 rect(s,x,2.98,3.45,1.65,WHITE,True)
 text(s,x+.21,3.15,3.03,.67,value,35,D,True)
 text(s,x+.24,3.95,2.97,.62,desc,16,M)
text(s,4.39,3.35,.4,.55,'×',27,B,True);text(s,8.49,3.35,.4,.55,'÷',27,B,True)
text(s,.99,4.88,11.7,.38,'Base: ($562.58 M ÷ 41) × INPC (oct. 2026: 147.026 ÷ dic. 2024: 137.949).',14,M)
rect(s,.87,5.45,11.58,1.22,S,True)
text(s,1.12,5.58,10.9,.28,'APORTACIÓN POR EMPRESA · PROPUESTA CALCULADA',12,D,True)
text(s,1.14,5.99,6.95,.62,f'${annual_company_contribution:,.0f} al año',34,D,True)
text(s,8.65,6.1,3.5,.5,f'≈ ${monthly_company_contribution:,.0f} al mes',22,D,True)

s=slide('Prevenir renuncias podría\ncompensar la aportación','Sensibilidad simulada · No es impacto observado',
 'Cálculo propio: renuncias evitadas × 1 reemplazo × $33,934 − $91,402.07. Supone referencia aplicable y totalmente evitable; cifras redondeadas.',
 'Se exploran de cero a cuatro renuncias por cuidado evitadas al año, sin atribuir probabilidad a cada caso ni afirmar que el programa haya evitado alguna. Por cada una se supone un reemplazo no realizado. Se usa $33,934 como referencia parcial de contratación aplicable y completamente evitable. Saldo = renuncias supuestas × 1 reemplazo × $33,934 − $91,402.0706928 de aporte anual. Con 0: −$91,402.07; con 1: −$57,468.07; con 2: −$23,534.07; con 3: +$10,399.93; con 4: +$44,333.93. Los positivos y negativos muestran sensibilidad, no predicción de impacto. No usamos el costo sintético de $30,800 de ESC_001 ni llamamos $33,934 costo total de una renuncia. Las familias recibirían orientación y opciones documentadas; lo público propone colaboración y orientación gratuita; la empresa explora permanencia laboral y un posible saldo económico. No se confirman convenios, lugares ni retención real. La cuota corresponde al centro de referencia y se distingue del presupuesto pendiente de orientación. El simulador permite explorar condiciones, no valida su efecto.')
pill(s,.8,2.94,3.72,'Familias: orientación')
pill(s,4.82,2.94,3.72,'Público: colaboración')
pill(s,8.84,2.94,3.72,'Empresa: permanencia',MINT,TEAL)
image(s,.73,3.67,7.0,2.82,ASSETS/'saldo_por_renuncias.png')
text(s,8.11,3.77,4.35,1.0,f'${illustrative_net:,.0f}',51,D,True)
text(s,8.2,5.03,4.13,1.05,'netos hipotéticos\ncon 3 renuncias evitadas.',21,INK,True)
text(s,8.23,6.13,4.02,.5,'Un reemplazo evitado\npor cada renuncia evitada.',14,M)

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
paths=['cliente_flutter/lib/main.dart','data/analisis_cierre/contexto_discapacidad.json','cliente_flutter/assets/data/alcaldias.json','cliente_flutter/assets/data/calidad_directorio.json','cliente_flutter/assets/data/comparacion_enfoques.json','data/evaluacion_algoritmo/evaluacion.json','data/analisis_cierre/fuentes_verificadas.json','data/analisis_cierre/hallazgos.json','data/analisis_cierre/costos_calculados.json','data/analisis_cierre/insumos_costos.json','data/processed/mapa_alcaldias/alcaldias.geojson','data/auditoria/cotejo_cinco_fichas.json','docs/entrega/FICHA_PROGRAMA_SOCIAL.md','docs/entrega/cierre_final/VALIDACION.json']
manifest={'diapositivas':9,'corte_evidencia':'2026-12-01','version':'historia-9-renuncias-costos-trazables',
 'cifras_de_referencia':{'poblacion_0_4_iztapalapa_2020':pop['poblacion_0_4'],
                    'cobertura_0_2_modalidad_publica_2023_pct':public_coverage['Iztapalapa_pct'],
                    'directorio_sedes_iztapalapa':quality['sedes'],
                    'referencia_contratacion_bmv_2025_mxn':cost_reference,
                    'aporte_empresarial_anual_central_mxn':str(corporate_total)},
 'ejemplo_empresarial':{'tipo':'Escenario ilustrativo; no impacto observado',
                        'renuncias_por_cuidado_evitadas_supuestas':avoided_resignations,
                         'reemplazos_por_renuncia_evitada_supuestos':str(replacements_per_resignation),
                        'referencia_bmv_por_contratacion_mxn':str(reference_per_hire),
                        'ahorro_bruto_hipotetico_mxn':str(illustrative_gross),
                        'aportacion_anual_empresa_mxn':str(annual_company_contribution),
                        'aportacion_mensual_empresa_mxn':str(monthly_company_contribution),
                        'neto_hipotetico_mxn':str(illustrative_net),
                        'condiciones':'Referencia BMV aplicable y completamente evitable; Tres renuncias por cuidado evitadas y un reemplazo no realizado por cada una; hipótesis no medida.'},
 'sensibilidad_renuncias':sensitivity,
 'formula_aportacion':{'base_total_mxn':str(Decimal(cost_inputs['costo_total_mdp_2024'])*1000000),
                       'centros':cost_inputs['centros_propuestos'],
                       'inpc_base':cost_inputs['inpc_base_dic_2024'],
                       'inpc_objetivo':cost_inputs['inpc_objetivo_oct_2026'],
                       'costo_operativo_actualizado_por_centro_mxn':str(updated_operation),
                       'participacion_empresarial_supuesta':'0.25',
                       'empresas_supuestas':central['empresas']},
 'grafico_cobertura':{'figuras':100,'completas_resaltadas':5,'fraccion_sexta':0.5,
                     'interpretacion':'Matrícula en la modalidad indicada; gris no implica ausencia de cualquier cuidado.'},
 'qr_url':'https://proyecto-cuidado-21dcb.web.app/',
 'sha256_insumos':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
(OUT/'TRAZABILIDAD.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
from respaldo_presentacion_renuncias import generar_respaldo
generar_respaldo(ROOT,OUT)

print('Generados: PRESENTACION_FINAL_9.pptx, PRESENTACION_FINAL_9.pdf y GUION_Y_FUENTES.md (9 diapositivas).')
