"""Completitud documental, distinta de disponibilidad o calidad del servicio."""

def resumir(grupos):
    sedes=[s for g in grupos for s in g['sedes']]
    ids=[s['id'] for s in sedes]
    if len(ids)!=len(set(ids)):
        raise ValueError('No se deben duplicar sedes en el denominador')
    conteos=dict(sedes=len(sedes),con_horario=0,con_capacidad=0,con_vacantes_fechadas=0)
    for s in sedes:
        unidades=s['unidades']
        conteos['con_horario']+=any(u.get('apertura') and u.get('cierre') for u in unidades)
        conteos['con_capacidad']+=any(u.get('capacidad_exacta') is not None and str(u['capacidad_exacta']).strip() != '' for u in unidades)
        conteos['con_vacantes_fechadas']+=any(u.get('vacantes') is not None and u.get('fecha_vacantes') for u in unidades)
    return conteos
