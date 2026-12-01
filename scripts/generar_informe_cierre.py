"""Renderiza el cierre académico: python scripts/generar_informe_cierre.py.

Herramienta documental: ReportLab 4.4.9 y fuentes DejaVu; no cambia el runtime.
Primero reconstruir datos/documentos con python -m scripts.construir_cierre_academico.
"""
from pathlib import Path
import re
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, LongTable, Spacer, TableStyle, Image, KeepTogether

ROOT = Path(__file__).resolve().parents[1]


def texto(value):
    value=escape(value)
    value=re.sub(r'`([^`]+)`',r'\1',value)
    value=re.sub(r'\*\*([^*]+)\*\*',r'<b>\1</b>',value)
    def enlace(match):
        raw=match.group();url=raw.rstrip('.,;')
        return f'<link href="{url}" color="#4C1D95">{url}</link>'+raw[len(url):]
    return re.sub(r'https://[^\s]+',enlace,value)


def generar(nombre='CIERRE_ACADEMICO'):
    fonts=Path('/usr/share/fonts/truetype/dejavu')
    pdfmetrics.registerFont(TTFont('Cierre',str(fonts/'DejaVuSans.ttf')))
    pdfmetrics.registerFont(TTFont('CierreBold',str(fonts/'DejaVuSans-Bold.ttf')))
    pdfmetrics.registerFontFamily('Cierre',normal='Cierre',bold='CierreBold',italic='Cierre',boldItalic='CierreBold')
    styles=getSampleStyleSheet()
    for name in ['Normal','Title','Heading1','Heading2','Heading3']:
        styles[name].fontName='Cierre' if name=='Normal' else 'CierreBold'
        styles[name].textColor=colors.HexColor('#172033')
    for name in ['Heading1','Heading2','Heading3']:
        styles[name].keepWithNext=True
    publico=nombre!='ANEXO_TECNICO'
    styles['Normal'].fontSize=10.5 if publico else 9
    styles['Normal'].leading=15.2 if publico else 13
    styles['Normal'].spaceAfter=8 if publico else 7
    styles.add(ParagraphStyle('Celda',parent=styles['Normal'],fontSize=8 if publico else 7,leading=11.5 if publico else 10,spaceAfter=0,splitLongWords=True))
    styles.add(ParagraphStyle('CeldaCompacta',parent=styles['Celda'],fontSize=6.5,leading=9))
    lines=(ROOT/f'docs/entrega/{nombre}.md').read_text(encoding='utf8').splitlines()
    story=[];i=0
    while i<len(lines):
        line=lines[i].strip()
        if not line:
            i+=1;continue
        if line.startswith('!['):
            match=re.fullmatch(r'!\[.*\]\(([^)]+)\)',line)
            if match:
                picture=Image(str(ROOT/'docs/entrega'/match.group(1)))
                ratio=(A4[0]-80)/picture.imageWidth
                picture.drawWidth=A4[0]-80;picture.drawHeight=picture.imageHeight*ratio
                story.extend([picture,Spacer(1,8)]);i+=1;continue
        if line.startswith('|'):
            raw=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[-: ]+',c) for c in cells):raw.append(cells)
                i+=1
            cell_style=styles['CeldaCompacta'] if len(raw[0])>5 else styles['Celda']
            rows=[[Paragraph(texto(c),cell_style) for c in row] for row in raw]
            width=(A4[0]-80)/len(rows[0])
            table=LongTable(rows,colWidths=[width]*len(rows[0]),repeatRows=1)
            table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#EDE9FE')),
                                      ('GRID',(0,0),(-1,-1),.3,colors.HexColor('#D9D3E6')),
                                      ('VALIGN',(0,0),(-1,-1),'TOP'),
                                      ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
            story.extend([KeepTogether([table]) if nombre=='DEMOSTRACION_ENFOQUES' else table,Spacer(1,10)]);continue
        level=len(line)-len(line.lstrip('#'))
        style=styles[{1:'Heading1',2:'Heading2',3:'Heading3'}.get(level,'Normal')]
        story.append(Paragraph(texto(line.lstrip('#').strip() if level else line),style));i+=1
    def footer(canvas,doc):
        canvas.setFont('Cierre',7)
        canvas.drawString(40,24,'Observatorio del Cuidado CDMX · Cierre académico · Prototipo 2026-2')
        canvas.drawRightString(A4[0]-40,24,str(doc.page))
    output=ROOT/f'docs/entrega/{nombre}.pdf'
    SimpleDocTemplate(str(output),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=40,bottomMargin=42,
                      title={'ANEXO_TECNICO':'Anexo técnico del cierre académico','DEMOSTRACION_ENFOQUES':'Demostración de los enfoques público y empresarial'}.get(nombre,'Cierre académico: explicación del proyecto y sus resultados'),
                      author='Equipo Observatorio de la Economía del Cuidado CDMX',invariant=True).build(story,onFirstPage=footer,onLaterPages=footer)
    print(output)
    web = ROOT/f'cliente_flutter/web/entrega/{nombre}.pdf'
    web.parent.mkdir(parents=True,exist_ok=True)
    web.write_bytes(output.read_bytes())


if __name__=='__main__':
    generar()
    generar('ANEXO_TECNICO')
    generar('DEMOSTRACION_ENFOQUES')
