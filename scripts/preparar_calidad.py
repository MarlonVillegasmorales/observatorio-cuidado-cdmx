import csv,hashlib,json
from pathlib import Path
from cuidado.config import ROOT_DIR
from cuidado.services.calidad_directorio import resumir


def preparar():
    asset=ROOT_DIR/'cliente_flutter/assets/data/directorio_infantil.json'
    grupos=json.loads(asset.read_text())
    audit=json.loads((ROOT_DIR/'data/auditoria/cotejo_cinco_fichas.json').read_text())
    d=dict(titulo='Calidad de la información',
           alcance='Las cifras miden información incorporada al directorio, no calidad del servicio ni lugares disponibles. Compilación de fuentes de distintos años; no es un censo actual de establecimientos.',
           hash_directorio=hashlib.sha256(asset.read_bytes()).hexdigest(),
           total=resumir(list(grupos.values())),
           territorios={g['nombre']:resumir([g]) for g in grupos.values()},
           auditoria=audit)
    (ROOT_DIR/'cliente_flutter/assets/data/calidad_directorio.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
    texto='# Auditoría documental de cinco fichas\n\n'+audit['metodo']+'\n\n'+audit['alcance']+'\n\nFecha de cotejo: '+audit['fecha_cotejo']+'. Año de los datos cotejados: 2020.\n\nFuente original: '+audit['fuente_url']+'\n\nSHA-256 del PDF: '+audit['sha256_pdf']+'\n\n'
    for f in audit['fichas']:
        texto+=f"## {f['nombre']}\n\nPágina {f['pagina_pdf']} del PDF, fila {f['fila_directorio']}. Nombre en fuente: {f['nombre_en_fuente']}.\n\nDomicilio: {f['domicilio']}. Horario: {f['horario']}."
        if f['horario_extra']:texto+=' Horario adicional: '+f['horario_extra']+'.'
        texto+='\n\nResultado: '+f['resultado']+'. '+f['nota']+'\n\nCapacidad: '+f['nota_capacidad']+' '+f['nota_vacantes']+' Edades, accesibilidad y coordenadas no cotejadas.\n\n'
    texto+='## Limitaciones de la revisión\n\nNo se contactó ni visitó a los centros. No se acredita admisión, elegibilidad, vacantes, capacidad actual ni accesibilidad. No se modificaron nombres ni cifras del directorio. La auditoría registra una variante de acento en Yunuén/Yunúen.\n\n'
    for i in audit['intentos_otros_origenes']:texto+=i['origen']+': '+i['resultado']+'\n\n'
    (ROOT_DIR/'docs/entrega/cierre_final/AUDITORIA_CINCO_FICHAS.md').write_text(texto)
    campos=['id_sede','nombre','nombre_en_fuente','domicilio','horario','horario_extra','periodo_dato','pagina_pdf','fila_directorio','resultado','nota_capacidad','nota_vacantes','fuente_url','sha256_pdf','fecha_cotejo']
    out=ROOT_DIR/'docs/entrega/cierre_final/AUDITORIA_CINCO_FICHAS.csv'
    with out.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=campos,lineterminator="\n");w.writeheader();w.writerows([{k:x[k] if k in x else audit[k] for k in campos} for x in audit['fichas']])
    (ROOT_DIR/'cliente_flutter/web/entrega/AUDITORIA_CINCO_FICHAS.csv').write_bytes(out.read_bytes())
    return d

if __name__=='__main__':preparar()
