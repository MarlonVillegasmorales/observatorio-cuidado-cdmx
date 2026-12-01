from html import escape
import streamlit as st


def datos_clave(items,supuesto=False):
    color='amber' if supuesto else 'teal'
    cards=''.join(f'<div class="dato-clave"><strong>{escape(v)}</strong><b>{escape(t)}</b><small>{escape(n)}</small></div>' for v,t,n in items)
    st.markdown(f'<div class="datos-grupo {color}">{cards}</div>',unsafe_allow_html=True)


def lectura(secciones):
    for s in secciones:
        st.subheader(s['titulo']);st.markdown(s['texto'])
        for fila in s['filas']:
            with st.container(border=True):
                for k,v in fila.items():st.write(f'**{k}:** {v}')
