"""Prepara textos compartidos por ambas apps, sin mezclar universos ni periodos."""
import json
from cuidado.config import ROOT_DIR


def preparar():
    data = ROOT_DIR / 'data/analisis_cierre'
    discapacidad = json.loads((data / 'contexto_discapacidad.json').read_text())
    h = json.loads((data / 'hallazgos.json').read_text())['hallazgos']
    a, b, c = [x['cifra'] for x in h]
    textos = [
        ('Cobertura pública reportada', f"Iztapalapa: {a['Iztapalapa_pct']}%; CDMX: {a['CDMX_pct']}%. Niñas y niños de 0 a 2 años, 2023. Evalúa CDMX, página 99 del informe (101 del visor)."),
        ('Población infantil', f"{b['poblacion_0_4_Iztapalapa']:,} niñas y niños de 0 a 4 años en Iztapalapa: {b['participacion_pct']:.2f}% del total de CDMX preparado. INEGI, Censo 2020."),
        ('Información pendiente de confirmar', f"{c['sedes_documentadas']} sedes documentadas de Iztapalapa; {c['con_horario']} con horario y {c['sin_horario']} sin él. Ninguna tiene un número de lugares libres con fecha incorporado. Directorio institucional del proyecto, compilación de distintos años; no es un censo actual."),
    ]
    items = [dict(titulo=t, dato=d, limite=x['limite'], decision=x['decision']) for (t, d), x in zip(textos, h)]
    result = dict(discapacidad=discapacidad, hallazgos=items)
    (ROOT_DIR / 'cliente_flutter/assets/data/contexto_cuidados.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    return result


if __name__ == '__main__':
    preparar()
