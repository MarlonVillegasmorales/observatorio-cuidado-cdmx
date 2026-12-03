#!/usr/bin/env python3
"""Respaldo legible de afirmaciones y cálculos de la presentación de ocho láminas."""
from pathlib import Path
from decimal import Decimal
import json
from html import escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/entrega/presentacion_final/version_visual_8'
def read(p):return json.loads((ROOT/p).read_text())
def cash(x):return f'${Decimal(str(x)):,.2f}'
cost=read('data/analisis_cierre/costos_calculados.json')
scenarios=read('cliente_flutter/assets/data/comparacion_enfoques.json')['escenarios']
sources=read('data/analisis_cierre/fuentes_verificadas.json')
url_eval=sources[0]['url'];url_bmv=sources[4]['url']
pages=[
('1. Por qué proponemos el enfoque público',[
 ('Cifra publicada', 'La cobertura reportada es 5.5% en Iztapalapa y 10.7% en CDMX. Se refiere a población de 0 a 2 años en CACI públicos de jornada completa, sin preescolar, en 2023. Diferencia: 5.2 puntos porcentuales sobre cifras publicadas redondeadas.'),
 ('Fuente y ubicación', 'Evalúa CDMX, Evaluación diagnóstica y de diseño del Sistema de Cuidados en la Ciudad de México 2023. Página 99 del informe, 101 del visor. La tabla reporta para Iztapalapa 48 establecimientos, matrícula de 3,164 y población de referencia de 57,907.'),
 ('Por qué apoya la propuesta', 'Acredita una diferencia territorial en ese indicador y justifica examinar cobertura y organizar orientación pública infantil. La consulta gratuita y sin condición de empleador es una decisión de diseño del programa, no un resultado estadístico.'),
 ('Conexión con lo que construimos', 'El directorio propio de Iztapalapa compila 42 sedes; 37 incorporan horario (88.1%) y ninguna incorpora vacantes fechadas. Esto documenta una necesidad de organizar y fechar información. La herramienta integra fuentes y permite consultar sus datos, sin atribuir a la orientación la creación de plazas.'),
 ('Respuesta breve para el jurado', '«El enfoque público se justifica por la brecha de cobertura documentada y por la necesidad de información organizada. Nuestra aportación actual es información territorial trazable y un diseño de orientación gratuita».',),
 ('Alcance de la afirmación', 'No es demanda efectiva ni cobertura de todos los servicios. Las 42 sedes del directorio multianual y los 48 establecimientos del indicador de 2023 son universos distintos. No se afirma que Iztapalapa tenga la menor cobertura ni que la orientación ya haya aumentado el acceso.'),
 ('Fuente original',url_eval)]),
('2. Por qué evaluamos el enfoque empresarial',[
 ('Cifra publicada', 'Grupo BMV reporta un costo promedio de contratación de $33,934 en 2025. También reporta 127 vacantes cubiertas: 91 contrataciones externas y 36 movimientos internos. Fuente: Informe Anual Integrado 2025, página 184.'),
 ('Antecedente empresarial real', 'El mismo informe, página 198, describe una Sala de Lactancia entre instalaciones y beneficios adaptados a necesidades de las mujeres. Acredita una práctica reportada por una empresa, no la eficacia de nuestra propuesta.'),
 ('Por qué apoya una evaluación económica', 'El costo de contratar es un gasto documentado y existen apoyos relacionados con cuidados en empresas. Esto da una base para evaluar si una intervención de costo conocido podría cubrirse con bajas evitadas. No prueba que el cuidado cause menos bajas.'),
 ('Condición económica explícita', 'Beneficio neto hipotético = bajas de referencia × reducción supuesta × costo por baja − costo de intervención. Para defender el resultado habría que conocer esos valores en la empresa y medir el efecto. No se confunde el costo parcial de contratación de BMV con un costo completo de reemplazo.'),
 ('Ejemplo del simulador, no dato observado', 'En ESC_001: 2 bajas/año, $30,800 de costo sintético por baja, reducción supuesta de 20% e intervención de $10,000. Ahorro bruto $12,320; neto $2,320; reducción de equilibrio 16.23%. Con efecto cero: neto −$10,000. El costo de BMV no interviene en estas cuentas.'),
 ('Respuesta breve para el jurado', '«Tenemos una referencia empresarial real de contratación y un antecedente de apoyo a cuidados. El simulador permite evaluar condiciones de equilibrio. Todavía no contamos con una medición de reducción de bajas causada por el proyecto».',),
 ('Fuente original',url_bmv)]),
('3. Las cuentas del financiamiento se reconstruyen',[
 ('Qué se está presupuestando', 'El centro infantil de referencia es distinto del portal y del programa de orientación. Evalúa propone 41 centros y $562.58 millones de operación anual a precios de 2024, centro tipo de 117 lugares, sin obra. Página 144 del informe / 146 del visor; corroboración en opinión presupuestaria, página 34.'),
 ('Actualización monetaria', '($562,580,000 ÷ 41) × (147.026 ÷ 137.949) = '+cash(cost['costo_actualizado_centro'])+' anuales por centro. Los índices corresponden a octubre de 2026 y diciembre de 2024. El mes base es una convención; INPC general y monto original redondeado limitan precisión.'),
 ('Reparto 75/25: supuesto propio', 'No es un resultado de investigación ni una aportación comprometida. En la base central, aporte público mixto '+cash(cost['reparto_25_pct_40_empresas']['aporte_publico'])+' y cuota por empresa '+cash(cost['reparto_25_pct_40_empresas']['aporte_por_empresa'])+' al año, igual al 25% del costo central entre 40 empresas.'),
 ('Qué exige el equilibrio', 'Con presupuesto público mixto y cuota por empresa fijos, el umbral de empresas es redondear hacia arriba (costo del escenario − aporte público) ÷ cuota. Los escenarios favorable, central y adverso requieren 24, 40 y 64 empresas. Son umbrales condicionales, no participantes dispuestos a aportar.'),
 ('Riesgo que también muestra el modelo', 'En el adverso, el costo sube 15% y se suponen 20 empresas. El faltante mixto es '+cash(scenarios[2]['valores']['mixto']['faltante'])+'. Con umbral 64 harían falta 44 adicionales. La alianza redistribuye aportaciones, pero no reduce automáticamente el costo.'),
 ('Lo que no se presenta como cifra conocida', 'No hay presupuesto cotizado de inversión inicial ni operación de orientación. La estimación anual no incorpora construcción, terreno o valoración específica de apoyos especializados. No es presupuesto aprobado ni ahorro real.'),
 ('Fuentes y reproducción', 'Evalúa y opinión presupuestaria; boletines INEGI de INPC, página 1. Registro: data/analisis_cierre/fuentes_verificadas.json. Cálculos: costos_calculados.json y comparacion_enfoques.json. El 75/25 se trasladó de la lámina principal a este respaldo para no presentarlo como dato empírico.')]),
('4. Cada lámina tiene una afirmación defendible',[
 ('1. Contexto del cuidado', '70.7%: mujeres y adolescentes entre quienes cuidaban en su hogar a personas dependientes por discapacidad, CDMX, 2019, edades 12+. Fuente: Evalúa sobre ENUT, p. 77 / PDF 79. No generalizar a todo cuidado ni renuncias.'),
 ('2. Elección territorial', '103,148 habitantes de 0 a 4 años en Iztapalapa, Censo 2020; 21.49% de CDMX. Datos abiertos INEGI agregados sin duplicar totales. No equivalen a demanda ni población actual.'),
 ('3. Información documental', '42 sedes de la compilación local. Ejemplos Apolocalco, La Norma y Yunuén, cotejados con documento institucional 2020, PDF pp. 4–5. Cotejo histórico de nombre, domicilio y horario, no operación actual.'),
 ('4. Herramienta construida', 'Mapa/directorio, comparación y exploración de escenarios existen en el código publicado. Evidencia técnica registrada al 01/12/2026: 77 pruebas Python y 21 Flutter aprobadas; recorridos de navegador. Archivo VALIDACION.json. No son pruebas de comprensión o impacto con participantes.'),
 ('5–6. Fundamento de los enfoques', 'Enfoque público: diferencia de cobertura documentada y organización de información. Empresarial: costo de contratación y apoyo reportados por BMV; evaluación económica condicional. Las cifras de necesidad y antecedentes no prueban eficacia del programa.'),
 ('7. Ciencia de datos', '114 escenarios sintéticos de evaluación centros-v1, incluyendo sensibilidad a radio, horario, cupo y orden, con referencia de máxima asignación. Archivos de data/evaluacion_algoritmo. No son 114 personas ni validación poblacional.'),
 ('8. Resultado de la entrega', 'Aplicaciones publicadas y evidencia preservada al 01/12/2026. Información trazable, propuesta de orientación y escenarios comparables. No se atribuyen familias atendidas, ahorro causado o convenios.'),
 ('Conclusión de defensa', 'Podemos justificar el problema, el diseño y las condiciones financieras. Para demostrar que la intervención funciona en familias o empresas se necesitarían resultados propios de acceso, comprensión o bajas laborales. Las fuentes disponibles no acreditan ese impacto.')])]
