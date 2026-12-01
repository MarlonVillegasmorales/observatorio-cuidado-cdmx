"""Regenera PDFs desde Markdown: python scripts/generar_documentos_privacidad.py.

Requiere reportlab (herramienta documental, no dependencia de la aplicación).
Conserva originales y no altera datos ni funciones de la aplicación.
"""
from pathlib import Path
import json
from xml.sax.saxutils import escape
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, LongTable, TableStyle

ROOT = Path(__file__).resolve().parents[1]
FONT_DIR = Path('/usr/share/fonts/truetype/dejavu')


def generar():
    assets = ROOT / 'cliente_flutter/assets/privacidad'
    metadata = json.loads((assets / 'aviso.json').read_text(encoding='utf8'))
    (assets / f"aviso-v{metadata['version']}.json").write_bytes((assets / 'aviso.json').read_bytes())
    pdfmetrics.registerFont(TTFont('Cuidado', str(FONT_DIR / 'DejaVuSans.ttf')))
    pdfmetrics.registerFont(TTFont('CuidadoBold', str(FONT_DIR / 'DejaVuSans-Bold.ttf')))
    styles = getSampleStyleSheet()
    for name in ['Normal', 'Title', 'Heading1', 'Heading2', 'Heading3']:
        styles[name].fontName = 'CuidadoBold' if name != 'Normal' else 'Cuidado'
        styles[name].textColor = colors.HexColor('#172033')
    styles['Normal'].fontSize = 9
    styles['Normal'].leading = 13
    styles['Normal'].spaceAfter = 7
    styles.add(ParagraphStyle('Celda', parent=styles['Normal'], fontSize=7, leading=10,
                              spaceAfter=0, alignment=TA_LEFT, splitLongWords=True))
    out_dir = ROOT / 'cliente_flutter/assets/privacidad'
    for kind in ['aviso', 'informe']:
        source = ROOT / f'docs/privacidad/{kind}-v1.1.md'
        story = []
        lines = source.read_text(encoding='utf8').splitlines()
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            if not line:
                i += 1
                continue
            if line.startswith('|'):
                rows = []
                while i < len(lines) and lines[i].strip().startswith('|'):
                    cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                    if not all(re.fullmatch(r'[-: ]+', c) for c in cells):
                        rows.append([Paragraph(escape(c), styles['Celda']) for c in cells])
                    i += 1
                table = LongTable(rows, colWidths=[(A4[0]-80)/len(rows[0])]*len(rows[0]), repeatRows=1)
                table.setStyle(TableStyle([
                    ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#EDE9FE')),
                    ('GRID',(0,0),(-1,-1),0.3,colors.HexColor('#D9D3E6')),
                    ('VALIGN',(0,0),(-1,-1),'TOP'),
                    ('LEFTPADDING',(0,0),(-1,-1),6), ('RIGHTPADDING',(0,0),(-1,-1),6),
                    ('TOPPADDING',(0,0),(-1,-1),6), ('BOTTOMPADDING',(0,0),(-1,-1),6),
                ]))
                story.extend([table, Spacer(1,10)])
                continue
            level = len(line)-len(line.lstrip('#'))
            style = styles[{1:'Title',2:'Heading2',3:'Heading3'}.get(level,'Normal')]
            content = line.lstrip('#').strip() if level else line
            content = escape(content)
            content = re.sub(r'https://[^\s]+', lambda m: '<link href="'+m.group()+'" color="#4C1D95">'+m.group()+'</link>', content)
            story.append(Paragraph(content,style))
            i += 1
        def footer(canvas, document):
            canvas.setFont('Cuidado',7)
            canvas.drawString(40,24,'Observatorio del Cuidado CDMX · Revisión académica 1.1 · 30/11/2026')
            canvas.drawRightString(A4[0]-40,24,str(document.page))
        SimpleDocTemplate(str(out_dir/f'{kind}.pdf'),pagesize=A4, leftMargin=40,rightMargin=40,
                          topMargin=40,bottomMargin=42,title=f'{kind.capitalize()} de privacidad · versión 1.1',
                          author='Equipo Observatorio del Cuidado CDMX', invariant=True).build(story,onFirstPage=footer,onLaterPages=footer)
        print(out_dir/f'{kind}.pdf')
        (out_dir / f"{kind}-v{metadata['version']}.pdf").write_bytes((out_dir / f'{kind}.pdf').read_bytes())


if __name__ == '__main__':
    generar()
