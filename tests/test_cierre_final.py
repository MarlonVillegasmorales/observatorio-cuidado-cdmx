import csv,json
from decimal import Decimal
from pathlib import Path
import pytest
from streamlit.testing.v1 import AppTest
from cuidado.config import ROOT_DIR
from cuidado.services.simulador_b2b_b2g import cargar_escenarios,simular_b2b
from cuidado.services.comparacion_enfoques import comparar
from cuidado.services.calidad_directorio import resumir


def parametros(**cambios):
    r=cargar_escenarios().iloc[0].to_dict();r.update(cambios);return r


def test_equilibrio_empresarial_con_caso_aritmetico_y_efecto_cero():
    # Dos bajas * 30,800 por baja * 20% = 12,320. Menos 10,000 = 2,320.
    r=simular_b2b(parametros(costo_intervencion=10000,reduccion_rotacion_pct=20))
    assert r['costo_por_baja']==30800
    assert r['ahorro_bruto']==12320 and r['beneficio_neto']==2320
    assert r['reduccion_equilibrio_pct']==pytest.approx(100*10000/61600)
    assert r['equilibrio_alcanzable'] is True
    cero=simular_b2b(parametros(costo_intervencion=10000,reduccion_rotacion_pct=0))
    assert cero['ahorro_bruto']==0 and cero['beneficio_neto']==-10000
    inviable=simular_b2b(parametros(costo_intervencion=100000))
    assert inviable['reduccion_equilibrio_pct']>100 and inviable['equilibrio_alcanzable'] is False


def test_costo_desconocido_cero_y_ausencia_de_bajas_son_distintos():
    desconocido=simular_b2b(parametros(costo_intervencion=None))
    assert desconocido['beneficio_neto'] is None and desconocido['equilibrio_alcanzable'] is None
    conocido=simular_b2b(parametros(costo_intervencion=0,bajas_anuales=0))
    assert conocido['reduccion_equilibrio_pct']==0 and conocido['equilibrio_alcanzable'] is True
    sin_bajas=simular_b2b(parametros(costo_intervencion=100,bajas_anuales=0))
    assert sin_bajas['reduccion_equilibrio_pct'] is None and sin_bajas['equilibrio_alcanzable'] is False
    with pytest.raises(ValueError):simular_b2b(parametros(costo_intervencion=-1))


@pytest.mark.parametrize('variacion,empresas,umbral,extra',[(-10,60,24,0),(0,40,40,0),(15,20,64,44)])
def test_umbral_de_empresas_y_descomposicion(variacion,empresas,umbral,extra):
    r=comparar(99,empresas,variacion,costo_base=1000)
    assert r['empresas_equilibrio']==umbral and r['empresas_adicionales']==extra
    assert r['diferencia_gasto']+r['diferencia_aporte_empresas']==r['costo_anual']-r['mixto']['financiamiento']
    # Una empresa por debajo del umbral no cubre el costo; en el umbral sí.
    debajo=comparar(99,umbral-1,variacion,costo_base=1000)
    justo=comparar(99,umbral,variacion,costo_base=1000)
    assert debajo['mixto']['faltante']>0 and justo['mixto']['faltante']==0


def test_calidad_no_convierte_vacante_desconocida_en_cero_plazas():
    grupos=[{'sedes':[{'id':'a','unidades':[{'capacidad_exacta':0,'vacantes':0,'fecha_vacantes':'2026-12-01'}]},{'id':'b','unidades':[{'capacidad_exacta':'','apertura':'08:00'}]}]}]
    assert resumir(grupos)=={'sedes':2,'con_horario':0,'con_capacidad':1,'con_vacantes_fechadas':1}
    with pytest.raises(ValueError):resumir(grupos+grupos)


def test_cotejo_y_calidad_separan_revision_y_actualidad():
    d=json.loads((ROOT_DIR/'cliente_flutter/assets/data/calidad_directorio.json').read_text())
    assert d['total']['sedes']==356 and d['total']['con_vacantes_fechadas']==0
    assert d['territorios']['Iztapalapa']['con_horario']==37
    audit=d['auditoria'];assert len(audit['fichas'])==5
    assert {f['periodo_dato'] for f in audit['fichas']}=={2020}
    assert all(not f['capacidad_cotejada'] and not f['vacantes_cotejadas'] for f in audit['fichas'])
    assert any('ortográfica' in f['resultado'] for f in audit['fichas'])
    assert len(list(csv.DictReader((ROOT_DIR/'docs/entrega/cierre_final/AUDITORIA_CINCO_FICHAS.csv').open())))==5


def test_ui_costo_opcional_equilibrio_y_alerta_inviable():
    a=AppTest.from_file(str(ROOT_DIR/'app_dashboard.py'),default_timeout=90)
    a.query_params['seccion']='simuladores';a.run();assert not a.exception
    a.checkbox(key='b2b_tengo_costo').check().run()
    a.number_input(key='b2b_costo_intervencion').set_value(10000).run()
    # The first scenario has two yearly exits and 30,800 cost per exit.
    reduccion=next(e for e in a.number_input if e.label=='Reducción de rotación (%)')
    reduccion.set_value(20).run()
    a.button(key='calcular_simulador').click().run();assert not a.exception
    assert any(m.value=='$2,320.00 MXN' for m in a.metric)
    assert any(m.value=='16.23%' for m in a.metric)
    a.number_input(key='b2b_costo_intervencion').set_value(100000).run()
    a.button(key='calcular_simulador').click().run();assert not a.exception
    assert any('supera el 100%' in str(e.value) for e in a.warning)
