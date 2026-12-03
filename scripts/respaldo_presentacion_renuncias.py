"""Genera el respaldo de fuentes y operaciones de las láminas 6–8."""
from decimal import Decimal
from pathlib import Path
from html import escape
import json,csv
from reportlab.platypus import SimpleDocTemplate,Paragraph,Table,TableStyle,Spacer,PageBreak
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


def generar_respaldo(root,out):
    read=lambda p:json.loads((root/p).read_text())
    trace=read(str((out/'TRAZABILIDAD.json').relative_to(root)))
    source=read('data/analisis_cierre/fuentes_verificadas.json')
    annual=Decimal(trace['ejemplo_empresarial']['aportacion_anual_empresa_mxn'])
    reference=Decimal(trace['ejemplo_empresarial']['referencia_bmv_por_contratacion_mxn'])
    rows=trace['sensibilidad_renuncias']
    cash=lambda x:f'${Decimal(str(x)):,.2f}'
    ev=next(x for x in source if x['id']=='evalua_cuidados')
    bmv=next(x for x in source if x['id']=='bmv_2025')
    base=trace['formula_aportacion']
    sections=[('1. Objetivo y origen de la referencia empresarial',[
        ('Objetivo del programa','Explorar apoyos al cuidado que podrían contribuir a prevenir renuncias por responsabilidades de cuidado. La cadena planteada es apoyo → posible renuncia evitada → posible reemplazo no realizado. No se ha medido ese efecto ni cuántas renuncias se deben al cuidado en empresas participantes.'),
        ('Dato publicado: $33,934 por contratación','Grupo BMV, Informe Anual Integrado 2025, página 184. Reporta 127 vacantes cubiertas, 91 contrataciones externas y 36 movimientos internos. Es un costo promedio sectorial de contratación. No es un costo de renuncia, costo total de reemplazo ni una cifra universal para empresas de Iztapalapa.'),
        ('Por qué se usa','Sirve como referencia para valorar únicamente el componente de contratación de un reemplazo que podría evitarse si una persona permanece. El ejemplo supone que la empresa habría realizado ese reemplazo y que la referencia resulta aplicable y completamente evitable. Los costos fijos de contratación podrían no reducirse de esa forma en una empresa real.'),
        ('Fuente original y página','Página 184 del informe y del PDF. '+bmv['url']),
        ('Qué se debe contestar si preguntan por la evidencia','«El costo de contratación sí está publicado. La reducción de renuncias por cuidado es una hipótesis de nuestra propuesta; la gráfica calcula qué ocurriría bajo distintas cantidades supuestas, sin presentarlas como resultados».')]),
        ('2. De dónde sale la aportación por empresa',[
        ('Insumo publicado de operación','Evalúa propone 41 centros en Iztapalapa, con $562.58 millones anuales de operación a precios de 2024, centro tipo de 117 lugares y sin obra. Página 144 del informe / 146 del visor. La opinión presupuestaria corrobora 41 centros y el monto en su página 34. Son propuestas técnicas, no presupuesto aprobado.'),
        ('Paso 1: operación por centro','$562,580,000 ÷ 41 = $13,721,463.41 al año, antes de actualizar precios.'),
        ('Paso 2: actualización con INPC','$13,721,463.414634… × (147.026 ÷ 137.949) = $14,624,331.31 al año. INEGI: octubre 2026 y diciembre 2024, respectivamente, página 1 de sus boletines. Diciembre 2024 es una convención porque Evalúa no precisa mes; se usa índice general.'),
        ('Paso 3: reparto propuesto','Suponemos que las empresas cubren 25% del costo central y que participan 40. Son decisiones exploratorias del equipo, no datos de empresas que hayan aceptado. '+cash(base['costo_operativo_actualizado_por_centro_mxn'])+' × 25% ÷ 40 = '+cash(annual)+' anuales por empresa; ÷ 12 = '+cash(annual/12)+' mensuales.'),
        ('Cómo se presenta en la diapositiva','Se redondea el costo como $14.62 millones, la aportación anual como $91,402 y la mensual como $7,617. Las cuentas usan decimales completos; volver a calcular desde $14.62 millones introduce una diferencia de redondeo.'),
        ('Qué presupuesto representa','Financiamiento operativo de un centro de referencia; no costo del portal, de orientación o de inversión inicial. Construcción, terreno y adecuaciones requieren presupuesto propio. El programa de orientación no tiene aún un presupuesto operativo cotizado.'),
        ('Fuente original',ev['url'])]),
        ('3. Cómo se obtiene el saldo hipotético de la gráfica',[
        ('Fórmula','Saldo = renuncias por cuidado evitadas supuestas × 1 reemplazo no realizado × $33,934 − '+cash(annual)+' de aportación anual. Se mantiene la misma cuota y referencia para aislar el cambio de la cantidad de renuncias evitadas.'),
        ('Ejemplo destacado','Si se evitaran tres renuncias que habrían requerido un reemplazo cada una: 3 × $33,934 = $101,802 de costo de contratación evitable hipotético. $101,802 − '+cash(annual)+' = '+cash(Decimal('101802')-annual)+', que se muestra redondeado como $10,400.'),
        ('Tabla de sensibilidad',None),
        ('Cómo interpretar el gráfico','Las barras son cálculos de escenarios, no observaciones. El cero del eje separa saldos negativos y positivos. Con efecto cero la aportación no se compensa mediante este mecanismo. Los tres casos evitados no son un pronóstico ni una promesa de retención.'),
        ('Distinción con otros cálculos del proyecto','Este ejemplo usa la referencia BMV de $33,934 para contratación. No utiliza los $30,800 sintéticos por baja de ESC_001, que combinan otros componentes. No se suman ambas referencias ni se llama ahorro por persona atendida. El número de familias, lugares y personas empleadas no se equipara.'),
        ('Beneficio propuesto para cada parte','Familias: orientación e información documentada. Sector público: orientación gratuita y exploración de colaboración financiera. Empresa: posible permanencia laboral y comparación de aportación con costos de reemplazo potencialmente evitados. No hay resultados sociales o empresariales observados.')])]
    fontdir=Path('/usr/share/fonts/truetype/dejavu')
    for name,file in [('RBody','DejaVuSans.ttf'),('RBold','DejaVuSans-Bold.ttf')]:pdfmetrics.registerFont(TTFont(name,str(fontdir/file)))
    st=getSampleStyleSheet()
    st.add(ParagraphStyle(name='RTitle',fontName='RBold',fontSize=18,leading=23,spaceAfter=15,textColor=colors.HexColor('#4C1D95')))
    st.add(ParagraphStyle(name='RHead',fontName='RBold',fontSize=10,leading=13,spaceBefore=6,spaceAfter=4,keepWithNext=True,textColor=colors.HexColor('#4C1D95')))
    st.add(ParagraphStyle(name='RText',fontName='RBody',fontSize=9,leading=13,spaceAfter=7,wordWrap='CJK'))
    para=lambda value:Paragraph(escape(str(value)),st['RText'])
    story=[];md=['# Renuncias, costos y trazabilidad de las cifras','', 'Respaldo de las diapositivas 6–8. Corte de fuentes: 01/12/2026.','']
    headers=['Renuncias evitadas\nsupuestas','Costo evitable\nhipotético','Saldo después\nde la aportación']
    table_rows=[[str(r['renuncias_evitadas_supuestas']),cash(r['costo_contratacion_evitable_hipotetico']),cash(r['saldo_neto_hipotetico'])] for r in rows]
    for i,(title,entries) in enumerate(sections):
        if i:story.append(PageBreak())
        story.append(Paragraph(escape(title),st['RTitle']));md+=['## '+title,'']
        for label,value in entries:
            story.append(Paragraph(escape(label),st['RHead']));md+=['### '+label,'']
            if value is not None:
                story.append(para(value));md+=[value,'']
            else:
                t=Table([[para(x.replace('\n',' ')) for x in headers]]+[[para(x) for x in r] for r in table_rows],colWidths=[160,160,160],repeatRows=1)
                t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#EDE9FE')),('LINEBELOW',(0,0),(-1,0),.6,colors.HexColor('#4C1D95')),('LINEBELOW',(0,1),(-1,-1),.25,colors.HexColor('#D9D3E6')),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
                story.extend([t,Spacer(1,10)])
                md+=['| Renuncias evitadas supuestas | Costo evitable hipotético | Saldo neto hipotético |','| --- | --- | --- |']
                md+=['| '+' | '.join(r)+' |' for r in table_rows];md+=['']
    SimpleDocTemplate(str(out/'RESPALDO_RENUNCIAS_Y_COSTOS.pdf'),pagesize=A4,leftMargin=48,rightMargin=48,topMargin=48,bottomMargin=44,title='Renuncias, costos y trazabilidad · Observatorio del cuidado',author='Equipo del Observatorio').build(story)
    (out/'RESPALDO_RENUNCIAS_Y_COSTOS.md').write_text('\n'.join(md).rstrip()+'\n')
    with (out/'ESCENARIOS_RENUNCIAS.csv').open('w',newline='') as handle:
        writer=csv.writer(handle,lineterminator='\n')
        writer.writerow(['renuncias_por_cuidado_evitadas_supuestas','reemplazos_no_realizados_supuestos','referencia_bmv_por_contratacion_mxn','costo_evitable_hipotetico_mxn','aportacion_anual_mxn','saldo_neto_hipotetico_mxn','tipo'])
        for row in rows:writer.writerow([row['renuncias_evitadas_supuestas'],row['reemplazos_no_realizados_supuestos'],str(reference),row['costo_contratacion_evitable_hipotetico'],str(annual),row['saldo_neto_hipotetico'],'Escenario hipotético, no impacto observado'])
