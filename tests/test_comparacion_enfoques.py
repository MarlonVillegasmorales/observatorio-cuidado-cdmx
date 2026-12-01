import csv
import json
from decimal import Decimal

import pytest
from streamlit.testing.v1 import AppTest

from cuidado.config import ROOT_DIR
from cuidado.services.comparacion_enfoques import comparar


def test_balance_independiente_con_costo_conocido():
    # De 1,000 a 1,200; la alianza conserva 750 + 20*6.25.
    x = comparar(5, 20, 20, costo_base=1000, capacidad=10)
    assert x['costo_anual'] == 1200
    assert x['costo_por_ocupado'] == 240
    assert x['publico']['faltante'] == 200
    assert x['mixto']['financiamiento'] == 875
    assert x['mixto']['faltante'] == 325
    assert x['publico']['excedente'] == x['mixto']['excedente'] == 0


def test_ocupacion_y_retiro_de_empresas_sin_reducir_gasto_ni_aporte_publico():
    central = comparar(10, 40, 0, costo_base=1000, capacidad=10)
    menos = comparar(5, 20, 0, costo_base=1000, capacidad=10)
    assert central['costo_anual'] == menos['costo_anual']
    assert menos['costo_por_ocupado'] == 2 * central['costo_por_ocupado']
    assert central['mixto']['aporte_publico'] == menos['mixto']['aporte_publico'] == 750
    assert menos['mixto']['faltante'] == 125
    sin = comparar(0, 0, 0, costo_base=1000, capacidad=10)
    assert sin['costo_por_ocupado'] is None
    assert sin['mixto']['faltante'] == 250


@pytest.mark.parametrize('ocupados,empresas,variacion', [(-1,40,0),(118,40,0),(3.5,40,0),(99,-1,0),(99,2.5,0),(99,40,-100),(99,40,'NaN'),(99,'Infinity',0)])
def test_rechaza_escenarios_imposibles(ocupados, empresas, variacion):
    with pytest.raises(ValueError):
        comparar(ocupados, empresas, variacion)


def test_artefactos_compartidos_y_ejemplos_tienen_procedencia():
    from scripts.preparar_comparacion_enfoques import preparar
    asset = ROOT_DIR/'cliente_flutter/assets/data/comparacion_enfoques.json'
    previo = asset.read_bytes()
    datos = preparar()
    assert previo == asset.read_bytes()
    assert [s['id'] for s in datos['escenarios']] == ['favorable','central','adverso']
    for s in datos['escenarios']:
        for e in ('publico', 'mixto'):
            v = s['valores']; b = v[e]
            assert Decimal(b['faltante']) == max(Decimal(v['costo_anual'])-Decimal(b['financiamiento']), 0)
            assert not (Decimal(b['faltante']) > 0 and Decimal(b['excedente']) > 0)
    filas = list(csv.DictReader((ROOT_DIR/'docs/entrega/ESCENARIOS_ENFOQUES.csv').open()))
    assert len(filas) == 6
    assert {f['enfoque'] for f in filas} == {'publico','mixto'}
    assert (ROOT_DIR/'docs/entrega/DEMOSTRACION_ENFOQUES.pdf').read_bytes() == (ROOT_DIR/'cliente_flutter/web/entrega/DEMOSTRACION_ENFOQUES.pdf').read_bytes()
    evaluacion=json.loads((ROOT_DIR/'data/evaluacion_algoritmo/evaluacion.json').read_text())
    ids={r['solicitud_id'] for r in evaluacion['casos'][0]['resultados']}
    assert all(e['solicitud'] in ids for e in datos['busqueda']['ejemplos'])


def test_app_cambia_escenario_y_ofrece_ficha():
    app = AppTest.from_file(str(ROOT_DIR/'app_dashboard.py'), default_timeout=90)
    app.query_params['seccion'] = 'alianza'
    app.run()
    assert not app.exception
    assert any('$14,624,331.31 MXN' in str(m.value) for m in app.markdown)
    app.selectbox(key='comparacion_escenario').select_index(2).run()
    assert not app.exception
    assert any('$16,817,981.01 MXN' in str(m.value) for m in app.markdown)
    assert any('$4,021,691.11 MXN' in str(m.value) for m in app.markdown)
    assert {b.label for b in app.get('download_button')} == {'Descargar escenario Adverso (CSV)'}
