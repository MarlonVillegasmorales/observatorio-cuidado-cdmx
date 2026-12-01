"""Presentación de escenarios preparados; sin cambiar los cálculos canónicos."""
import json
from decimal import Decimal
from cuidado.config import ROOT_DIR
import pandas as pd
import streamlit as st


def datos_redisenio():
    return json.loads((ROOT_DIR/'cliente_flutter/assets/data/redisenio.json').read_text())


def mostrar_comparacion(solo_publico=False):
    d=datos_redisenio();tipo='publico' if solo_publico else 'mixto'
    st.markdown('<span class="tag-supuesto">Simulación</span>',unsafe_allow_html=True)
    nombre=st.selectbox('Escenario de demostración',[s['nombre'] for s in d['escenarios']],index=1,key='presupuesto_escenario' if solo_publico else 'comparacion_escenario')
    st.caption('Importes en MXN al año · M = millones')
    s=next(s for s in d['escenarios'] if s['nombre']==nombre);v=s['valores'];c=s['cifras'];p=s['presentacion'][tipo]
    from cuidado.ui.presentacion import datos_clave
    datos_clave([(s['costo_legible'],'Operación estimada','Centro tipo · 117 lugares'),(f"${Decimal(v[tipo]['financiamiento'])/1_000_000:,.2f} M/año",'Financiamiento hipotético','Presupuesto fijo'),(p['monto'],p['estado'],'Saldo anual simulado')] if solo_publico else [(s['aporte_legible'],'Aportación por empresa','Monto fijo hipotético'),(str(v['empresas']),'Empresas participantes','Sin empresas inscritas'),(p['monto'],p['estado'],'Saldo anual simulado')],supuesto=True)
    if p['estado']=='Faltante':st.error(p['frase'])
    else:st.info(p['frase'])
    st.caption(s['resumen'])
    etiquetas=['Costo común','Financiamiento público']+([] if solo_publico else ['Financiamiento de la alianza'])
    valores=[float(Decimal(v['costo_anual'])/1_000_000),float(Decimal(v['publico']['financiamiento'])/1_000_000)]+([] if solo_publico else [float(Decimal(v['mixto']['financiamiento'])/1_000_000)])
    st.bar_chart(pd.DataFrame({'Millones de MXN/año':valores},index=etiquetas),horizontal=True)
    st.caption('Barras desde cero, escala común. La colaboración redistribuye quién paga; no demuestra menor costo ni ahorro observado.')
    if not solo_publico:
        with st.expander('¿Qué provoca el faltante y cuántas empresas harían falta?'):
            st.write(s['explicacion_financiera']['gasto'])
            st.write(s['explicacion_financiera']['empresas'])
            st.write(s['explicacion_financiera']['umbral'])
            st.caption(s['explicacion_financiera']['limite'])
    with st.expander('Desglose, fuentes y supuestos'):
        st.write('Operación anual del mismo servicio: '+c['costo_anual'])
        st.write('Costo anual por lugar ocupado: '+c['costo_por_ocupado'])
        st.write('Aportación fija por empresa: '+c['aporte_por_empresa'])
        for enfoque in (['publico'] if solo_publico else ['publico','mixto']):
            st.write('**'+('Enfoque público' if enfoque=='publico' else 'Alianza público privada')+'**')
            for campo,label in [('aporte_publico','Aportación pública'),('aporte_empresas','Empresas'),('financiamiento','Financiamiento'),('faltante','Faltante'),('excedente','Excedente teórico')]:st.write(label+': '+c[enfoque][campo])
        st.write('Costo = referencia × (1 + variación/100). Costo por lugar ocupado = costo / ocupados. Aportación empresarial = aportación fija por empresa × empresas. Faltante = máximo(costo − financiamiento, 0). Excedente = máximo(financiamiento − costo, 0).')
        st.write(d['fuente']);st.markdown(f"[Fuente original]({d['url_fuente']})")
        for k in ('justificacion','regla_costos','regla_financiamiento','precision'):st.write(d['supuestos'][k])
        st.warning(d['limites'])
    st.download_button(f"Descargar escenario {s['nombre']} (CSV)",(ROOT_DIR/'docs/entrega'/s['csv']).read_bytes(),file_name=s['csv'],mime='text/csv',key=('csv_publico_' if solo_publico else 'csv_alianza_')+s['id'],on_click='ignore')


def mostrar_evaluacion():
    b=datos_redisenio()['busqueda']
    with st.expander('Cómo comprobamos las recomendaciones'):
        st.caption('Simulación · evaluación reproducible de 114 casos')
        st.write(b['resumen'])
        for x in b['ejemplos']:st.write(x['solicitud']+': '+x['explicacion'])
        st.write(b['orden']);st.caption(b['limite'])
