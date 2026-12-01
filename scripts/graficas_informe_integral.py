"""Gráficas monocromas de la evidencia existente, sin dependencias de red."""
import json
import os
from pathlib import Path


def generar_graficas(root, out):
    os.environ.setdefault('MPLCONFIGDIR', '/tmp/observatorio-matplotlib')
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MaxNLocator, FuncFormatter
    import numpy as np

    def read(path):
        return json.loads((root / path).read_text(encoding='utf-8'))

    plt.rcParams.update({
        'font.family': 'DejaVu Sans', 'font.size': 10.5,
        'axes.titlesize': 11.5, 'axes.labelsize': 10,
        'axes.spines.top': False, 'axes.spines.right': False,
        'axes.edgecolor': '0.3', 'text.color': 'black',
        'axes.labelcolor': 'black', 'xtick.color': 'black',
        'ytick.color': 'black', 'figure.facecolor': 'white',
        'axes.facecolor': 'white', 'savefig.facecolor': 'white',
        'text.parse_math': False,
        'svg.hashsalt': 'observatorio-cierre-2026',
    })
    out.mkdir(parents=True, exist_ok=True)
    figures = []

    def save(fig, slug, after, title, intro, caption):
        fig.savefig(out / (slug + '.png'), dpi=240, bbox_inches='tight', pad_inches=.15)
        fig.savefig(out / (slug + '.pdf'), bbox_inches='tight', pad_inches=.15,
                    metadata={'Title': title, 'Author': 'Equipo del Observatorio'})
        plt.close(fig)
        figures.append({'after': after, 'title': title, 'intro': intro,
                        'caption': caption, 'path': out / (slug + '.png')})

    def integer(ax, axis='x'):
        getattr(ax, axis+'axis').set_major_locator(MaxNLocator(integer=True))

    # Figura 1: dos universos separados, sin sugerir una serie temporal conjunta.
    territories = read('cliente_flutter/assets/data/alcaldias.json')
    findings = read('data/analisis_cierre/hallazgos.json')['hallazgos']
    coverage = findings[0]['cifra']
    fig, (ax, bx) = plt.subplots(2, 1, figsize=(7.4, 7.1),
                                gridspec_kw={'height_ratios': [1, 3.1]}, layout='constrained')
    vals = [coverage['Iztapalapa_pct'], coverage['CDMX_pct']]
    bars = ax.barh(['Iztapalapa', 'CDMX'], vals, color=['0.2', '0.8'], edgecolor='black', height=.55)
    ax.invert_yaxis();ax.set_xlim(0, 13);ax.set_xlabel('Cobertura reportada (%)')
    ax.set_title('A. Población de 0 a 2 años · cobertura pública · 2023', loc='left')
    for bar, value in zip(bars, vals): ax.text(value+.15, bar.get_y()+bar.get_height()/2, f'{value:.1f}%', va='center')
    ranked = sorted(territories, key=lambda x:x['poblacion_0_4'], reverse=True)
    bars = bx.barh([x['alcaldia'] for x in ranked], [x['poblacion_0_4'] for x in ranked],
                   color=['0.2' if x['alcaldia']=='Iztapalapa' else '0.82' for x in ranked], edgecolor='0.3', linewidth=.5)
    bx.invert_yaxis();bx.set_xlim(0, 125000);bx.set_xlabel('Habitantes de 0 a 4 años (personas)')
    bx.set_title('B. Volumen demográfico por alcaldía · Censo 2020', loc='left')
    bx.xaxis.set_major_formatter(FuncFormatter(lambda n,pos:f'{n/1000:.0f} mil'))
    bx.tick_params(axis='y', labelsize=9)
    for bar, item in zip(bars, ranked):
        bx.text(item['poblacion_0_4']+1100, bar.get_y()+bar.get_height()/2, f"{item['poblacion_0_4']:,}", va='center', fontsize=8.8)
    save(fig, 'figura_01_territorio', '2.', 'Figura 1. Dos razones para estudiar Iztapalapa',
         'Una cobertura pública reportada inferior al promedio y un alto volumen demográfico son criterios distintos que apoyan la selección territorial.',
         'Fuentes: Evalúa, cobertura 2023 de CACI públicos de jornada completa, sin preescolar [1]; INEGI, Censo 2020 [6]. El panel A usa población de 0 a 2 años y el B de 0 a 4. No constituyen una serie conjunta, no miden demanda actual y no se combinan para estimar déficit de lugares. Iztapalapa concentra 21.49% de la población de 0 a 4 años de CDMX en los datos preparados.')

    q = read('cliente_flutter/assets/data/calidad_directorio.json')
    fig, ax = plt.subplots(figsize=(7.4, 4.6), layout='constrained')
    labels=['Horario incorporado', 'Capacidad exacta\nincorporada', 'Vacantes con fecha\nincorporadas']
    keys=['con_horario', 'con_capacidad', 'con_vacantes_fechadas']
    y=np.arange(3)
    for offset, name, color, hatch in [(-.18, 'Iztapalapa', '0.75', ''),(.18, 'Cuauhtémoc', 'white', '///')]:
        row=q['territorios'][name];vals=[100*row[k]/row['sedes'] for k in keys]
        bars=ax.barh(y+offset, vals, height=.33, color=color, edgecolor='black', hatch=hatch, label=name)
        for bar,k,v in zip(bars, keys, vals):
            ax.text(v+1, bar.get_y()+bar.get_height()/2, f"{row[k]}/{row['sedes']} ({v:.1f}%)", va='center', fontsize=9)
    ax.set_yticks(y, labels);ax.invert_yaxis();ax.set_xlim(0,115)
    ax.set_xticks([0,25,50,75,100]);ax.set_xlabel('Sedes con información incorporada (%)')
    ax.legend(loc='lower right',frameon=False)
    save(fig, 'figura_02_calidad', '3.', 'Figura 2. Información disponible y por confirmar',
         'Ambas alcaldías tienen 42 sedes compiladas. Lo que cambia es la información que podemos mostrar de ellas.',
         'Fuente: directorio y métricas de completitud del proyecto, compilación multianual [8]. Cero en capacidad o vacantes significa ausencia de ese dato en el archivo, no que el centro no tenga capacidad o lugares. Se mide información incorporada, no calidad del servicio, oferta vigente o acceso. La auditoría reciente no validó capacidades actuales.')

    scenarios=read('cliente_flutter/assets/data/comparacion_enfoques.json')['escenarios']
    fig,(ax,bx)=plt.subplots(2,1,figsize=(7.4,6.7),layout='constrained',gridspec_kw={'height_ratios':[1.4,1]})
    x=np.arange(3)
    for offset,key,label,color,hatch in [(-.24,'cost','Costo del servicio','0.35',''),(0,'public','Financiamiento público','0.75',''),(.24,'mixed','Financiamiento mixto','white','///')]:
        vals=[float(s['valores']['costo_anual'] if key=='cost' else s['valores']['publico' if key=='public' else 'mixto']['financiamiento'])/1e6 for s in scenarios]
        bars=ax.bar(x+offset,vals,.22,label=label,color=color,edgecolor='black')
        for bar in bars:bar.set_hatch(hatch)
        for bar,v in zip(bars,vals):ax.text(bar.get_x()+bar.get_width()/2,v+.2,f'{v:.2f}',ha='center',fontsize=9)
    ax.set_xticks(x,[s['nombre'] for s in scenarios]);ax.set_ylim(0,21)
    ax.set_ylabel('Millones de MXN al año');ax.legend(frameon=False,loc='upper center',fontsize=8.7,ncol=1)
    ax.set_title('A. Mismo servicio, presupuestos hipotéticos fijos',loc='left')
    for offset,key,label,color,hatch in [(-.18,'empresas','Empresas supuestas','0.75',''),(.18,'empresas_equilibrio','Mínimo para equilibrar','white','///')]:
        vals=[s['valores'][key] for s in scenarios]
        bars=bx.bar(x+offset,vals,.34,label=label,color=color,edgecolor='black',hatch=hatch)
        for bar,v in zip(bars,vals):bx.text(bar.get_x()+bar.get_width()/2,v+1,f'{v}',ha='center')
    bx.set_xticks(x,[s['nombre'] for s in scenarios]);bx.set_ylim(0,83);integer(bx,'y')
    bx.set_ylabel('Empresas (cantidad)');bx.legend(frameon=False,fontsize=9,loc='upper left',ncol=2)
    bx.set_title('B. Participación supuesta frente al umbral requerido',loc='left')
    save(fig,'figura_03_financiamiento','8.','Figura 3. Riesgo financiero y participación empresarial',
         'En el escenario central ambos esquemas cubren el costo. En el adverso el gasto sube y la menor participación empresarial amplía el faltante mixto.',
         'Fuente: cálculos del proyecto sobre Evalúa e INPC [1–4, 9]. Son simulaciones, sin empresas comprometidas. La aportación pública mixta y la cuota por empresa permanecen fijas. El escenario adverso supone 20 empresas y requiere 64: diferencia de 44. Los ejes parten de cero; las etiquetas monetarias están en millones y se redondean solo para presentar.')

    fig, ax=plt.subplots(figsize=(7.4,4.6),layout='constrained')
    reduction=np.linspace(0,30,121)
    annual_exits=2;cost_per_exit=30800;intervention=10000
    net=annual_exits*cost_per_exit*reduction/100-intervention
    threshold=100*intervention/(annual_exits*cost_per_exit)
    ax.plot(reduction,net/1000,color='black',linewidth=1.8)
    ax.axhline(0,color='0.4',linewidth=.8);ax.axvline(threshold,color='0.4',linestyle='--',linewidth=1)
    for point,label,xytext in [(0,'Efecto cero:\n−$10,000',(16,14)),(threshold,'Equilibrio:\n16.23%',(-75,25)),(20,'Reducción de 20%:\n+$2,320',(12,-40))]:
        value=(annual_exits*cost_per_exit*point/100-intervention)/1000
        ax.scatter([point],[value],color='black',s=27,zorder=3)
        ax.annotate(label,(point,value),textcoords='offset points',xytext=xytext,fontsize=9)
    ax.set_xlim(-1,31);ax.set_ylim(-12.5,11)
    ax.set_xlabel('Reducción supuesta de bajas (%)');ax.set_ylabel('Beneficio neto hipotético (miles de MXN/año)')
    ax.set_title('2 bajas/año · $30,800 por baja · intervención de $10,000/año',loc='left')
    save(fig,'figura_04_equilibrio','9.','Figura 4. Cuándo se recuperaría una intervención',
         'El beneficio depende del efecto supuesto. Una intervención también puede generar un resultado neto negativo.',
         'Fuente: ejemplo sintético ESC_001 y fórmulas del simulador [11]. No son resultados de una empresa real. Beneficio neto = 2 × $30,800 × reducción/100 − $10,000. La curva es una relación aritmética condicionada, no una predicción ni evidencia de que el cuidado cause una reducción de bajas. El costo de contratación BMV no interviene en esta curva.')

    evaluation=read('data/evaluacion_algoritmo/evaluacion.json')
    cases={c['metricas']['caso']:c['metricas'] for c in evaluation['casos']}
    fig,(ax,bx)=plt.subplots(1,2,figsize=(7.4,4.5),layout='constrained')
    configs=[(ax,['capacidad_0','capacidad_2','base','capacidad_10'],['0','2','5 (base)','10'],'A. Cambiar capacidad','Lugares iniciales'),(bx,['radio_0.15','radio_0.75','radio_1.2','radio_20'],['0.15','0.75','1.2','20'],'B. Cambiar radio','Radio geográfico (km)')]
    for axis,ids,labels,title,xlabel in configs:
        vals=[cases[k]['recomendadas'] for k in ids]
        bars=axis.bar(labels,vals,color='0.78',edgecolor='black',width=.6)
        for bar,v in zip(bars,vals):axis.text(bar.get_x()+bar.get_width()/2,v+.12,str(v),ha='center')
        axis.set_ylim(0,10);axis.set_xlabel(xlabel);axis.set_ylabel('Solicitudes recomendadas');integer(axis,'y');axis.set_title(title,loc='left')
    save(fig,'figura_05_algoritmo','10.','Figura 5. Sensibilidad del algoritmo',
         'Con las mismas 11 solicitudes ficticias, ampliar capacidad o radio puede cambiar cuántas recomendaciones produce el procedimiento.',
         'Fuente: evaluación sintética centros-v1, 114 escenarios [12]. Cada panel varía una condición de su caso controlado; no representa cobertura real. El caso base tiene 5 recomendaciones y 8 solicitudes compatibles antes de aplicar cupo. En 100 permutaciones del conjunto base se mantuvieron 5 recomendaciones, pero cambiaron los ganadores frente al orden base en 99; la estabilidad del total no garantiza la de las personas seleccionadas.')

    disability=read('data/analisis_cierre/contexto_discapacidad.json')
    fig,ax=plt.subplots(figsize=(7.4,3.6),layout='constrained')
    counts=[disability['mujeres'],disability['hombres']]
    labels=['Mujeres y adolescentes','Hombres']
    total=disability['total']
    vals=[100*v/total for v in counts]
    bars=ax.barh(labels,vals,color=['0.35','0.82'],edgecolor='black',height=.48)
    ax.invert_yaxis();ax.set_xlim(0,100);ax.set_xlabel('Proporción de personas cuidadoras (%)')
    for bar,n,v in zip(bars,counts,vals):
        ax.text(v+1,bar.get_y()+bar.get_height()/2,f'{n:,} ({v:.1f}%)',va='center',fontsize=10)
    ax.set_title(f'{total:,} personas cuidadoras de 12 años o más · CDMX · 2019',loc='left')
    save(fig,'figura_06_cuidados','11.','Figura 6. El contexto del cuidado y la discapacidad',
         'El antecedente histórico muestra una distribución desigual del trabajo de cuidados y amplía la justificación de una orientación inclusiva.',
         'Fuente: Evalúa, análisis de ENUT 2019 [1, 13], personas de 12 años o más que cuidaban en su propio hogar a personas dependientes por discapacidad según la definición de la fuente. No cuenta personas con discapacidad ni hogares, incluye adolescentes y no estima Iztapalapa o la situación actual. La discapacidad no implica necesariamente dependencia; tampoco se ofrece atención especializada con estos datos.')
    return figures
