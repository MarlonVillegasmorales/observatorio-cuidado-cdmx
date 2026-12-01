"""Prepara lecturas internas y CSV por perfil; conserva los cálculos originales."""
import csv
import hashlib
import io
import json
from decimal import Decimal
from pathlib import Path
from cuidado.config import ROOT_DIR


def secciones(texto):
    salida=[]
    for parte in texto.split('\n## '):
        lineas=parte.strip().splitlines()
        if not lineas: continue
        titulo=lineas[0].lstrip('# ').strip()
        cuerpo='\n'.join(lineas[1:]).strip()
        tabla=[line.strip().strip('|').split('|') for line in cuerpo.splitlines() if line.startswith('|') and '---' not in line]
        filas=[]
        if tabla:
            encabezados=[x.strip() for x in tabla[0]]
            filas=[dict(zip(encabezados,[x.strip() for x in fila])) for fila in tabla[1:]]
        salida.append(dict(titulo=titulo,texto='\n'.join(line for line in cuerpo.splitlines() if not line.startswith('|')),filas=filas))
    return salida


def preparar():
    assets=ROOT_DIR/'cliente_flutter/assets'
    comparacion=json.loads((assets/'data/comparacion_enfoques.json').read_text())
    filas=list(csv.DictReader((ROOT_DIR/'docs/entrega/ESCENARIOS_ENFOQUES.csv').open()))
    for s in comparacion['escenarios']:
        v=s['valores'];presentacion={}
        for tipo in ('publico','mixto'):
            balance=v[tipo];falta=Decimal(balance['faltante']);extra=Decimal(balance['excedente'])
            if falta>0: frase=f'Faltan aproximadamente ${falta/1_000_000:,.2f} millones al año bajo estos supuestos'
            elif extra>0: frase=f'Quedan aproximadamente ${extra/1_000_000:,.2f} millones al año en este escenario'
            else: frase='El financiamiento cubre el costo estimado bajo estos supuestos'
            presentacion[tipo]=dict(frase=frase,estado='Faltante' if falta>0 else 'Excedente teórico' if extra>0 else 'Balance',monto=f'${max(falta,extra)/1_000_000:,.2f} M/año')
        s['presentacion']=presentacion
        v=s['valores'];gasto=Decimal(v['diferencia_gasto']);empresas=Decimal(v['diferencia_aporte_empresas'])
        s['explicacion_financiera']={
            'gasto':f"{'Aumento' if gasto>=0 else 'Disminución'} del gasto frente al caso central: ${abs(gasto)/1_000_000:,.2f} millones/año.",
            'empresas':f"{'Menor' if empresas>=0 else 'Mayor'} aportación empresarial frente a 40 empresas: ${abs(empresas)/1_000_000:,.2f} millones/año.",
            'umbral':f"Se necesitan al menos {v['empresas_equilibrio']} empresas con la aportación fija para cubrir el costo; este perfil considera {v['empresas']}. Faltan {v['empresas_adicionales']} para alcanzar ese umbral.",
            'limite':'Es una descomposición aritmética con el mismo presupuesto público del caso central; no mide efectos causales ni demuestra voluntad de aportar. La ocupación cambia el costo por lugar ocupado, no el gasto fijo del servicio en este modelo.'
        }
        s['costo_legible']=f"${Decimal(v['costo_anual'])/1_000_000:,.2f} M/año"
        s['aporte_legible']=f"${Decimal(v['aporte_por_empresa']):,.0f}/año"
        buffer=io.StringIO(newline='');w=csv.DictWriter(buffer,fieldnames=list(filas[0]),lineterminator="\n");w.writeheader();w.writerows([f for f in filas if f['escenario']==s['id']])
        nombre=f"ESCENARIO_{s['id'].upper()}.csv"
        for directorio in (ROOT_DIR/'cliente_flutter/web/entrega',ROOT_DIR/'docs/entrega'):
            (directorio/nombre).write_bytes(buffer.getvalue().encode('utf-8'))
        s['csv']=nombre
    for k,path in [('privacidad','docs/privacidad/aviso-v1.1.md'),('programa','docs/entrega/FICHA_PROGRAMA_SOCIAL.md')]:
        p=ROOT_DIR/path;comparacion[k]=dict(secciones=secciones(p.read_text()),fuente=path,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    (assets/'data/redisenio.json').write_text(json.dumps(comparacion,ensure_ascii=False,indent=2)+'\n')
    return comparacion

if __name__=='__main__':preparar()
