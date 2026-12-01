"""Contexto agregado compartido con Flutter; no recoge datos de las visitas."""
import json
import streamlit as st
from cuidado.config import ROOT_DIR


def cargar_contexto():
    return json.loads((ROOT_DIR / 'cliente_flutter/assets/data/contexto_cuidados.json').read_text())


def mostrar_discapacidad():
    d = cargar_contexto()['discapacidad']
    with st.expander(d['titulo']):
        st.write(d['resumen'])
        st.write(d['dato'])
        st.caption(d['fuente'])
        st.markdown(f"[Consultar informe original]({d['url']}#page=79)")
        st.write('**Cómo interpretarlo:** ' + d['limite'])
        st.write('**Qué proponemos:** ' + d['decision'])
        st.info(d['orientacion'])


def mostrar_hallazgos():
    st.subheader('Hallazgos y decisiones')
    for h in cargar_contexto()['hallazgos']:
        with st.expander(h['titulo']):
            st.write(h['dato'])
            st.write('**Límite:** ' + h['limite'])
            st.write('**Decisión propuesta:** ' + h['decision'])
