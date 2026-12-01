import csv
import hashlib
import io
import json
from decimal import Decimal
from pathlib import Path
from streamlit.testing.v1 import AppTest
from cuidado.config import ROOT_DIR


def test_lecturas_integrales_y_csv_conservan_fuentes_y_calculos():
    d=json.loads((ROOT_DIR/'cliente_flutter/assets/data/redisenio.json').read_text())
    for nombre in ('privacidad','programa'):
        assert hashlib.sha256((ROOT_DIR/d[nombre]['fuente']).read_bytes()).hexdigest()==d[nombre]['sha256']
        original=(ROOT_DIR/d[nombre]['fuente']).read_text()
        assert len(d[nombre]['secciones']) == original.count('\n## ')+1
    assert any('Procedimiento académico ARCO' in s['titulo'] for s in d['privacidad']['secciones'])
    for s in d['escenarios']:
        rows=list(csv.DictReader(io.StringIO((ROOT_DIR/'docs/entrega'/s['csv']).read_text())))
        assert len(rows)==2 and {r['escenario'] for r in rows}=={s['id']}
        for row in rows:
            assert Decimal(row['faltante'])==Decimal(s['valores'][row['enfoque']]['faltante'])
            assert Decimal(row['costo_anual'])==Decimal(s['valores']['costo_anual'])
        assert (ROOT_DIR/'cliente_flutter/web/entrega'/s['csv']).read_bytes()==(ROOT_DIR/'docs/entrega'/s['csv']).read_bytes()


def test_proyecto_breve_sin_finanzas_ni_pdf_y_privacidad_regresa():
    app=AppTest.from_file(str(ROOT_DIR/'app_dashboard.py'),default_timeout=90)
    app.query_params['seccion']='proyecto';app.run()
    assert not app.exception and not app.selectbox and not app.get('download_button')
    assert len(app.subheader)==4
    app.button(key='aviso_permanente').click().run()
    assert not app.exception and app.session_state['seccion_activa']=='Privacidad'
    assert any('Procedimiento académico ARCO' in str(e.value) for e in app.subheader)
    app.button(key='volver_privacidad').click().run()
    assert not app.exception and app.session_state['seccion_activa']=='Proyecto'


def test_enfoques_escenarios_y_formulario_se_reubican_sin_perder_calculo():
    app=AppTest.from_file(str(ROOT_DIR/'app_dashboard.py'),default_timeout=90)
    app.query_params['seccion']='alianza';app.run()
    assert not app.exception
    assert not app.select_slider
    for index,frase in [(2,'4.02 millones'),(0,'3.29 millones'),(1,'cubre el costo')]:
        app.selectbox(key='comparacion_escenario').select_index(index).run()
        assert not app.exception
        assert any(frase in str(e.value) for collection in (app.error,app.info) for e in collection)
        assert all('PDF' not in e.label for e in app.get('download_button'))
    app.button(key='alianza_simuladores').click().run()
    assert not app.exception
    previo=' '.join(str(e.value) for e in app.metric)
    app.select_slider(key='alianza_numero_empresas').set_value(20).run()
    assert not app.exception
    assert previo != ' '.join(str(e.value) for e in app.metric)
