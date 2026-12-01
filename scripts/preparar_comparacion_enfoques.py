"""Genera una sola comparación para ambas apps y una ficha reproducible."""
import csv
import hashlib
import json
from decimal import Decimal

from cuidado.config import ROOT_DIR
from cuidado.services.comparacion_enfoques import cargar_supuestos, comparar, pesos
from scripts.redactar_cierre_claro import tabla


def serializar(value):
    if isinstance(value, Decimal):
        return str(value)
    if isinstance(value, dict):
        return {k: serializar(v) for k, v in value.items()}
    return value


def preparar():
    data = ROOT_DIR / 'data/analisis_cierre'
    supuestos = cargar_supuestos()
    evaluacion = json.loads((ROOT_DIR / 'data/evaluacion_algoritmo/evaluacion.json').read_text())
    base = next(c for c in evaluacion['casos'] if c['metricas']['caso'] == 'base')
    motivos = {'compatible': 'Recibe recomendación: cumple las reglas y queda capacidad.',
               'sin_compatibilidad_horaria': 'Sin recomendación: el horario no coincide.',
               'sin_cupo': 'Sin recomendación: no queda capacidad compatible.'}
    ejemplos = []
    for motivo, explicacion in motivos.items():
        caso = next(r for r in base['resultados'] if r['motivo'] == motivo)
        ejemplos.append(dict(solicitud=caso['solicitud_id'], explicacion=explicacion))
    escenarios = []
    for s in supuestos['escenarios']:
        r = comparar(s['ocupados'], s['empresas'], s['variacion_pct'])
        cifras = dict(costo_anual=pesos(r['costo_anual']),
                      costo_por_ocupado=pesos(r['costo_por_ocupado']),
                      aporte_por_empresa=pesos(r['aporte_por_empresa']))
        for enfoque in ('publico', 'mixto'):
            cifras[enfoque] = {k: pesos(v) for k, v in r[enfoque].items()}
        escenarios.append(dict(id=s['id'], nombre=s['nombre'], valores=serializar(r), cifras=cifras,
                               resumen=f"{r['ocupados']} de {r['capacidad']} lugares ocupados ({r['ocupacion_pct']:.1f}%). "
                                       f"{r['empresas']} empresas hipotéticas. Variación del gasto: {r['variacion_pct']:+}%."))
    fuente = json.loads((data / 'fuentes_verificadas.json').read_text())[0]
    d = dict(titulo='Demostración de los dos enfoques',
             pregunta='¿Cómo se financiaría el mismo servicio infantil si cambia la ocupación, el gasto o la participación empresarial?',
             alcance='Todos los escenarios son simulados. Se compara el financiamiento de un mismo centro tipo, con la misma capacidad y servicio. No son familias atendidas, centros disponibles ni presupuestos aprobados.',
             operador='La asociación privada hipotética orientaría a las familias. Quién opera la orientación y quién financia un centro son decisiones distintas. No se demuestra una ventaja de operación privada sobre pública.',
             supuestos=supuestos, escenarios=escenarios,
             fuente='Evalúa CDMX: propuesta de 41 centros, 562.58 millones de pesos de operación anual a precios de 2024 y centro tipo de 117 lugares. Página 144 del informe (146 del visor). Se actualiza con INPC de INEGI: diciembre 2024 = 137.949; octubre 2026 = 147.026. Tomar diciembre como base es una convención del ejercicio.',
             url_fuente=fuente['url'],
             conclusion='La colaboración redistribuye quién paga; no reduce por sí misma el costo del servicio. Si se retiran empresas o aumentan los gastos, aparece una necesidad adicional de financiamiento. Un excedente es un saldo del escenario, no ahorro observado ni autorización para gastarlo.',
             limites='No incluye construcción, terreno, remodelación ni una valoración de adaptaciones o atención especializada. No estima demanda, tiempo liberado, empleos retenidos, recaudación adicional o beneficios causales. Los cambios simultáneos de los tres perfiles no permiten atribuir un resultado a un solo factor.',
             decisiones=[
                 'Enfoque público: estudiar cobertura territorial y revisar suficiencia y continuidad del presupuesto antes de abrir lugares.',
                 'Alianza: confirmar aportaciones y prever retiros de empresas antes de comprometer atención; la aportación no debe definir por sí misma quién tiene acceso.',
                 'En ambos: confirmar edades, horarios, accesibilidad y apoyos con cada centro. No pedir diagnósticos en esta demostración.'
             ],
             busqueda=dict(resumen=f"En el caso sintético inicial, {base['metricas']['recomendadas']} de {base['metricas']['solicitudes']} solicitudes reciben recomendación con {base['metricas']['cupos_iniciales']} lugares ficticios.",
                           ejemplos=ejemplos,
                           orden=f"Al cambiar el orden de entrada, cambió el conjunto elegido en {evaluacion['permutaciones']['ordenes_con_distintos_ganadores']} de 100 pruebas; se mantuvieron cinco recomendaciones. Esto exige discutir prioridades antes de una operación real.",
                           limite='Este ejercicio usa cinco lugares ficticios. No es una simulación de demanda del centro financiero de 117 lugares ni se utiliza para estimar su ocupación.'),
             indicadores=[
                 {'enfoque':'Público', 'demostrado':'Comparación territorial, costo de referencia y sensibilidad del presupuesto.', 'pendiente':'Acceso efectivo, continuidad del servicio y tiempo liberado; requieren piloto y seguimiento.'},
                 {'enfoque':'Empresarial', 'demostrado':'Aportación necesaria y exposición al retiro de participantes.', 'pendiente':'Disposición a pagar, permanencia de empresas y ahorro laboral; requieren evidencia propia.'}
             ],
             sha256_insumos={str(p.relative_to(ROOT_DIR)): hashlib.sha256(p.read_bytes()).hexdigest() for p in [data/'supuestos_comparacion.json', data/'insumos_costos.json', ROOT_DIR/'data/evaluacion_algoritmo/evaluacion.json']})
    destino = ROOT_DIR / 'cliente_flutter/assets/data/comparacion_enfoques.json'
    destino.write_text(json.dumps(d, ensure_ascii=False, indent=2)+'\n')
    out = ROOT_DIR / 'docs/entrega'
    texto = '# Demostración de los enfoques público y empresarial\n\n'+d['pregunta']+'\n\n'+d['alcance']+'\n\n'+d['operador']+'\n\n## Datos y supuestos\n\n'+d['fuente']+'\n'+d['url_fuente']+'\n\n'
    texto += '\n\n'.join(supuestos[k] for k in ('justificacion','regla_costos','regla_financiamiento','precision'))+'\n\n'
    for s in escenarios:
        c=s['cifras']
        texto += f"## Escenario {s['nombre'].lower()}\n\n{s['resumen']}\n\nOperación anual: {c['costo_anual']}. Costo anual por lugar ocupado: {c['costo_por_ocupado']}. Aportación fija aproximada por empresa: {c['aporte_por_empresa']}.\n\n"
        texto += f"Empresas mínimas para cubrir el costo con el aporte unitario y presupuesto público fijos: {s['valores']['empresas_equilibrio']}. Empresas adicionales frente a este perfil: {s['valores']['empresas_adicionales']}. Es un umbral contable, no evidencia de participación.\n\n"
        texto += tabla(['Concepto anual','Público','Alianza público privada'],[(label,c['publico'][key],c['mixto'][key]) for key,label in [('aporte_publico','Aportación pública'),('aporte_empresas','Aportación empresarial'),('financiamiento','Financiamiento disponible hipotético'),('faltante','Faltante por financiar'),('excedente','Excedente teórico')]])+'\n'
    texto += '## Interpretación y decisiones\n\n'+d['conclusion']+'\n\n'+d['limites']+'\n\n'+'\n\n'.join(d['decisiones'])+'\n\n'
    texto += tabla(['Enfoque','Qué demuestra el ejercicio','Qué falta medir'],[(x['enfoque'],x['demostrado'],x['pendiente']) for x in d['indicadores']])
    texto += '\n## Recorrido con solicitudes ficticias\n\n'+d['busqueda']['resumen']+'\n\n'
    texto += '\n\n'.join(x['solicitud']+': '+x['explicacion'] for x in ejemplos)+'\n\n'+d['busqueda']['orden']+'\n\n'+d['busqueda']['limite']+'\n\n'
    texto += '## Guion de exposición\n\n1. Abrir Alianza y seleccionar Central: explicar fuente, costo común y reparto.\n2. Cambiar a Adverso: señalar los faltantes y la menor ocupación.\n3. Cambiar a Favorable: explicar que el excedente no es ahorro observado.\n4. Mostrar las solicitudes ficticias y abrir Probar búsqueda para ejecutar la herramienta.\n5. Cerrar con qué está demostrado y qué requiere un piloto.\n'
    (out/'DEMOSTRACION_ENFOQUES.md').write_text(texto)
    with (out/'ESCENARIOS_ENFOQUES.csv').open('w', newline='') as f:
        campos=['escenario','enfoque','capacidad','ocupados','ocupacion_pct','empresas','variacion_pct','costo_anual','costo_por_ocupado','aporte_por_empresa','empresas_equilibrio','empresas_adicionales','diferencia_gasto','diferencia_aporte_empresas','aporte_publico','aporte_empresas','financiamiento','faltante','excedente']
        w=csv.DictWriter(f,fieldnames=campos,lineterminator="\n");w.writeheader()
        for s in escenarios:
            v=s['valores']
            for enfoque in ('publico','mixto'):
                comunes={k:v[k] for k in campos if k in v and k not in ('publico','mixto')}
                w.writerow(dict(escenario=s['id'], enfoque=enfoque, **comunes, **v[enfoque]))
    web = ROOT_DIR/'cliente_flutter/web/entrega/ESCENARIOS_ENFOQUES.csv'
    web.write_bytes((out/'ESCENARIOS_ENFOQUES.csv').read_bytes())
    return d


if __name__ == '__main__':
    preparar()
