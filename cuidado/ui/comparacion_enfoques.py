"""Comparación pública con escenarios preparados, compartidos con Flutter."""
import json
from decimal import Decimal

import pandas as pd
import streamlit as st

from cuidado.config import ROOT_DIR


def mostrar_comparacion():
    d = json.loads((ROOT_DIR/'cliente_flutter/assets/data/comparacion_enfoques.json').read_text())
    st.subheader(d['titulo'])
    st.write(d['pregunta'])
    st.info(d['alcance'])
    with st.expander('Datos documentados y supuestos de la comparación'):
        st.write(d['fuente'])
        st.markdown(f"[Consultar fuente original]({d['url_fuente']}#page=146)")
        for k in ('justificacion', 'regla_costos', 'regla_financiamiento', 'precision'):
            st.write(d['supuestos'][k])
        st.write(d['operador'])
    nombre = st.selectbox('Escenario de demostración', [s['nombre'] for s in d['escenarios']],
                          index=1, key='comparacion_escenario')
    s = next(s for s in d['escenarios'] if s['nombre'] == nombre)
    st.caption(s['resumen'])
    a, b = st.columns(2)
    a.metric('Operación anual del mismo servicio', s['cifras']['costo_anual'])
    b.metric('Costo anual por lugar ocupado', s['cifras']['costo_por_ocupado'])
    st.caption('La menor ocupación no reduce automáticamente el gasto anual: se mantiene el servicio y la plantilla teórica.')
    for col, clave, nombre in zip(st.columns(2), ('publico', 'mixto'), ('Enfoque público', 'Alianza público privada')):
        c = s['cifras'][clave]
        with col, st.container(border=True):
            st.subheader(nombre)
            st.write('Aportación pública anual: '+c['aporte_publico'])
            st.write('Aportación empresarial anual: '+c['aporte_empresas'])
            st.write('Financiamiento disponible hipotético: '+c['financiamiento'])
            st.metric('Faltante por financiar', c['faltante'])
            st.write('Excedente teórico: '+c['excedente'])
    st.caption('Aportación anual fija aproximada por empresa: '+s['cifras']['aporte_por_empresa']+'. No hay empresas inscritas ni aportaciones comprometidas.')
    v=s['valores']
    grafica=pd.DataFrame({'Millones de pesos MXN':[float(Decimal(v['costo_anual'])/1_000_000),float(Decimal(v['publico']['financiamiento'])/1_000_000),float(Decimal(v['mixto']['financiamiento'])/1_000_000)]},index=['Costo común','Financiamiento público','Financiamiento de la alianza'])
    st.bar_chart(grafica, horizontal=True)
    st.write(d['conclusion'])
    for decision in d['decisiones']:
        st.write(decision)
    with st.expander('Qué demuestra y qué falta medir'):
        for i in d['indicadores']:
            st.write('**'+i['enfoque']+' — demostrable:** '+i['demostrado'])
            st.write('**Pendiente:** '+i['pendiente'])
        st.warning(d['limites'])
    with st.expander('Recorrido con solicitudes ficticias'):
        st.write(d['busqueda']['resumen'])
        for x in d['busqueda']['ejemplos']:
            st.write(x['solicitud']+': '+x['explicacion'])
        st.write(d['busqueda']['orden'])
        st.caption(d['busqueda']['limite'])
        st.write('Abre Probar búsqueda desde Inicio para ejecutar la herramienta.')
    out=ROOT_DIR/'docs/entrega'
    st.download_button('Descargar ficha de los dos enfoques (PDF)', (out/'DEMOSTRACION_ENFOQUES.pdf').read_bytes(), file_name='DEMOSTRACION_ENFOQUES.pdf', mime='application/pdf')
    st.download_button('Descargar escenarios y cálculos (CSV)', (out/'ESCENARIOS_ENFOQUES.csv').read_bytes(), file_name='ESCENARIOS_ENFOQUES.csv', mime='text/csv')