OUT.mkdir(parents=True,exist_ok=True)
for name,file in [('Defensa','DejaVuSans.ttf'),('DefensaBold','DejaVuSans-Bold.ttf')]:pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/'+file))
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='DTitle',fontName='DefensaBold',fontSize=18,leading=23,spaceAfter=17,textColor=HexColor('#4C1D95')))
styles.add(ParagraphStyle(name='DHead',fontName='DefensaBold',fontSize=10,leading=13,spaceBefore=6,spaceAfter=4,textColor=HexColor('#4C1D95'),keepWithNext=True))
styles.add(ParagraphStyle(name='DBody',fontName='Defensa',fontSize=9,leading=13,spaceAfter=7))
styles.add(ParagraphStyle(name='DUrl',parent=styles['DBody'],fontSize=7.5,leading=10,wordWrap='CJK'))
story=[];md=['# Defensa de los enfoques y de las cifras','', 'Respaldo de la presentación visual. Corte de evidencia: 01/12/2026. Las propuestas y los resultados técnicos se distinguen de impacto social o empresarial medido.','']
for i,(title,entries) in enumerate(pages):
 if i:story.append(PageBreak())
 story.append(Paragraph(escape(title),styles['DTitle']));md.extend(['## '+title,''])
 for label,body in entries:
  story.append(Paragraph(escape(label),styles['DHead']))
  if body.startswith('https://'):story.append(Paragraph('<link href="'+escape(body,quote=True)+'">'+escape(body)+'</link>',styles['DUrl']))
  else:story.append(Paragraph(escape(body),styles['DBody']))
  md.extend(['### '+label,'',body,''])
SimpleDocTemplate(str(OUT/'DEFENSA_ENFOQUES_Y_CIFRAS.pdf'),pagesize=A4,leftMargin=48,rightMargin=48,topMargin=48,bottomMargin=45,title='Defensa de los enfoques y cifras · Observatorio del cuidado',author='Equipo del Observatorio').build(story)
(OUT/'DEFENSA_ENFOQUES_Y_CIFRAS.md').write_text('\n'.join(md).rstrip()+'\n')
print('Generado respaldo de cuatro secciones: DEFENSA_ENFOQUES_Y_CIFRAS.pdf y .md')
