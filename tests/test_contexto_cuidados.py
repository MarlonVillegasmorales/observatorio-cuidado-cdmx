import json
from cuidado.config import ROOT_DIR
from scripts.preparar_contexto_cuidados import preparar


def test_contexto_concilia_con_totales_publicados_y_conserva_alcance():
    fuente = json.loads((ROOT_DIR / 'data/analisis_cierre/contexto_discapacidad.json').read_text())
    assert fuente['mujeres'] + fuente['hombres'] == fuente['total']
    assert round(100 * fuente['mujeres'] / fuente['total'], 1) == fuente['porcentaje_mujeres']
    assert (fuente['territorio'], fuente['anio'], fuente['edad_minima_cuidadoras']) == ('Ciudad de México', 2019, 12)
    original = json.loads((ROOT_DIR / 'data/analisis_cierre/fuentes_verificadas.json').read_text())[0]
    assert fuente['sha256_pdf'] == original['sha256_pdf']
    assert 'no cuenta personas con discapacidad' in fuente['limite']


def test_apps_comparten_contexto_generado_sin_mezclar_tres_hallazgos():
    archivo = ROOT_DIR / 'cliente_flutter/assets/data/contexto_cuidados.json'
    previo = archivo.read_bytes()
    datos = preparar()
    assert archivo.read_bytes() == previo
    assert len(datos['hallazgos']) == 3
    assert all(h['dato'] and h['limite'] and h['decision'] for h in datos['hallazgos'])
