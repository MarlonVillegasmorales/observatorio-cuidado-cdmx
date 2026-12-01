"""Reconstruye hallazgos, costos y reporte: python -m scripts.construir_cierre_academico.

No descarga fuentes ni presenta comprobaciones nuevas de documentos externos.
El registro de fuentes conserva el cotejo realizado y hashes de los PDF consultados.
"""
import csv
import hashlib
import json
from decimal import Decimal
from pathlib import Path

from cuidado.config import ROOT_DIR
from cuidado.services.costos import calcular_costos, cargar_insumos, centavos, repartir_costo
from scripts.evaluar_matching import guardar

OUT = ROOT_DIR/'docs/entrega'
DATA = ROOT_DIR/'data/analisis_cierre'


def money(x):
    return f"${centavos(x):,.2f}"


def tabla(headers, rows):
    return '| '+' | '.join(headers)+' |\n| '+' | '.join('---' for _ in headers)+' |\n'+'\n'.join('| '+' | '.join(str(v) for v in row)+' |' for row in rows)+'\n'


def construir():
    OUT.mkdir(parents=True, exist_ok=True)
    DATA.mkdir(parents=True, exist_ok=True)
    guardar(ROOT_DIR/'data/evaluacion_algoritmo')
    evaluacion = json.loads((ROOT_DIR/'data/evaluacion_algoritmo/evaluacion.json').read_text())
    costos = calcular_costos()
    insumos = cargar_insumos()
    assets = ROOT_DIR/'cliente_flutter/assets/data'
    poblacion = json.loads((assets/'alcaldias.json').read_text())
    directorio = json.loads((assets/'directorio_infantil.json').read_text())
    iz = next(r for r in poblacion if r['alcaldia']=='Iztapalapa')
    if len(poblacion) != 16 or len({r['alcaldia'] for r in poblacion}) != 16 or {str(r['periodo']) for r in poblacion} != {'2020'}:
        raise ValueError('El análisis requiere 16 alcaldías únicas con periodo 2020 homogéneo')
    grupos = sorted(poblacion, key=lambda r:r['poblacion_0_4'], reverse=True)
    total = sum(r['poblacion_0_4'] for r in poblacion)
    d = next(g for g in directorio.values() if g['nombre']=='Iztapalapa')
    resumen = d['resumen']
    n, h, v = (resumen[k] for k in ['sedes_unicas','con_horario','con_vacantes_fechadas'])
    # Recontar desde sedes; no se confía solo en el resumen del artefacto.
    assert n == len(d['sedes'])
    assert h == sum(any(all(u.get(k) for k in ['apertura','cierre']) for u in s['unidades']) for s in d['sedes'])
    assert v == sum(any(u.get('vacantes') is not None and u.get('fecha_vacantes') for u in s['unidades']) for s in d['sedes'])
    hallazgos = [
        {'id':'H1','tipo':'cobertura institucional reportada','cifra':{'Iztapalapa_pct':5.5,'CDMX_pct':10.7,'diferencia_pp':5.2},'fuente':'Evalúa CDMX, cuadro 3.8, p. impresa 99 / PDF 101','periodo':'2023 según título del cuadro; fuentes administrativas DIF/SEP indicadas por el autor','poblacion':'0–2 años, CACI públicos de jornada completa, sin preescolar','limite':'No mide demanda efectiva ni cobertura de toda modalidad pública/privada; diferencia calculada sobre porcentajes publicados redondeados.','decision':'Priorizar revisión territorial de cobertura pública en Iztapalapa como caso propuesto, sin declararla la alcaldía con menor cobertura.'},
        {'id':'H2','tipo':'análisis descriptivo territorial','cifra':{'poblacion_0_4_Iztapalapa':iz['poblacion_0_4'],'poblacion_0_4_CDMX':total,'participacion_pct':round(iz['poblacion_0_4']/total*100,6),'posicion_volumen':next(i for i,r in enumerate(grupos,1) if r['alcaldia']=='Iztapalapa')},'fuente':'INEGI ITER 2020, columna P_0A4, entidad 09, Iztapalapa 09 007; agregado por alcaldía excluyendo LOC=0 para no duplicar totales. Artefactos: alcaldias.json y metadata de mapa_alcaldias. Fuente digital sin página: https://www.inegi.org.mx/contenidos/programas/ccpv/2020/datosabiertos/iter/iter_00_cpv2020_csv.zip','periodo':'2020','poblacion':'0–4 años; población residente agregada a 16 alcaldías','limite':'Volumen demográfico no equivale a demanda, plazas requeridas ni cantidad actual; no se mezcla con el indicador 0–2 de 2023.','decision':'Elegir Iztapalapa como territorio de alcance potencial amplio para explorar orientación; justificarlo con este criterio separado, sin afirmar prioridad óptima ni necesidad individual.'},
        {'id':'H3','tipo':'auditoría de información documental','cifra':{'sedes_documentadas':n,'con_horario':h,'horarios_pct':round(h/n*100,6),'sin_horario':n-h,'con_vacantes_fechadas':v},'fuente':'directorio_infantil.json; sedes únicas y unidades de Iztapalapa; fuentes institucionales por ficha','periodo':'Compilación documental multianual: 2020, archivo rotulado 2025 y fuentes sin fecha visible; no es censo actual de establecimientos','poblacion':'Sedes documentadas en Iztapalapa, no personas ni participantes','limite':'0 vacantes fechadas significa ausencia de información incorporada; no significa cero plazas. Las 42 sedes no son el mismo universo que los 48 CACI del cuadro de 2023.','decision':'Priorizar actualización y confirmación fechada de información antes de orientar; mantener separados horario, capacidad y disponibilidad real.'},
    ]
    inputs = ['cliente_flutter/assets/data/alcaldias.json','cliente_flutter/assets/data/directorio_infantil.json','data/processed/mapa_alcaldias/fuentes.json','data/analisis_cierre/insumos_costos.json']
    (DATA/'hallazgos.json').write_text(json.dumps({'hallazgos':hallazgos,'sha256_insumos':{p:hashlib.sha256((ROOT_DIR/p).read_bytes()).hexdigest() for p in inputs}},ensure_ascii=False,indent=2)+'\n')
    hallazgo_md='# Tres hallazgos y decisiones asociadas\n\nSon dos análisis territoriales y una auditoría de información. Ninguno acredita impacto causal o participación real.\n\n'
    textos_cifras = {
        'H1': 'Cobertura pública reportada: Iztapalapa 5.5%; CDMX 10.7%; diferencia de 5.2 puntos porcentuales.',
        'H2': f"Iztapalapa: {iz['poblacion_0_4']:,} niñas y niños de 0–4 años, de {total:,} en CDMX ({iz['poblacion_0_4']/total*100:.2f}%). Es el mayor volumen absoluto entre las 16 alcaldías del conjunto preparado.",
        'H3': f'{n} sedes documentadas; {h} con horario publicado ({h/n*100:.2f}%); {n-h} sin horario y {v} con vacantes fechadas incorporadas.',
    }
    for x in hallazgos:
        hallazgo_md+=f"## {x['id']} · {x['tipo']}\n\n**Cifras:** "+textos_cifras[x['id']]+f"\n\n**Fuente y localización:** {x['fuente']}.\n\n**Año / periodo:** {x['periodo']}.\n\n**Población y ámbito:** {x['poblacion']}.\n\n**Limitación:** {x['limite']}\n\n**Decisión propuesta:** {x['decision']}\n\n"
    hallazgo_md+='''## Interpretación conjunta sin mezclar universos

H1 justifica examinar cobertura pública de 0–2 en 2023. H2 aporta volumen demográfico de 0–4 en 2020. H3 muestra un vacío de información del directorio compilado. Se usan como argumentos separados para un caso académico; no se suman, multiplican ni convierten en un número de familias sin cuidado. Iztapalapa no tiene la menor cobertura del cuadro: Milpa Alta reporta 2.9%. No se deduce que el 94.5% restante carezca de toda alternativa.

La decisión de orientar información se distingue de construir centros. Las estimaciones de expansión de Evalúa para 0–5 años son otra población y otro ejercicio. Una propuesta pública/privada requiere criterios de acceso, actores y recursos acordados; los datos por sí solos no constituyen un convenio.
'''
    (OUT/'HALLAZGOS_Y_DECISIONES.md').write_text(hallazgo_md)
    values={k:str(v) for k,v in costos.items()}
    values['reparto_25_pct_40_empresas']={k:str(v) for k,v in repartir_costo(costos['costo_actualizado_centro'],25,40).items()}
    values['advertencia']='Escenario indicativo con insumos redondeados y mes base elegido; no representa ahorro, retorno, presupuesto autorizado ni compromiso empresarial.'
    (DATA/'costos_calculados.json').write_text(json.dumps(values,ensure_ascii=False,indent=2)+'\n')
    escenarios=[]
    for factor in [Decimal('.9'),Decimal('1'),Decimal('1.1')]:
        for p in [25,50,75]:
            for empresas in [10,20,40]:
                r=repartir_costo(costos['costo_actualizado_centro']*factor,p,empresas)
                escenarios.append({'factor_costo':str(factor),'porcentaje_privado':p,'empresas':empresas,**{k:str(centavos(v)) for k,v in r.items()}})
    with (DATA/'sensibilidad_costos.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=list(escenarios[0]));w.writeheader();w.writerows(escenarios)
    fuentes=json.loads((DATA/'fuentes_verificadas.json').read_text())
    tabla_fuentes=tabla(['Fuente','Localización','Dato y alcance'],[(s['id'],f"p. impresa {p['impresa']} / PDF {p['pdf']}; {p['localizador']}",p['datos']) for s in fuentes for p in s['paginas']])
    cost_md=f'''# Trazabilidad de costos y escenarios de participación

## Fuente exacta y cotejo

Se descargaron y cotejaron cinco PDF oficiales. La página PDF se cuenta desde 1 incluyendo portadas; puede diferir de la impresa. El registro `data/analisis_cierre/fuentes_verificadas.json` conserva URL, localizador y SHA-256 de cada documento. Los boletines INPC y BMV se verifican en sus propias poblaciones y periodos; no se presentan como datos de empresas participantes.

{tabla_fuentes}

## Reconstrucción paso a paso

- Costo operativo agregado propuesto para Iztapalapa: 562.58 MDP/año, a precios de 2024, para 41 centros. Una MDP equivale a 1,000,000 MXN. Fuente: Evalúa, cuadro 3.28, p. 144 / PDF 146; corroboración cuadro 2.6 de opinión presupuestal, p. 34.
- Base por centro: 562.58 × 1,000,000 / 41 = {money(costos['costo_base_centro'])} MXN por centro/año. Es promedio aritmético, no costeo individual por inmueble.
- Factor indicativo: 147.026 / 137.949 = {costos['factor_inpc']:.9f}. Fuente: INEGI, boletines 684/26 y 7/25, página 1 de cada uno.
- Actualización indicativa: costo base por centro × factor = {money(costos['costo_actualizado_centro'])} MXN por centro/año, expresado en la app como aproximadamente $14.62 millones.
- Plaza teórica: costo actualizado / 117 = {money(costos['costo_plaza_ocupacion_plena'])} MXN/plaza/año, únicamente bajo ocupación plena y el centro tipo propuesto. No es una cuota para las familias.
- Aportación empresarial conjunta en el supuesto 25%: costo actualizado × 0.25 = {money(repartir_costo(costos['costo_actualizado_centro'],25,40)['aporte_privado'])}. Aporte por empresa si son 40: {money(repartir_costo(costos['costo_actualizado_centro'],25,40)['aporte_por_empresa'])} al año. El resto público es un supuesto del escenario, no un recurso asignado.
- Referencia BMV: $33,934 por contratación en 2025. Cociente aporte por empresa / 33,934 = {repartir_costo(costos['costo_actualizado_centro'],25,40)['aporte_por_empresa']/costos['costo_contratacion_referencia']:.3f} contrataciones equivalentes. Es comparación de magnitudes, no salidas evitadas ni punto de equilibrio demostrado.

## Supuestos que condicionan el resultado

**Mes base:** {insumos['convencion_actualizacion']}

**Precisión:** {insumos['precision']} Se calcula sin redondeos intermedios y se redondea al mostrar; no se debe presentar la cifra a centavos como cotización cierta. El INPC general no es un índice específico de costos de cuidado.

**Contenido:** operación anual (personal, alimentos, materiales, administración y mantenimiento según Evalúa). Se excluye obra y no se dispone de costeo de terreno, adaptación, permisos o convenio real. Las 117 plazas y 41 centros pertenecen a una propuesta, no a instalaciones construidas ni cupos de hoy. No se obtiene oferta potencial multiplicando 67,146 por una proporción de cobertura de otra edad.

**Temporalidad:** el costo operativo se actualiza indicativamente a octubre de 2026; la referencia BMV queda identificada en pesos de 2025 y sector financiero. No se homologan silenciosamente ni se extrapola su costo a comercio, hoteles o empresas de Iztapalapa. Para una comparación económica formal se necesitarían costos propios, periodos comparables y evaluación del apoyo.

## Sensibilidad determinista

Se exploran 27 combinaciones: costo indicativo al 90%, 100% y 110%; aportación privada 25%, 50% y 75%; y 10, 20 o 40 empresas. Son supuestos elegidos para analizar sensibilidad, no intervalos de confianza ni evidencia de disposición a participar. Datos completos en `data/analisis_cierre/sensibilidad_costos.csv`.

'''
    cost_md+=tabla(['Privado (%)','Empresas','Aporte por empresa/año al costo base actualizado'],[(p,n,money(repartir_costo(costos['costo_actualizado_centro'],p,n)['aporte_por_empresa'])) for p in [25,50,75] for n in [10,20,40]])
    cost_md+='''
## Interpretación B2B/B2G

El simulador B2B calcula bajas evitadas a partir de una reducción hipotética; su ahorro no es un efecto observado. Sin costo de intervención no produce beneficio neto. El módulo de coparticipación no atribuye ahorro por rotación: reparte un costo y muestra una referencia parcial de contratación.

B2G calcula flujos de una nómina bajo supuestos: ISN es impuesto, IMSS e Infonavit son aportaciones. El total de estos flujos no es recaudación adicional causada por el proyecto ni beneficio neto gubernamental. Demostrar un incremento exigiría una referencia contrafactual, empleo atribuible, costos y seguimiento; los escenarios actuales no lo proporcionan.

## Fuentes consultadas

'''
    cost_md+='\n'.join(f"- {s['institucion']}. {s['titulo']}. {s['url']}" for s in fuentes)+'\n'
    (OUT/'TRAZABILIDAD_COSTOS.md').write_text(cost_md)
    metrics=[c['metricas'] for c in evaluacion['casos']]
    principales=[m for m in metrics if m['familia']!='permutacion']
    eval_md=f'''# Evaluación breve y reproducible del algoritmo

## Pregunta y diseño

¿Cómo cambian cantidad, motivos, distancia y personas sintéticas seleccionadas cuando varían horario, radio, capacidad y orden? Se ejecutan {evaluacion['numero_casos']} casos: 14 controlados (incluidos dos contraejemplos) y 100 permutaciones del escenario base, semilla 42. Motor: {evaluacion['version_modelo']}; SHA-256: {evaluacion['sha256_modelo']}.

No se modifica el motor de producción. La evaluación usa solicitudes y centros ficticios. La misma plaza no se comparte entre ofertas y se consume para toda la franja semanal. Se cambia un factor por vez en los barridos. Las permutaciones conservan exactamente las mismas solicitudes, ofertas y cinco cupos del escenario base.

## Métricas

- Compatibilidad antes de cupo: existe alguna oferta con marca sintética de verificación y del tipo, días, horario y radio requeridos, ignorando capacidad.
- Cobertura sintética: recomendaciones / solicitudes del caso. No es cobertura institucional ni atención efectiva.
- Motivo: salida de filtros secuenciales; no enumera todas las causas posibles.
- Utilización: recomendaciones / cupos iniciales. Puede quedar baja por incompatibilidad, aunque haya capacidad.
- Distancia: referencia haversiana, no tiempo de viaje.
- Jaccard: intersección / unión de IDs seleccionadas frente al escenario base, solo bajo recursos y solicitudes iguales. Describe sensibilidad, no justicia distributiva.
- Referencia: máxima cardinalidad mediante caminos aumentantes en un grafo bipartito solicitud/plaza. Respeta las mismas restricciones; no minimiza distancia ni representa un modelo entrenado.

## Resultados de escenarios controlados

'''
    eval_md+=tabla(['Caso','N','Compatibles antes de cupo','Cupos','Recomendadas','Máximo de referencia','Pendientes'],[(m['caso'],m['solicitudes'],m['compatibles_antes_de_cupo'],m['cupos_iniciales'],m['recomendadas'],m['maximo_asignable'],m['pendientes']) for m in principales])
    base=next(m for m in metrics if m['caso']=='base')
    eval_md+='\n## Motivos en el escenario base\n\n'+tabla(['Motivo','Solicitudes'],[(k,base[k]) for k in ['compatible','sin_servicio_compatible','sin_compatibilidad_horaria','fuera_de_radio','sin_cupo']])
    perm=evaluacion['permutaciones']
    eval_md+=f'''
## Sensibilidad al orden

En las {perm['cantidad']} permutaciones del escenario base, se mantuvieron {perm['min_recomendadas']}–{perm['max_recomendadas']} recomendaciones, pero {perm['ordenes_con_distintos_ganadores']} órdenes produjeron un conjunto de ganadores distinto al original. El Jaccard mínimo fue {perm['min_jaccard']}. Esto describe este experimento seleccionado; no implica que el 99% de todas las aplicaciones reales cambien ni permite evaluar discriminación por sexo, ingreso o territorio.

## Contraejemplo que revela pérdida de cobertura

Se construyen dos ofertas con un cupo cada una: A atiende 08:00–18:00 y B, 08:00–12:00. La solicitud flexible necesita 09:00–11:00 y está más cerca de A; la restringida necesita 13:00–14:00 y solo puede usar A. Si entra primero la flexible, el algoritmo usa A y deja la restringida sin cupo: obtiene 1 de 2. Si entra primero la restringida, obtiene 2 de 2. La referencia de máxima cardinalidad alcanza 2 en ambos órdenes. Es una prueba de limitación construida, no una estimación de pérdida promedio.

## Controles y conclusión

Se comprobaron cero violaciones de compatibilidad, radio, cupos y unicidad en los casos ejecutados. El escenario base alcanza el máximo asignable de su referencia, pero el contraejemplo demuestra que la asignación greedy no garantiza máxima cardinalidad. Incrementar radio u horario tampoco garantiza mayor atención si la capacidad sigue restringida.

**Decisión:** conservar el motor como demostración explicable, comunicar el criterio de orden y exigir una política de priorización transparente antes de operar. La referencia sirve para evaluar una mejora futura; no se sustituye el motor sin revisar objetivos de equidad, distancia y capacidad. Estos resultados no cubren una validación con personas, un modelo avanzado entrenado ni evaluación de impacto.

## Reproducción y archivos

Desde la raíz con Python 3.12: `.venv/bin/python -m scripts.evaluar_matching --permutaciones 100 --semilla 42`. Exporta entradas completas y salidas en `data/evaluacion_algoritmo/evaluacion.json`, métricas en `escenarios.csv` y asignaciones/motivos en `asignaciones.csv`. La semilla y el hash permiten repetir y comparar. Las pruebas `tests/test_evaluacion_matching.py` verifican reproducibilidad, límites, contraejemplo y estabilidad ante invertir ofertas. Además, contrastan el resultado de la referencia con enumeración exhaustiva en 30 escenarios pequeños; esta comprobación respalda el cálculo de cardinalidad, sin validar impacto o equidad.
'''
    # Comparación normalizada por N; los dos contraejemplos tienen N=2.
    import os
    import tempfile
    os.environ.setdefault('MPLCONFIGDIR',str(Path(tempfile.gettempdir())/'observatorio-matplotlib'))
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    elegidos=['base','radio_0.15','horario_reducido','capacidad_2','capacidad_10','flexible_primero','restringida_primero']
    etiquetas=['Caso\ninicial','Distancia\n150 metros','Cierre\nanticipado','Dos\nlugares','Diez\nlugares','Primero quien\ntiene 2 opciones','Primero quien\ntiene 1 opción']
    por_nombre={m['caso']:m for m in metrics}
    selected=[por_nombre[n] for n in elegidos]
    fig, ax=plt.subplots(figsize=(8,4.2))
    xs=list(range(len(selected)))
    secuencial=[m['recomendadas']/m['solicitudes']*100 for m in selected]
    referencia=[m['maximo_asignable']/m['solicitudes']*100 for m in selected]
    for shift,values,color,label in [(-.2,secuencial,'#6D28D9','Método actual'),(.2,referencia,'#0F766E','Referencia de comparación')]:
        bars=ax.bar([i+shift for i in xs],values,width=.38,color=color,label=label)
        for bar,value in zip(bars,values):
            ax.text(bar.get_x()+bar.get_width()/2,value+1,f'{value:.0f}%',ha='center',fontsize=8)
    ax.set_xticks(xs,[label+f"\n({m['solicitudes']} ejemplos)" for label,m in zip(etiquetas,selected)],fontsize=8)
    ax.set_ylim(0,116);ax.set_ylabel('Solicitudes recomendadas (%)')
    ax.set_title('Recomendaciones obtenidas en ejemplos simulados',fontsize=11)
    ax.legend(loc='upper left',fontsize=8,frameon=False)
    ax.spines[['top','right']].set_visible(False);ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
    fig.tight_layout();fig.savefig(OUT/'FIGURA_EVALUACION.png',dpi=160);plt.close(fig)
    eval_md+='\n## Comparación visual\n\n![Cobertura por caso sintético](FIGURA_EVALUACION.png)\n\nFigura 1. Recomendaciones divididas entre N de cada caso. Los dos últimos casos son el contraejemplo construido; los anteriores usan 11 solicitudes. La diferencia muestra una limitación posible del orden, no su frecuencia en población real.\n'
    (OUT/'EVALUACION_ALGORITMO.md').write_text(eval_md)
    intro='''# Cierre académico del Observatorio de la Economía del Cuidado CDMX

## Qué se entrega y qué se puede defender

Observatorio funcional publicado para consulta de las 16 alcaldías, directorio documental, comparación, propuestas pública y de coparticipación, búsqueda sintética y simuladores, con documentos de privacidad 1.1. Este cierre aporta hallazgos reproducibles, ficha del programa social, costos reconstruibles y evaluación sintética del algoritmo.

El enfoque público/privado se presenta como alternativa de colaboración para decisiones, con roles y límites explícitos. El responsable del escenario de orientación es privado e hipotético conforme al aviso; no se atribuyen convenios, inversión, captación real ni participación institucional efectiva. Se distingue la preparación técnica de una intervención ejecutada.

Ciencia de datos aplicada: integración y calidad de fuentes, análisis descriptivo/geográfico, trazabilidad de indicadores, recomendación por reglas, simulación y sensibilidad, evaluación contra una referencia y gobernanza. La incertidumbre, la ausencia de datos y la separación de poblaciones también forman parte del método.

La publicación y pruebas de software no sustituyen un piloto real, usabilidad con participantes, cotejo jurídico completo ni evaluación causal. La ficha permite discutir un programa social sin fabricar resultados de familias o empleo.

## Archivos y reproducción

Las cuatro secciones siguientes corresponden a `HALLAZGOS_Y_DECISIONES.md`, `FICHA_PROGRAMA_SOCIAL.md`, `TRAZABILIDAD_COSTOS.md` y `EVALUACION_ALGORITMO.md`. Los JSON/CSV se conservan en `data/analisis_cierre` y `data/evaluacion_algoritmo`. Desde la raíz: `.venv/bin/python -m scripts.construir_cierre_academico`. Para el PDF: `python scripts/generar_informe_cierre.py` con ReportLab 4.4.9 y fuentes DejaVu disponibles.

'''
    final='''
# Guion de defensa y pendientes finales

## Recorrido de ocho minutos

1. Plantear la pregunta de decisión: cómo orientar una intervención de cuidado infantil en Iztapalapa con evidencia disponible.
2. Mostrar una ficha del mapa y su fuente/año; distinguir sedes de cupos y población de demanda.
3. Presentar H1, H2 y H3 por separado y asociar cada uno con su decisión.
4. Mostrar el programa: acceso sin condición de empleo, orientación y contacto directo con el centro; separar fase académica y futuro piloto.
5. Reconstruir 562.58 MDP / 41, actualización indicativa y reparto 25% / 40 empresas. Explicar la convención del mes base y las exclusiones.
6. Ejecutar búsqueda, cambiar horario y mostrar un motivo; presentar tabla de evaluación y contraejemplo de orden.
7. Ejecutar un simulador; distinguir supuesto de reducción, ahorro bruto, beneficio neto faltante y flujos de nómina sin atribución causal.
8. Abrir privacidad, descargar documentos y cerrar con límites y siguiente evaluación.

## Respuestas a preguntas previsibles

- ¿Por qué Iztapalapa si Milpa Alta tiene menor cobertura? El caso se propone por criterios separados de volumen demográfico, cobertura reportada e información disponible; no se demuestra que sea la prioridad óptima de toda la ciudad.
- ¿Dónde está la ciencia de datos? En transformar fuentes en indicadores con trazabilidad, comparar territorios, evaluar reglas y sensibilidad y comunicar límites. No se afirma aprendizaje automático entrenado.
- ¿La coparticipación demuestra rentabilidad? No; distribuye un costo indicativo. Harían falta recursos comprometidos, costos completos y medición atribuible de beneficios.
- ¿La búsqueda garantiza plaza? No; recomienda sobre oferta sintética. La disponibilidad real requiere verificación fechada y admisión del centro.
- ¿Ya cumplen toda la protección de datos? Hay un diseño coherente y controles concretos del directorio; el cotejo jurídico y la auditoría de alojamiento siguen pendientes antes de captación real.

## Relación con las UCA

| UCA | Aportación verificable de esta entrega | Límite |
| --- | --- | --- |
| Práctica Profesional I | Diagnóstico acotado, ficha de intervención, responsabilidades y evaluación propuesta | Sin piloto con participantes |
| Inteligencia de Negocios | Indicadores, visualizaciones y decisiones trazadas a hallazgos | No indicadores de impacto observado |
| Seminario de Titulación I | Pregunta, método, resultados, discusión y fuentes localizables | Revisión docente pendiente |
| Analítica para los Negocios | Comparaciones territoriales y escenarios de costos | Sin inferencia causal de ahorro |
| Leyes para la Protección de Datos | Inventario, aviso 1.1, minimización y riesgos | Sin dictamen integral ni captación habilitada |
| Herramientas y Técnicas Avanzadas | Matching explicable, evaluación reproducible y referencia de máxima cardinalidad | Sin entrenamiento predictivo ni validación poblacional |

## Criterio honesto de cierre

Queda preparada la evidencia técnica y metodológica del prototipo. Si la rúbrica exige intervención con participantes o modelo avanzado validado en población real, esas condiciones continúan abiertas y deben acordarse con el docente; no se sustituyen con una web publicada o con estos escenarios. Antes de una operación real se requieren responsable efectivo, canales, centros y controles probados. La demostración académica sigue utilizando los servicios gratuitos existentes, sin facturación vinculada.
'''
    contexto=json.loads((DATA/'contexto_discapacidad.json').read_text())
    contexto_md='\n# Contexto separado: discapacidad y cuidados\n\n'+contexto['dato']+'\n\n'+contexto['limite']+'\n\n'+contexto['fuente']+'\n'+contexto['url']+'\n\nMétodo: '+contexto['metodo']+'\nSHA-256 del PDF cotejado: '+contexto['sha256_pdf']+'\n'
    from scripts.preparar_comparacion_enfoques import preparar as preparar_comparacion
    preparar_comparacion()
    pieces=[contexto_md,hallazgo_md,(OUT/'FICHA_PROGRAMA_SOCIAL.md').read_text(),cost_md,eval_md,(OUT/'DEMOSTRACION_ENFOQUES.md').read_text()]
    (OUT/'ANEXO_TECNICO.md').write_text((intro+'\n\n'.join(pieces)+final).replace('# Cierre académico del Observatorio de la Economía del Cuidado CDMX','# Anexo técnico del cierre académico',1))
    from scripts.redactar_cierre_claro import redactar
    redactar()
    (ROOT_DIR/'cliente_flutter/lib/costos_referencia.dart').write_text('// Generado por scripts.construir_cierre_academico; insumos y fuentes en data/analisis_cierre.\n'+f"const costoAnualCentroReferencia = {centavos(costos['costo_actualizado_centro'])};\nconst costoContratacionBmvReferencia = {costos['costo_contratacion_referencia']}.0;\n")
    from scripts.preparar_redisenio import preparar as preparar_redisenio
    preparar_redisenio()
    from scripts.preparar_calidad import preparar as preparar_calidad
    preparar_calidad()
    print('Cierre reconstruido: 3 hallazgos, ficha, costos y evaluación; docs/entrega/CIERRE_ACADEMICO.md')


if __name__=='__main__':
    construir()
