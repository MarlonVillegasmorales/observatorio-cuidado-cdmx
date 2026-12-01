import json
import streamlit as st
from cuidado.config import ROOT_DIR


def mostrar_calidad(territorio=None):
    d=json.loads((ROOT_DIR/'cliente_flutter/assets/data/calidad_directorio.json').read_text())
    c=d['total'] if territorio is None else d['territorios'][territorio]
    with st.expander('Calidad de la información'):
        st.caption('Dato documental · '+(territorio or 'Compilación CDMX')+' · fuentes de distintos años')
        total=c['sedes']
        st.write(f"Horarios: {c['con_horario']} de {total} sedes. Capacidad exacta: {c['con_capacidad']} de {total}.")
        st.write(f"Vacantes con fecha incorporadas: {c['con_vacantes_fechadas']} de {total}. Si falta el dato, los lugares libres están por confirmar; no equivale a cero plazas.")
        st.caption(d['alcance'])
        if territorio is None or territorio=='Iztapalapa':
            a=d['auditoria']
            st.write(f"Cotejo documental de cinco fichas · {a['fecha_cotejo']} · datos históricos de 2020")
            st.caption(a['alcance'])
            for f in a['fichas']:
                st.write(f"**{f['nombre']}** · {f['horario']} · página {f['pagina_pdf']}, fila {f['fila_directorio']} del documento.")
                st.caption(f['resultado']+'. '+f['nota_capacidad']+' '+f['nota_vacantes'])
            st.markdown(f"[Consultar documento histórico original]({a['fuente_url']})")
            st.download_button('Descargar cotejo de cinco fichas (CSV)',(ROOT_DIR/'docs/entrega/cierre_final/AUDITORIA_CINCO_FICHAS.csv').read_bytes(),file_name='AUDITORIA_CINCO_FICHAS.csv',mime='text/csv',on_click='ignore')
