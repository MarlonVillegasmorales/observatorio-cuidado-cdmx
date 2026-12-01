"""Redacción pública del cierre; conserva cálculos y métodos en anexos separados."""
import json
from decimal import Decimal
from pathlib import Path

from cuidado.config import ROOT_DIR


def tabla(encabezados, filas):
    return '| '+' | '.join(encabezados)+' |\n| '+' | '.join('---' for _ in encabezados)+' |\n'+'\n'.join('| '+' | '.join(str(x) for x in fila)+' |' for fila in filas)+'\n'


def redactar():
    carpeta=ROOT_DIR/'docs/entrega'
    datos=json.loads((ROOT_DIR/'data/analisis_cierre/hallazgos.json').read_text())['hallazgos']
    poblacion=datos[1]['cifra'];directorio=datos[2]['cifra']
    costos=json.loads((ROOT_DIR/'data/analisis_cierre/costos_calculados.json').read_text())
    evaluacion=json.loads((ROOT_DIR/'data/evaluacion_algoritmo/evaluacion.json').read_text())
    casos={c['metricas']['caso']:c['metricas'] for c in evaluacion['casos']}
    fuentes=json.loads((ROOT_DIR/'data/analisis_cierre/fuentes_verificadas.json').read_text())
    pesos=lambda x:f"${Decimal(x):,.2f}"
    from scripts.preparar_contexto_cuidados import preparar
    contexto = preparar()['discapacidad']
    comparacion=json.loads((ROOT_DIR/'cliente_flutter/assets/data/comparacion_enfoques.json').read_text())
    texto=f'''# Observatorio de la Economía del Cuidado en la Ciudad de México

## Informe de cierre académico

Este proyecto reúne información sobre población y centros de cuidado para ayudar a comprender las diferencias entre las 16 alcaldías y proponer decisiones. Las aplicaciones permiten consultar un mapa, comparar zonas, conocer las fuentes y probar ejemplos de búsqueda y costos.

El trabajo se presenta como una herramienta académica de consulta y una propuesta para orientar a familias en Iztapalapa. Todavía no se ha realizado una prueba con familias reales, firmado convenios con centros ni medido mejoras en empleo o tiempo disponible.

Los resultados se explican aquí con lenguaje sencillo. El anexo técnico conserva los nombres originales de columnas, archivos, métodos y cálculos para quien necesite revisar cómo se obtuvo cada resultado.

## 1. Qué encontramos y qué proponemos hacer

### Primer hallazgo: la cobertura pública reportada es menor que el promedio de la ciudad

En 2023, los servicios públicos de cuidado de jornada completa incluidos en el informe de Evalúa CDMX, el Consejo de Evaluación de la Ciudad de México, atendían al 5.5% de la población de 0 a 2 años de Iztapalapa. El promedio de la Ciudad de México era 10.7%.

La diferencia es de 5.2 puntos porcentuales: se obtiene restando 5.5 a 10.7. Se habla de puntos porcentuales porque se comparan dos porcentajes.

**Decisión propuesta:** estudiar con mayor detalle la cobertura pública en Iztapalapa para orientar una posible intervención. No se afirma que sea la alcaldía con menor cobertura; el mismo informe reporta 2.9% en Milpa Alta.

**Qué debemos cuidar al interpretarlo:** estos datos corresponden a menores de 0 a 2 años y a los servicios públicos incluidos en esa fuente. No permiten afirmar que todo el porcentaje restante carezca de cualquier forma de cuidado.

**Fuente:** Evalúa CDMX, informe sobre el sistema de cuidados, tabla de cobertura de servicios infantiles de 2023. La información está en la página 99 del informe, que aparece como página 101 al contar también la portada y las páginas iniciales del archivo PDF.

### Segundo hallazgo: Iztapalapa concentra una parte importante de la población infantil

En el conjunto de datos preparado a partir del Censo 2020, Iztapalapa tiene {poblacion['poblacion_0_4_Iztapalapa']:,} niñas y niños de 0 a 4 años. En las 16 alcaldías suman {poblacion['poblacion_0_4_CDMX']:,}. La participación de Iztapalapa es aproximadamente {poblacion['participacion_pct']:.2f}%: alrededor de una quinta parte.

Es el mayor número de niñas y niños de ese grupo de edad entre las alcaldías del conjunto analizado.

**Decisión propuesta:** considerar Iztapalapa como un territorio adecuado para explorar una orientación de alcance amplio, junto con los otros criterios del proyecto.

**Qué debemos cuidar al interpretarlo:** contar población infantil no equivale a saber cuántas familias necesitan un lugar. Tampoco representa la población actual. Este dato de 0 a 4 años en 2020 se analiza por separado de la cobertura de 0 a 2 años en 2023; no se combinan para calcular familias sin atención.

**Fuente:** Instituto Nacional de Estadística y Geografía (INEGI), Censo de Población y Vivienda 2020, población de 0 a 4 años. Los datos digitales no tienen número de página; el anexo técnico explica cómo se seleccionaron y agruparon.

### Tercer hallazgo: hace falta información fechada sobre lugares disponibles

El directorio del proyecto reúne {directorio['sedes_documentadas']} sedes de Iztapalapa. De ellas, {directorio['con_horario']} tienen horario publicado, aproximadamente {directorio['horarios_pct']:.2f}%, y {directorio['sin_horario']} no lo tienen.

En ninguna de esas sedes se incorporó una cifra de lugares libres acompañada por su fecha de corte.

**Decisión propuesta:** actualizar y confirmar esa información antes de orientar a una familia. Deben distinguirse tres cosas: el horario de un centro, cuántas personas puede atender y cuántos lugares libres tiene en una fecha concreta.

**Qué debemos cuidar al interpretarlo:** la falta de información sobre lugares libres no significa que no existan. El directorio reúne documentos de distintos años y algunos sin fecha visible. Sus 42 sedes no representan el mismo conjunto que los 48 centros públicos del informe de cobertura de 2023.

**Fuente:** revisión de las fichas y fuentes institucionales incorporadas al directorio del proyecto. El anexo conserva los archivos utilizados y los conteos para revisarlos.

### Discapacidad y cuidados: contexto que también debemos reconocer

{contexto['dato']}

{contexto['limite']}

**Fuente y año:** {contexto['fuente']} La cifra es una estimación publicada por Evalúa con base en la encuesta de INEGI; el proyecto cotejó la tabla, sin recalcular microdatos. {contexto['url']}

**Decisión de alcance:** {contexto['decision']}

**Orientación práctica:** {contexto['orientacion']}

Este contexto se presenta por separado de los tres hallazgos infantiles. No se usa para repartir cifras por alcaldía, calcular lugares faltantes ni aplicar costos infantiles a atención especializada. Una ampliación futura necesitaría fuentes locales, colaboración con personas con discapacidad y revisión de accesibilidad y apoyos de cada servicio.

## 2. Cómo se relacionan el enfoque público y el privado

El enfoque público utiliza los datos para examinar diferencias entre territorios y discutir opciones de atención. El enfoque empresarial explora cómo podrían participar empresas en el financiamiento y qué costos tendrían que estudiar.

La colaboración es una propuesta. No se presentan acuerdos firmados, recursos públicos asignados ni empresas comprometidas. La aportación de una empresa tampoco daría, por sí sola, derecho a decidir quién recibe atención.

En el escenario del aviso de privacidad, la orientación estaría a cargo de una asociación privada hipotética. Eso es distinto de administrar un centro o recibir fondos del gobierno. Cada institución que llegue a participar tendría que definir sus responsabilidades y las reglas de protección de datos que le correspondan.

### Una comparación concreta de los dos enfoques

La sección Proyecto de ambas aplicaciones compara el financiamiento del mismo servicio, con una capacidad de referencia de 117 lugares. La asociación que orientaría a las familias y las instituciones que financiarían un centro tienen papeles distintos.

Para el caso central se propone financiar la operación con 100% público, o con 75% público y 25% repartido entre 40 empresas. La aportación anual fija aproximada de cada empresa sería {comparacion['escenarios'][1]['cifras']['aporte_por_empresa']}. Todos estos porcentajes y cantidades de empresas son supuestos; no hay presupuesto aprobado ni empresas comprometidas.

Se prepararon tres perfiles: favorable, central y adverso. Cambian ocupación, gasto y cantidad de empresas; los presupuestos públicos y la aportación por empresa permanecen fijos al nivel del caso central. Se informa cuánto dinero faltaría o sobraría, sin convertirlo en plazas o ahorros reales. Los perfiles no tienen probabilidades asignadas y no permiten aislar la causa de un cambio porque modifican varios factores a la vez.

**Conclusión:** {comparacion['conclusion']}

La ficha separada incluye las cifras de los tres perfiles, los supuestos, un guion de exposición y ejemplos de las solicitudes ficticias del algoritmo. Los cinco lugares de ese ejercicio de búsqueda no son una estimación de ocupación del centro financiero de 117 lugares.

Ficha: https://proyecto-cuidado-21dcb.web.app/entrega/DEMOSTRACION_ENFOQUES.pdf

## 3. Programa social propuesto: orientación informada en Iztapalapa

**Objetivo:** ayudar a una persona adulta a encontrar opciones documentadas de cuidado infantil y saber qué información debe confirmar directamente con el centro elegido.

**Población prevista:** personas adultas cuidadoras que residan en Iztapalapa y busquen información sobre servicios para niñas y niños de 0 a 5 años. Este rango define la propuesta de orientación; no se obtiene sumando los grupos de edad de los hallazgos anteriores.

**Reglas de acceso:** orientación gratuita y voluntaria. No se condicionaría al empleador, al ingreso ni a que una empresa aporte recursos. Si no fuera posible atender todas las consultas, habría que acordar turnos transparentes y alternativas de atención antes de iniciar.

**Cómo funcionaría:** la persona consulta información por zona, servicio y horario; recibe opciones con sus fuentes y límites; después contacta directamente al centro. El centro decide requisitos de inscripción y confirma disponibilidad. El Observatorio no promete plazas, no crea reservas y no recibe expedientes de salud.

**Quién haría cada tarea:** el equipo académico prepara datos y herramientas. La asociación hipotética organizaría la orientación y atendería los derechos de privacidad. Los centros confirmarían su información y gestionarían su propia admisión. Las instituciones públicas y empresas tendrían funciones solo si existieran acuerdos. Actualmente no se atribuye participación efectiva a esos actores externos.

**Etapa académica:** se propone organizar cuatro semanas de revisión de fuentes, ejemplos simulados, recorridos internos de la aplicación y documentación. Es un plan de trabajo; no se presenta como cuatro semanas ya realizadas ni como una prueba con familias.

**Posible prueba futura:** se plantea explorar la orientación con hasta 20 personas adultas voluntarias durante seis semanas. Es una decisión de diseño para mantener un alcance pequeño, sujeta a acuerdos, responsable legal, contacto atendido y protección de datos. Ese tamaño no serviría para afirmar un impacto en toda la población.

**Recursos:** la demostración utiliza el trabajo del equipo, datos preparados, Firebase Hosting y Streamlit gratuitos. Orientar a familias de manera real requeriría además tiempo de atención, actualización y controles. Los servicios gratuitos pueden pausarse por inactividad o al agotar su cuota.

**Riesgos principales:** información desactualizada, confundir una recomendación con una plaza, excluir a familias por su empleador, tratar datos innecesarios o depender del orden de llegada. Para reducirlos se proponen fechas visibles, advertencias claras, acceso transparente y revisión de las reglas de recomendación.

### Cómo se evaluaría el programa

'''
    texto+=tabla(['Qué revisar','Cómo comprobarlo','Qué sabemos hoy'],[
        ('Información confiable','Revisar que cada ficha utilizada indique fuente, fecha o advertencia de falta de fecha','Hay un directorio; falta confirmar de forma periódica su información'),
        ('Lugares disponibles','Contar sedes con número de lugares libres y fecha de corte','Ninguna de las 42 sedes de Iztapalapa reúne esa información en el directorio'),
        ('Funcionamiento de las reglas','Comprobar horarios, tipo de servicio, distancia y capacidad en ejemplos simulados','Se evaluaron 114 casos'),
        ('Comprensión de la orientación','Pedir que una persona explique la diferencia entre horario, capacidad y lugar libre','Evaluación con participantes pendiente'),
        ('Atención de consultas','Registrar consultas respondidas, tiempo de respuesta y cierre','No hay resultados de un piloto real'),
        ('Efectos en cuidado o empleo','Diseñar seguimiento y una comparación que permita evaluar la intervención','No se han medido esos efectos'),
    ])
    texto+=f'''
## 4. De dónde salen los costos

Evalúa CDMX presenta una propuesta para Iztapalapa con 41 centros y un costo de operación anual de 562.58 millones de pesos mexicanos, a precios de 2024. Es una estimación de la fuente y no un presupuesto autorizado.

Los cálculos del proyecto se pueden seguir así:

1. **Promedio por centro:** dividir 562.58 millones entre 41 da aproximadamente {pesos(costos['costo_base_centro'])} por centro al año, a precios de 2024.
2. **Referencia de precios:** el Índice Nacional de Precios al Consumidor, que publica INEGI, fue 137.949 en diciembre de 2024 y 147.026 en octubre de 2026. Dividir el segundo entre el primero da un factor cercano a 1.0658. Ese factor se usa para expresar el costo en una referencia de precios más reciente.
3. **Costo actualizado de ejemplo:** multiplicar el promedio por ese factor da aproximadamente {pesos(costos['costo_actualizado_centro'])}, es decir, 14.62 millones por centro al año.
4. **Costo por lugar:** si se ocupan los 117 lugares del centro tipo propuesto por la fuente, dividir el costo entre 117 da aproximadamente {pesos(costos['costo_plaza_ocupacion_plena'])} por lugar al año. No es una cuota para las familias.
5. **Reparto hipotético:** si las empresas aportaran el 25% del costo y participaran 40, cada una aportaría aproximadamente {pesos(costos['reparto_25_pct_40_empresas']['aporte_por_empresa'])} al año. No hay 40 empresas inscritas ni una aportación comprometida.

**Aclaraciones importantes:** la fuente dice precios de 2024, pero no precisa el mes. Usar diciembre es una elección del ejercicio, no un dato confirmado por Evalúa. El índice general de precios tampoco refleja exclusivamente los costos del cuidado. Los resultados no incluyen la obra y no son una cotización. Aunque se muestre el cálculo a centavos, la cifra original está redondeada: no tiene esa precisión presupuestaria.

Se probaron 27 combinaciones para observar qué pasa si el costo cambia y si varían la proporción empresarial y el número de empresas. Son ejemplos para comparar posibilidades, no una predicción ni una prueba de que las empresas quieran participar.

### Cómo interpretar la comparación empresarial

Grupo Bolsa Mexicana de Valores (BMV) reportó un costo promedio de $33,934 por contratación en 2025. El proyecto usa ese dato para comparar tamaños de gastos. No representa el costo de reemplazo de cualquier empresa ni demuestra cuántas bajas evitaría un apoyo de cuidado.

Las cifras de nómina de los simuladores también son ejercicios. El Impuesto sobre Nóminas es un impuesto; los pagos al IMSS (seguridad social) y al Infonavit (vivienda) son aportaciones. Sumarlos no demuestra ingresos adicionales del gobierno causados por este proyecto.

## 5. Cómo comprobamos las reglas de recomendación

La búsqueda usa reglas sobre tipo de servicio, días, horario, distancia y lugares disponibles. Las pruebas se hicieron con solicitudes y centros inventados para el ejercicio; no son familias o plazas reales.

Se ejecutaron 114 casos. En 14 se prepararon cambios concretos y, en otros 100, se cambió el orden de las mismas solicitudes para observar si variaba el resultado.

'''
    etiquetas=[('base','Caso inicial'),('radio_0.15','Distancia máxima de 150 metros'),('radio_0.75','Distancia máxima de 750 metros'),('horario_reducido','Los centros cierran antes del horario solicitado'),('capacidad_2','Solo hay dos lugares'),('capacidad_10','Hay diez lugares')]
    texto+=tabla(['Prueba','Solicitudes de ejemplo','Solicitudes que reciben una recomendación'],[(etiqueta,casos[k]['solicitudes'],casos[k]['recomendadas']) for k,etiqueta in etiquetas])
    texto+=f'''
En el caso inicial se recomiendan opciones a 5 de 11 solicitudes. Las demás quedan sin recomendación por horario, tipo de servicio, distancia o falta de lugares. Tener un lugar teórico disponible no basta si no coincide con los otros requisitos.

### El orden puede cambiar quién recibe la recomendación

En las 100 pruebas que cambiaron el orden, se mantuvo la cantidad de cinco recomendaciones. Sin embargo, en {evaluacion['permutaciones']['ordenes_con_distintos_ganadores']} de esas pruebas cambió el conjunto de solicitudes elegidas. Este resultado pertenece a estos ejemplos; no es una predicción sobre todas las familias.

Para explicar una limitación se construyó un ejemplo pequeño:

- El centro A atiende de 08:00 a 18:00 y el centro B, de 08:00 a 12:00. Cada uno tiene un lugar.
- La primera solicitud necesita atención de 09:00 a 11:00 y puede usar cualquiera de los dos centros; está más cerca de A.
- La segunda necesita atención de 13:00 a 14:00 y solo puede usar A.

Si se atiende primero la primera solicitud, ocupa A y la segunda queda sin lugar. Si se atiende primero la segunda, esta usa A y la primera puede usar B. Así se obtienen dos recomendaciones en vez de una.

Se utilizó además un procedimiento de comparación que busca recomendar lugares al mayor número posible de solicitudes, respetando las mismas condiciones. Sirve para comprobar si la regla de atender en secuencia deja opciones sin aprovechar. No decide por sí mismo quién debería tener prioridad social.

**Decisión propuesta:** conservar la herramienta como demostración y definir reglas de atención transparentes antes de operar con personas. Las pruebas no encontraron recomendaciones que excedieran los lugares o incumplieran las condiciones revisadas, pero eso no acredita disponibilidad real ni demuestra que el orden sea justo para todos.

![Comparación de resultados en ejemplos simulados](FIGURA_EVALUACION.png)

La gráfica compara el método actual con el mayor número de recomendaciones posible en cada ejemplo. Los últimos dos ejemplos tienen dos solicitudes; los anteriores tienen once. Los porcentajes no representan la atención real de Iztapalapa.

## 6. Dónde se utiliza la ciencia de datos

El trabajo sigue una secuencia: reunir fuentes, revisar su calidad, preparar los datos, comparar territorios, explicar resultados y probar reglas y escenarios. Los mapas muestran diferencias territoriales; los cálculos de costos permiten discutir supuestos; las pruebas de recomendación muestran qué funciona y dónde hay límites.

El proyecto no presenta un sistema de inteligencia artificial entrenado con familias. Su aportación actual es convertir información dispersa en evidencia que otras personas puedan revisar y usar para discutir decisiones.

La protección de datos también forma parte del trabajo: el directorio público muestra información institucional, los ejemplos se identifican como simulados y el aviso distingue la consulta actual de un posible servicio futuro con datos personales.

## 7. Qué podemos afirmar en la entrega

Podemos mostrar aplicaciones publicadas, datos de las 16 alcaldías, un directorio con fuentes, tres hallazgos, una propuesta social, costos explicados y pruebas de las reglas de recomendación.

Para sostener que el programa mejora el acceso, libera tiempo o reduce la rotación laboral haría falta una prueba autorizada con participantes y una evaluación diseñada para esas preguntas. Tampoco se declara una alianza institucional firmada ni una revisión jurídica completa.

### Recorrido sugerido para la exposición

1. Mostrar la pregunta: ¿cómo puede la información ayudar a orientar el cuidado infantil en Iztapalapa?
2. Abrir una ficha del mapa y explicar su fuente y año.
3. Presentar los tres hallazgos y la decisión asociada a cada uno.
4. Explicar el programa propuesto y quién tendría cada responsabilidad.
5. Cambiar un supuesto del costo para mostrar cómo varía el resultado.
6. Ejecutar una búsqueda simulada y explicar por qué recomienda o rechaza una opción.
7. Mostrar el ejemplo donde cambiar el orden modifica el resultado.
8. Abrir privacidad y cerrar con lo que falta comprobar antes de trabajar con familias reales.

## 8. Dónde consultar las fuentes

Algunos informes incluyen portada y páginas iniciales. Por eso el número que aparece escrito en una página puede ser distinto del número que muestra el visor del PDF. A continuación se indican ambos cuando es necesario.

'''
    for s in fuentes:
        ubicaciones=[]
        for p in s['paginas']:
            if p['impresa'].split('/')[0]==str(p['pdf']):ubicaciones.append(f"página {p['pdf']}")
            else:ubicaciones.append(f"página {p['impresa']} del informe, que corresponde a la página {p['pdf']} del visor del PDF")
        texto+=f"- **{s['institucion']}: {s['titulo']}.** Consultar "+'; '.join(ubicaciones)+f". {s['url']}\n"
    texto+='''
- **INEGI: Censo de Población y Vivienda 2020, población de 0 a 4 años.** Es una base de datos digital, no un informe con páginas. Su preparación se detalla en el anexo técnico. https://www.inegi.org.mx/contenidos/programas/ccpv/2020/datosabiertos/iter/iter_00_cpv2020_csv.zip
- **Directorio institucional del proyecto.** Cada ficha conserva la fuente y el periodo disponible. El anexo identifica los archivos y explica el recuento de sedes.

## Para una revisión especializada

El anexo técnico separado conserva códigos de columnas, nombres de archivos, fórmulas, métodos de comparación y datos de las pruebas. No es necesario conocer esos códigos para leer este informe; permiten a otra persona revisar y repetir los cálculos.

Anexo técnico: https://proyecto-cuidado-21dcb.web.app/entrega/ANEXO_TECNICO.pdf
'''
    (carpeta/'CIERRE_ACADEMICO.md').write_text(texto,encoding='utf8')


if __name__=='__main__':redactar()
