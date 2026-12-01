#!/usr/bin/env python3
"""Genera el informe de entrega en Markdown, Word y PDF, sin modificar las apps.
Ejecutar con Python que tenga python-docx y reportlab disponibles.
"""
from pathlib import Path
from decimal import Decimal, ROUND_CEILING
import hashlib
import json
from html import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/entrega/cierre_final'
STEM = 'INFORME_FINAL_INTEGRAL'
DATE = '1 de diciembre de 2026'

def read(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))

def money(value):
    return f'${Decimal(str(value)):,.2f}'

cost = read('data/analisis_cierre/costos_calculados.json')
comparison = read('cliente_flutter/assets/data/comparacion_enfoques.json')
audit = read('data/auditoria/cotejo_cinco_fichas.json')
quality = read('cliente_flutter/assets/data/calidad_directorio.json')
territories = read('cliente_flutter/assets/data/alcaldias.json')
eval_data = read('data/evaluacion_algoritmo/evaluacion.json')
sources = read('data/analisis_cierre/fuentes_verificadas.json')
D = Decimal
C = D(cost['costo_actualizado_centro'])
P = D(cost['reparto_25_pct_40_empresas']['aporte_publico'])
A = D(cost['reparto_25_pct_40_empresas']['aporte_por_empresa'])
assert abs(C - D('562580000') / 41 * D('147.026') / D('137.949')) < D('.000001')
assert eval_data['numero_casos'] == 114
assert len(audit['fichas']) == 5
for scenario in comparison['escenarios']:
    v = scenario['valores']
    minimum = max(0, int(((D(v['costo_anual']) - P) / A).to_integral_value(rounding=ROUND_CEILING)))
    assert minimum == v['empresas_equilibrio']

# Un único contenido para los tres formatos; cada sección empieza en página nueva.
sections = []
def section(title, subtitle=None):
    blocks = []
    sections.append((title, subtitle, blocks))
    return blocks

def p(b, text): b.append(('p', text))
def h(b, text): b.append(('h', text))
def table(b, headers, rows): b.append(('table', (headers, rows)))

b = section('Resumen ejecutivo', 'Qué se investigó, qué se propone y qué se puede defender')
p(b, 'El Observatorio de Economía del Cuidado CDMX es una demostración académica que organiza información territorial y de servicios de cuidado, permite explorar escenarios financieros y evalúa un procedimiento de compatibilidad con solicitudes ficticias. Su contribución es convertir datos dispersos en decisiones explicables, con fuentes, periodos y límites visibles.')
p(b, 'La propuesta se concentra en orientación infantil para Iztapalapa. No se presenta como una guardería en operación, un sistema de inscripción ni una plataforma que confirme lugares disponibles. El portal está publicado; la prestación de orientación con familias, la apertura de centros y la colaboración financiera son propuestas futuras.')
table(b, ['Resultado principal', 'Interpretación para la decisión'], [
 ('5.5% frente a 10.7%', 'Cobertura pública reportada para población de 0 a 2 años en 2023: Iztapalapa y CDMX. Justifica revisar la cobertura territorial [1].'),
 ('103,148 niñas y niños', 'Población de 0 a 4 años en Iztapalapa, Censo 2020: 21.49% del total de ese grupo en CDMX. Justifica un territorio de alcance amplio [6].'),
 ('37 de 42 sedes con horario', 'El directorio de Iztapalapa tiene información incompleta; ninguna sede incorpora vacantes con fecha. La primera acción es confirmar información [8].'),
 (money(C) + ' anuales', 'Referencia analítica para operar un centro tipo de 117 lugares, actualizada con INPC a octubre de 2026. No es el precio del portal ni inversión inicial [1–4].'),
 ('24 / 40 / 64 empresas', 'Umbrales hipotéticos de equilibrio en los escenarios favorable, central y adverso; no son empresas comprometidas [9].')])
p(b, 'Conclusión: los enfoques público y de colaboración empresarial pueden compararse sobre el mismo servicio. La colaboración redistribuye quién paga, pero no reduce por sí misma el costo. El interés empresarial se analiza con escenarios de rotación e intervención, sin afirmar ahorros causales. La evidencia disponible apoya una propuesta de factibilidad y un prototipo funcional; todavía no prueba impacto social o rentabilidad.')

b = section('1. Alcance y método', 'La ciencia de datos que utiliza el proyecto')
p(b, 'Pregunta de trabajo: ¿cómo apoyar decisiones informadas sobre cuidado infantil y mostrar las condiciones financieras de una propuesta pública y otra con participación empresarial, conservando el mismo servicio de referencia?')
table(b, ['Etapa', 'Trabajo realizado y producto'], [
 ('Obtención', 'Datos abiertos del Censo 2020; diagnósticos de Evalúa; índices de precios; documentos institucionales; informe empresarial. Se conserva la procedencia.'),
 ('Preparación', 'Agregación a 16 alcaldías, control de duplicación de totales censales y normalización del directorio. Se distingue información faltante de cero.'),
 ('Descripción', 'Comparación territorial, proporciones de población infantil, cobertura institucional histórica y completitud de campos del directorio.'),
 ('Modelado', 'Actualización monetaria, escenarios de financiamiento, punto de equilibrio empresarial y compatibilidad por servicio, horario, radio y cupo.'),
 ('Evaluación', '114 casos sintéticos del algoritmo, contraste con una referencia de máxima asignación y sensibilidad al orden de llegada; cotejo de cinco fichas.'),
 ('Comunicación', 'Dos aplicaciones publicadas, exportaciones CSV, aviso dentro de la aplicación y documentación reproducible.')])
h(b, 'Cómo se distingue la evidencia')
p(b, 'Dato publicado: cifra atribuida a una institución, población y año. Dato derivado: cálculo propio reproducible sobre esos insumos. Supuesto: valor elegido por el equipo para explorar un escenario. Resultado técnico: comportamiento observado en pruebas del software. Propuesta futura: actividad todavía no ejecutada. Estas categorías no se intercambian.')
p(b, 'No se entrenó un modelo predictivo de impacto ni se infirió una relación causal entre cuidado y retención. La ciencia de datos aplicada es descriptiva, territorial, algorítmica y de simulación. Los casos sintéticos permiten comprobar reglas; no sustituyen observaciones de familias o empresas.')
p(b, 'Las fuentes tienen fechas y universos distintos. No se suman población de 0 a 2 años de 2023 y población de 0 a 4 de 2020, ni se presenta su combinación como demanda de 2026. Las referencias entre corchetes se desarrollan en la bibliografía; en los PDF se indica tanto la página del informe como la que muestra el visor cuando difieren.')

b = section('2. Tres hallazgos y su decisión asociada', 'Cifra + fuente + población + limitación + acción')
h(b, 'Hallazgo 1. Cobertura pública inferior al promedio de la ciudad')
p(b, 'Cifra: 5.5% en Iztapalapa frente a 10.7% en CDMX, diferencia de 5.2 puntos porcentuales. Fuente y periodo: Evalúa, información de 2023; página 99 del informe, 101 en el visor del PDF [1]. Población: niñas y niños de 0 a 2 años, CACI públicos de jornada completa, sin preescolar. El cuadro reporta 48 establecimientos, matrícula de 3,164 y población de referencia de 57,907 en Iztapalapa.')
p(b, 'Limitación: no cubre todas las modalidades públicas y privadas ni mide demanda efectiva. Los porcentajes publicados están redondeados; la diferencia conserva esa limitación. Iztapalapa no es la alcaldía con el porcentaje más bajo: Milpa Alta reporta 2.9%. Acción: elegir Iztapalapa como caso de revisión de cobertura y coordinación, sin llamar “familias desatendidas” al porcentaje restante.')
h(b, 'Hallazgo 2. Alto volumen de población infantil')
p(b, 'Cifra: 103,148 habitantes de 0 a 4 años en Iztapalapa, de 479,904 en CDMX; 21.49% y primer lugar por volumen absoluto en los datos preparados. Fuente y año: Censo de Población y Vivienda 2020, resultados por localidad del INEGI [6]. Población: residentes de 0 a 4 años, agregados por alcaldía sin duplicar los registros de totales.')
p(b, 'Limitación: población residente no equivale a solicitudes, lugares requeridos o población actual. El indicador no se combina con la cobertura de 0 a 2 años de 2023. Acción: delimitar un territorio con alcance potencial amplio para orientación; no afirmar que este criterio por sí solo identifica la prioridad óptima.')
h(b, 'Hallazgo 3. El problema también es de información')
p(b, 'Cifra: 42 sedes documentadas en Iztapalapa; 37 con horario, equivalentes a 88.1%, y 5 sin horario incorporado. Ninguna tiene vacantes con fecha de corte en el directorio. Fuente: compilación institucional multianual del proyecto [8]; unidad de análisis: sedes, no personas.')
p(b, 'Limitación: cero registros de vacantes significa información no disponible, no cero lugares. Las 42 sedes compiladas y los 48 establecimientos del indicador de 2023 pertenecen a universos distintos. Acción: confirmar horarios y disponibilidad fechada antes de orientar, y mostrar “por confirmar” cuando falte información.')

b = section('3. Territorio y calidad de la información', 'Comparar sin confundir disponibilidad con infraestructura')
rows=[]
for name in ['Iztapalapa','Cuauhtémoc']:
    t=next(t for t in territories if t['alcaldia']==name)
    q=quality['territorios'][name]
    rows.append((name, f"{t['poblacion_total']:,}", f"{t['poblacion_0_4']:,}", f"{q['con_horario']} de {q['sedes']}"))
table(b, ['Alcaldía', 'Población total, 2020', 'Población 0–4, 2020', 'Sedes con horario'], rows)
p(b, 'La comparación usa el mismo año y grupo de edad para las cifras demográficas [6]. Los horarios corresponden a una compilación de fuentes de diferentes años [8]. No se calcula cobertura de 2020 dividiendo esa compilación de sedes entre la población; tampoco se infiere que una alcaldía tenga mejor servicio porque tenga más campos completos.')
table(b, ['Campo del directorio', 'Total compilado CDMX', 'Iztapalapa'], [
 ('Sedes documentadas', '356', '42'), ('Horario incorporado', '145 de 356 (40.7%)', '37 de 42 (88.1%)'),
 ('Capacidad exacta incorporada', '88 de 356 (24.7%)', '28 de 42 (66.7%)'), ('Vacantes con fecha de corte', '0 registros', '0 registros')])
p(b, 'Son métricas de información incorporada, no calificaciones del servicio. Existen además cinco registros con capacidad expresada como rango o tope en la compilación general, que no se suman como capacidad exacta. Una capacidad histórica no es una vacante actual. La revisión reciente de cinco fichas cotejó nombre, domicilio y horario; no verificó las cifras de capacidad procedentes de otros documentos.')
h(b, 'Qué representan las ubicaciones')
p(b, 'Los domicilios describen instalaciones institucionales documentadas. No son nuevas sedes abiertas por el proyecto ni domicilios de familias. El cotejo no valida coordenadas, rutas, tiempos de traslado, seguridad, accesibilidad, horarios actuales o admisión. Las distancias geográficas de los ejemplos no equivalen a minutos de viaje.')
p(b, 'Prioridad de actualización: registrar fuente y año por campo; confirmar si el servicio sigue operando; obtener horario y edades vigentes; solicitar disponibilidad y fecha; confirmar accesibilidad y apoyos. La información debe quedar atribuida al centro y a un corte temporal.')

for idx, group in enumerate([audit['fichas'][:3], audit['fichas'][3:]]):
    b = section(f'4.{idx+1}. Ubicaciones revisadas', 'Cotejo: 1 de diciembre de 2026 · Datos originales: 2020')
    p(b, 'Fuente común: respuesta institucional alojada en el Congreso de la Ciudad de México [7]. Muestra intencional de una misma red de Iztapalapa, no representativa de todos los centros. Se revisaron el PDF, su texto y sus páginas renderizadas; no se llamó ni se visitó a las sedes.')
    for item in group:
        h(b,item['nombre'])
        p(b, 'Domicilio documentado: '+item['domicilio']+'.')
        p(b, 'Horario documentado: '+item['horario'] + (f"; adicional: {item['horario_extra']}" if item.get('horario_extra') else '') + f". Ubicación en la fuente: página {item['pagina_pdf']} del PDF, fila {item['fila_directorio']} del directorio.")
        p(b, 'Resultado: '+item['resultado']+'. '+item['nota_capacidad'])
    p(b, 'Para todas estas sedes: no se acreditan operación actual, vacantes, capacidad vigente, edades, accesibilidad ni coordenadas. Antes de acudir hay que confirmar directamente. El documento contiene nombres del personal que no se reproducen aquí. En Yunuén se conserva el nombre del directorio y se registra que la fuente escribe “Yunúen”; no se trata como una sede adicional.')
    if idx==1:
        p(b, 'Otras comprobaciones intentadas: el enlace de guarderías IMSS respondió con una página HTML de error, aunque su estado HTTP fue 200; el padrón DIF respondió 503. No aportan una verificación documental utilizable en este cierre y no demuestran cierre de centros. Las capacidades de otras fuentes de 2023 no fueron recotejadas en esta auditoría.')

b = section('5. Justificación del enfoque público', 'Derecho al cuidado, planeación territorial y acceso transparente')
p(b, 'La justificación pública es atender un problema de acceso a información y de coordinación que afecta a personas cuidadoras, con especial atención a las desigualdades de género y territoriales. Los tres hallazgos permiten proponer Iztapalapa como caso de trabajo; no autorizan concluir cuántos centros hacen falta hoy ni quién obtendría una plaza.')
p(b, 'Programa propuesto: “Orientación informada para el cuidado infantil en Iztapalapa”. Objetivo: que una persona adulta identifique opciones documentadas y sepa qué confirmar directamente con cada centro. Población de diseño: personas adultas cuidadoras de Iztapalapa que buscan servicios para niñas y niños de 0 a 5 años. Ese rango no se estima sumando los dos indicadores históricos de edades diferentes.')
table(b, ['Componente', 'Diseño propuesto'], [
 ('Acceso', 'Orientación voluntaria y gratuita, sin condición de empleador, afiliación, ingreso, aporte empresarial o diagnóstico.'),
 ('Actividades', 'Actualizar fichas, mostrar opciones y límites, explorar compatibilidad ficticia y facilitar contacto directo con el centro; no reservar lugares.'),
 ('Actores', 'Equipo académico; eventual responsable de orientación; centros e instituciones dentro de sus atribuciones. No hay convenios acreditados.'),
 ('Recursos', 'Mantenimiento, horas de orientación, formación, canal institucional, actualización, privacidad y seguimiento. Presupuesto operativo pendiente.'),
 ('Indicadores', 'Trazabilidad de fichas; información con fecha; comprensión de límites; orientaciones cerradas y tiempo de respuesta, estos últimos solo en un futuro piloto.'),
 ('Riesgos', 'Información antigua, confusión con reservas, barreras de acceso, asignación sensible al orden, exposición de datos e interrupción del alojamiento.')])
p(b, 'Teoría de cambio: información trazable y comprensible → mejor conocimiento de opciones → contacto informado. El segundo paso y cualquier mejora de acceso o empleo requieren medición futura. No se ejecutó un piloto con familias. Una fase exploratoria de hasta 20 personas adultas durante seis semanas es solo un diseño acotado, sujeto a responsable efectivo, revisión jurídica, canal atendido y controles; no es una muestra validada estadísticamente [10].')
p(b, 'El ejercicio de financiamiento 100% público pregunta si un presupuesto fijo cubriría el costo anual del centro tipo. No representa una asignación presupuestaria, una nueva instalación pública o una evaluación de gestión pública frente a privada.')

b = section('6. Justificación del enfoque privado y de colaboración', 'Sostenibilidad e interés empresarial sujetos a prueba')
p(b, 'El enfoque privado tiene dos dimensiones distintas: una asociación privada hipotética que podría operar orientación y una participación empresarial en el financiamiento de un servicio infantil. El régimen del operador no determina automáticamente quién financia. El escenario mixto no crea una asociación público-privada formal ni acredita una entidad constituida.')
p(b, 'La hipótesis empresarial es que dificultades de cuidado podrían relacionarse con ausentismo o salidas laborales y que una intervención podría tener valor. El proyecto no ha medido esa relación en empresas de Iztapalapa. Por eso la herramienta calcula condiciones de equilibrio a partir de valores declarados o sintéticos y también muestra efecto cero y costos no recuperables.')
h(b, 'Antecedente real cotejado: Grupo BMV')
p(b, 'El Informe Anual Integrado 2025 reporta una Sala de Lactancia entre las instalaciones y beneficios adaptados a necesidades de las mujeres (página 198). Es un ejemplo publicado de apoyo relacionado con cuidados dentro de una empresa [5]. No acredita reducción de rotación ni disposición a financiar nuestra propuesta.')
p(b, 'En la página 184 del mismo informe se reportan 127 vacantes cubiertas, con 91 contrataciones externas y 36 movimientos internos, y un costo promedio de contratación de $33,934. Es una referencia del sector financiero de 2025, no un costo universal de reemplazo ni ahorro observado del proyecto. No se intercambia con el costo sintético de $30,800 por baja del ejemplo del simulador.')
h(b, 'Qué justifica comparar y qué falta demostrar')
p(b, 'Comparar aportaciones permite discutir sostenibilidad y riesgo de retiro empresarial. Un esquema central de 75% público y 25% empresarial se eligió para explorar una alternativa, sin evidencia de que sea el reparto óptimo. El número de empresas, su capacidad de pago y el efecto laboral requieren entrevistas, acuerdos, presupuesto y seguimiento propios.')
p(b, 'Condiciones propuestas: que las aportaciones no condicionen el acceso de las familias, que no se transfieran expedientes personales a empleadores, que existan obligaciones claras y una previsión ante retiro de aportantes. Las empresas solo recibirían información agregada apropiada o resultados sintéticos. No se afirma superioridad de operación privada ni rentabilidad demostrada.')

b = section('7. Justificación del dinero y de los cálculos', 'Tres presupuestos distintos y una referencia reproducible')
table(b, ['Objeto', 'Qué se conoce', 'Qué falta'], [
 ('Portal académico', 'Firebase Hosting y Streamlit gratuitos utilizados, sin nueva facturación vinculada.', 'Valorar horas de trabajo, actualización, mantenimiento y continuidad ante cuotas.'),
 ('Orientación social', 'Actividades y recursos descritos en la ficha del programa.', 'Cantidad de horas, personal, canal, controles y presupuesto operativo real.'),
 ('Centro infantil de referencia', money(C)+' al año como estimación analítica de operación.', 'Obra, terreno, adecuaciones e inversión inicial; cotizaciones locales y validación del servicio.')])
p(b, 'El punto de partida no es una cifra inventada por el equipo: Evalúa propone 41 nuevos centros en Iztapalapa, una población potencial de 67,146 de 0 a 5 años y un costo operativo conjunto de $562.58 millones anuales a precios de 2024. La referencia corresponde a un centro tipo de 117 lugares y excluye obra. Está en la página 144 del informe, 146 del visor [1], y se corrobora en la página 34 de la opinión presupuestaria [2]. Es una propuesta técnica, no presupuesto aprobado ni demanda actual medida.')
table(b, ['Paso', 'Fórmula y resultado'], [
 ('1. Operación anual por centro', '$562,580,000 ÷ 41 = '+money(cost['costo_base_centro'])+' a precios de 2024.'),
 ('2. Actualización monetaria', 'INPC octubre 2026 ÷ INPC diciembre 2024 = 147.026 ÷ 137.949 = 1.06579968; incremento aproximado de 6.58% [3, 4].'),
 ('3. Referencia actualizada', money(cost['costo_base_centro'])+' × 1.06579968 = '+money(C)+' al año.'),
 ('4. A ocupación completa', money(C)+' ÷ 117 = '+money(cost['costo_plaza_ocupacion_plena'])+' anuales por lugar ocupado.')])
p(b, 'El mes de diciembre de 2024 es una convención del equipo: Evalúa indica precios de 2024 sin precisar mes. Se usa un índice general, no uno específico de cuidados. Los montos originales están redondeados; mostrar centavos permite reconstruir el cálculo, pero no significa precisión presupuestaria. Se calculó con decimales completos y se redondeó al presentar.')
p(b, 'No hay una cifra sustentada de inversión inicial total. Se necesita valorar terreno o renta, construcción o adaptación, equipamiento, permisos, personal y prestaciones, seguros, reservas y apoyos de accesibilidad, distinguiendo partidas ya incluidas en operación para evitar doble conteo. Tampoco se presupuestó atención especializada. El importe anual no debe anunciarse como costo completo de abrir un centro.')

b = section('8. Financiamiento y escenarios de los dos enfoques', 'El servicio es el mismo; cambia quién aporta y cuánto cuesta')
p(b, 'Todos los importes son pesos mexicanos anuales. Capacidad teórica: 117 lugares. Se mantiene el servicio y la plantilla del centro de referencia; una menor ocupación no reduce automáticamente su gasto. Los perfiles son exploratorios, sin probabilidades ni calibración con cotizaciones, familias o encuestas empresariales [9].')
table(b, ['Variable', 'Favorable', 'Central', 'Adverso'], [
 ('Lugares ocupados', '117 (100%)', '99 (84.6%)', '82 (70.1%)'),
 ('Empresas supuestas', '60', '40', '20'), ('Variación de gasto', '−10%', '0%', '+15%'),
 *[(label, *[money(s['valores'][key]) for s in comparison['escenarios']]) for label,key in [('Costo del servicio','costo_anual'),('Costo por lugar ocupado','costo_por_ocupado')]],
 ('Financiación pública', *[money(s['valores']['publico']['financiamiento']) for s in comparison['escenarios']]),
 ('Financiación mixta', *[money(s['valores']['mixto']['financiamiento']) for s in comparison['escenarios']]),
 ('Faltante público', *[money(s['valores']['publico']['faltante']) for s in comparison['escenarios']]),
 ('Faltante mixto', *[money(s['valores']['mixto']['faltante']) for s in comparison['escenarios']]),
 ('Saldo positivo público', *[money(s['valores']['publico']['excedente']) for s in comparison['escenarios']]),
 ('Saldo positivo mixto', *[money(s['valores']['mixto']['excedente']) for s in comparison['escenarios']]),
 ('Mínimo de empresas', '24', '40', '64')])
p(b, 'Reglas: alternativa pública con presupuesto fijo de '+money(C)+'. Alternativa mixta con presupuesto público fijo de '+money(P)+' y cuota anual fija por empresa de '+money(A)+'. La cuota proviene del 25% del costo central dividido entre 40 empresas. El reparto 75/25 solo describe la base central; no se fuerza sobre el gasto de cada escenario.')
p(b, 'Umbral de empresas = redondear hacia arriba el mayor entre cero y (costo del perfil − presupuesto público mixto) ÷ cuota anual por empresa. Así se obtienen 24, 40 y 64. Son cantidades necesarias bajo las reglas del ejercicio; no predicen empresas dispuestas a participar.')
p(b, 'En el adverso, el faltante mixto de $4,021,691.11 se explica por $2,193,649.70 de gasto adicional más $1,828,041.41 de aportaciones que faltan respecto de 40 empresas. Con 20 supuestas y umbral de 64, harían falta 44 adicionales. Un saldo positivo es contabilidad del escenario, no ahorro observado ni autorización para gastarlo. Las variaciones simultáneas no permiten atribuir causalidad a una sola variable.')

b = section('9. Intervención empresarial y punto de equilibrio', 'Cómo evaluar una aportación sin prometer rendimiento')
p(b, 'El simulador empresarial distingue costo por baja, ahorro bruto hipotético y costo anual de la intervención. Un costo no informado queda como desconocido; no se convierte en cero. La reducción de bajas es una hipótesis que debe medirse, no un resultado del proyecto [11].')
table(b, ['Concepto', 'Regla'], [
 ('Costo por baja', 'Reclutamiento + capacitación + productividad durante vacante + traslado administrativo.'),
 ('Ahorro bruto supuesto', 'Bajas anuales × reducción supuesta / 100 × costo por baja.'),
 ('Beneficio neto', 'Ahorro bruto supuesto − costo anual de intervención, solo cuando se informa ese costo.'),
 ('Bajas evitadas de equilibrio', 'Costo anual de intervención ÷ costo por baja.'),
 ('Reducción de equilibrio', '100 × costo anual de intervención ÷ (bajas anuales × costo por baja).')])
h(b, 'Ejemplo reproducible y completamente sintético')
p(b, 'Escenario ESC_001: 25 personas empleadas y 2 bajas anuales. Componentes por baja: $6,000 + $4,500 + $16,800 + $3,500 = $30,800. Con reducción supuesta de 20%, las bajas evitadas esperadas son 0.4; esa fracción es una expectativa matemática, no una persona observada. El ahorro bruto sería $12,320.')
p(b, 'Si la intervención cuesta $10,000 al año: beneficio neto hipotético de $2,320; equilibrio en 0.3247 bajas evitadas esperadas, equivalente a 16.23% de las dos bajas de referencia. Si el efecto es cero, el resultado neto es −$10,000. Si la intervención cuesta $100,000, la reducción requerida es 162.34%: no se recupera mediante ese mecanismo bajo los supuestos.')
p(b, 'Un costo positivo sin bajas de referencia tampoco puede recuperarse por evitar bajas. Un costo explícitamente igual a cero produce umbral de cero, pero no demuestra ausencia de recursos. La cuota de financiar un centro y el presupuesto de una intervención de una empresa son objetos distintos; no deben mezclarse automáticamente.')
h(b, 'Qué significa el módulo B2G')
p(b, 'Estima flujos de nómina mediante sueldo mensual, meses, personas, días y tasas declaradas; usa el factor de salario base de cotización para los componentes que lo requieren. Distingue impuesto sobre nóminas y aportaciones IMSS/Infonavit. No son recaudación adicional causada por el proyecto, nómina validada ni asesoría fiscal. No se suman a los ahorros de B2B como beneficio causal.')

b = section('10. Evaluación del algoritmo de compatibilidad', 'Resultados sintéticos, restricciones y sensibilidad al orden')
p(b, 'El motor centros-v1 filtra por oferta marcada como verificada en el ejemplo, tipo de servicio, días, horario, radio geográfico y cupo; después elige cercanía y usa identificador para desempatar. La marca de verificación de ofertas sintéticas no acredita centros reales. Atiende las solicitudes en orden de entrada y consume un lugar para la ventana semanal completa. No reutiliza subturnos, no fija prioridad social y no determina admisión.')
table(b, ['Prueba', 'Resultado documentado'], [
 ('Casos ejecutados', '114: 14 controlados y 100 permutaciones de solicitudes, semilla 42.'),
 ('Caso base', '11 solicitudes, 5 lugares y 8 solicitudes compatibles antes de aplicar cupo; 5 recomendaciones.'),
 ('No recomendadas en base', '1 por tipo de servicio, 1 por horario, 1 por radio y 3 por cupo. Son motivos del filtro secuencial.'),
 ('100 permutaciones', 'Siempre 5 recomendaciones; los identificadores de ganadores cambian frente a base en 99 órdenes. Jaccard mínimo 0.25.'),
 ('Ejemplo mínimo de orden', 'Dos solicitudes: flexible primero obtiene 1 asignación; restringida primero obtiene 2. La referencia máxima puede asignar 2.'),
 ('Contraste de referencia', 'Comparación con máxima cardinalidad bajo las mismas restricciones; referencia comprobada exhaustivamente en 30 casos pequeños.'),
 ('Restricciones', 'Sin violaciones en los casos ejecutados; no se extrapola a toda solicitud futura.')])
p(b, 'Se variaron horarios, radio y capacidad. En ejemplos controlados: capacidad 10 permite 8 recomendaciones; capacidad 2 permite 2; capacidad cero permite cero. La comparación con una referencia que maximiza la cantidad de asignaciones permite detectar una limitación del procedimiento voraz: una elección local puede bloquear otra solicitud [12].')
p(b, 'Interpretación: el total de recomendaciones puede permanecer estable y cambiar quién recibe recomendación. El 99 de 100 corresponde a órdenes de un conjunto sintético fijo, no a una tasa de discriminación poblacional. Los motivos de rechazo no enumeran simultáneamente todas las incompatibilidades. No se midió justicia distributiva ni impacto real.')
p(b, 'Decisión: mantener el motor como demostración explicable, informar sus límites y estudiar criterios transparentes de prioridad y asignación antes de uso operativo. Las distancias son geográficas, no tiempos de traslado. La evaluación no acredita vacantes ni da derecho a un servicio.')

b = section('11. Inclusión, discapacidad y privacidad', 'Ampliar la comprensión sin cambiar el alcance ni captar salud')
h(b, 'Un contexto de cuidados más amplio')
p(b, 'Evalúa, con base en ENUT 2019, reporta 296,203 personas de 12 años o más en CDMX que cuidaban en su propio hogar a personas dependientes por discapacidad, según la definición de la fuente. De ellas, 209,335 eran mujeres y adolescentes: 70.7%; 86,868 eran hombres. Referencia: página 77 del informe, 79 del visor [1, 13].')
p(b, 'Se cuentan personas cuidadoras, no personas con discapacidad ni hogares. El dato incluye adolescentes de 12 a 17 años, es histórico para toda CDMX y no permite estimar Iztapalapa. No toda persona con discapacidad requiere cuidados y también puede ser cuidadora. No se suman universos de cuidado en hogar propio y otros hogares porque pueden superponerse.')
p(b, 'Decisión de alcance: reconocer la desigualdad y evitar exclusiones manteniendo la orientación infantil de 0 a 5 años. Antes de orientar se deben confirmar edades, acceso sin escalones, baños, comunicación y apoyos de personal. No se ofrece atención especializada ni se afirma accesibilidad del directorio. El costo infantil no incluye una valoración de adaptaciones o cuidado especializado.')
h(b, 'Tratamiento de datos y aviso versión 1.1')
p(b, 'La consulta pública permite acceder a información sin registro familiar ni geolocalización obligatoria. Los ejemplos de asignación son ficticios. El aviso completo se consulta dentro de la aplicación mediante un vínculo y permite regresar; los CSV conservan el papel de descarga de datos. No se obliga a descargar PDF para entender el servicio.')
p(b, 'En una orientación futura: folio, zona aproximada, rango de edad, servicio y horario; contacto solo cuando sea necesario responder. No se proponen nombres de menores, CURP, domicilio exacto del hogar, diagnósticos, expedientes médicos ni envío de información identificable a empleadores. La persona contacta directamente al centro.')
p(b, 'El aviso e informe corregidos son documentos de diseño: responsable y contacto efectivos siguen por formalizar antes de operación. La conservación propuesta es de 30 días posteriores al cierre y respaldos de hasta 90 días, sujeta a validación; no se presenta como control ya desplegado. Los proveedores de alojamiento pueden tratar metadatos técnicos. La publicación no certifica cumplimiento jurídico integral [14].')

b = section('12. Estado final, evaluación técnica y pendientes', 'Qué se entregó y qué todavía requiere evidencia propia')
p(b, 'Aplicaciones publicadas y comprobadas en el cierre técnico del 1 de diciembre de 2026: Firebase para la interfaz Flutter y Streamlit para búsqueda, escenarios y simuladores. La opción gratuita abre Streamlit desde Flutter sin necesitar una API de pago. La consulta puede estar sujeta a cuotas, suspensión o inactividad de los proveedores [15].')
p(b, 'Firebase: https://proyecto-cuidado-21dcb.web.app/\nStreamlit: https://observatorio-cuidado-cdmx-9tklh8utkwwfn6kgsjwtsf.streamlit.app/')
table(b, ['Evidencia de cierre', 'Resultado registrado'], [
 ('Verificación del código', '77 pruebas Python y 21 Flutter aprobadas; análisis Flutter sin incidencias; compilación web release correcta.'),
 ('Navegador', 'Recorridos a 360 y 1440 píxeles en ambas interfaces: privacidad y regreso, escenarios, umbrales, costos empresariales, CSV y calidad de fichas.'),
 ('Registros técnicos', '20 registros de tareas en Streamlit: 5 tareas × 2 anchos × local/público. No son 20 personas.'),
 ('Comprensión con personas', 'No realizada: 0 participantes. El recorrido técnico con casos institucionales no sustituye una prueba humana.'),
 ('Publicación', 'Artefactos públicos de Firebase contrastados con la compilación; Streamlit comprobado tras reinicio. Evidencia y hashes en VALIDACION.json.')])
p(b, 'El rediseño reduce la saturación: Proyecto conserva presentación y estado; Propuesta pública reúne diagnóstico y programa; Alianza reúne financiamiento; Mapa reúne sedes y calidad; Comparar reúne indicadores con denominadores; los simuladores conservan cálculos y límites. La investigación permanece documentada sin exigir su lectura completa en cada pantalla.')
h(b, 'Conclusión para la entrega')
p(b, 'La entrega demuestra integración de datos abiertos, análisis territorial, trazabilidad financiera, simulación de decisiones, evaluación de un algoritmo y comunicación mediante aplicaciones funcionales. La propuesta pública se sostiene en información y acceso transparente; la empresarial explora sostenibilidad con condiciones financieras explícitas. Ninguna acredita por sí sola nuevas plazas, ahorro, retorno o mejora causal del empleo.')
p(b, 'Para avanzar a operación: actualizar las sedes con confirmación fechada; constituir responsable y canal; presupuestar orientación e inversión inicial; acordar obligaciones y recursos; evaluar comprensión con personas y después acceso o efectos laborales con un diseño adecuado. Estos son pendientes materiales, no funcionalidades ya ejecutadas.')

b = section('13. Fuentes primarias y localización de cifras', 'Documentos cotejados y fuentes digitales utilizadas')
source_labels = [
 ('[1] Evalúa CDMX. Sistema de Cuidados 2023, informe final.', sources[0]['url'], 'Cobertura 2023: página 99 del informe / 101 del visor. Costo propuesto: 144 / 146. Discapacidad y personas cuidadoras ENUT 2019: 77 / 79. Los números de tabla solo son localizadores, no variables que deba interpretar la persona lectora.'),
 ('[2] Evalúa CDMX. Opinión técnica sobre presupuesto 2024–2025.', sources[1]['url'], 'Página 34: 41 centros y $562.58 millones anuales para Iztapalapa; propuesta, no presupuesto aprobado.'),
 ('[3] INEGI. INPC diciembre 2024, boletín 7/25, 9 enero 2025.', sources[2]['url'], 'Página 1: índice 137.949. Mes base elegido por el equipo para actualizar precios de 2024.'),
 ('[4] INEGI. INPC octubre 2026, boletín 684/26, 9 noviembre 2026.', sources[3]['url'], 'Página 1: índice 147.026. Fecha del precio actualizado: octubre de 2026.'),
 ('[5] Grupo BMV. Informe Anual Integrado 2025.', sources[4]['url'], 'Página 184: contratación y $33,934 de costo promedio; página 198: Sala de Lactancia. Autorreporte empresarial; no evaluación causal.'),
 ('[6] INEGI. Censo 2020, resultados por localidad.', 'https://www.inegi.org.mx/contenidos/programas/ccpv/2020/datosabiertos/iter/iter_00_cpv2020_csv.zip', 'Fuente digital sin página. Agregado preparado para 16 alcaldías; se usa población residente de 0 a 4 años.'),
 ('[7] Congreso CDMX. Respuesta institucional y directorio de CENDI, 2020.', audit['fuente_url'], 'Páginas 4 y 5 del PDF. Cotejo de cinco sedes el 1 de diciembre de 2026; no confirmación de servicio vigente.')]
for title,url,note in source_labels:
    h(b,title);p(b,note);b.append(('url',url))

b = section('14. Evidencia reproducible del proyecto', 'Archivos de respaldo para reconstruir la entrega')
p(b, 'Repositorio: https://github.com/MarlonVillegasmorales/observatorio-cuidado-cdmx. Los siguientes archivos identifican la versión de los datos y el método. Son fuentes internas derivadas; las instituciones originales y los periodos se citan en la sección anterior.')
for title,path,note in [
 ('[8] Directorio y completitud','cliente_flutter/assets/data/directorio_infantil.json; cliente_flutter/assets/data/calidad_directorio.json','Información por sede y métricas de campos; auditoría completa en docs/entrega/cierre_final/AUDITORIA_CINCO_FICHAS.md y .csv.'),
 ('[9] Cálculos financieros','data/analisis_cierre/insumos_costos.json; costos_calculados.json; supuestos_comparacion.json','Estos dos últimos archivos están en la misma carpeta. Resultados en docs/entrega/ESCENARIOS_ENFOQUES.csv y los tres CSV por escenario. Servicios en cuidado/services/costos.py y comparacion_enfoques.py.'),
 ('[10] Programa y hallazgos','docs/entrega/FICHA_PROGRAMA_SOCIAL.md; data/analisis_cierre/hallazgos.json','Objetivos, criterios, actividades, actores, indicadores y límites. Diseño futuro distinto de actividad ejecutada.'),
 ('[11] Simuladores','cuidado/services/simulador_b2b_b2g.py; data/processed/simulador_b2b_b2g_parametros.csv','30 escenarios sintéticos de partida. El costo anual se introduce explícitamente; no se trata como medición empresarial.'),
 ('[12] Evaluación de asignación','data/evaluacion_algoritmo/evaluacion.json; cuidado/services/evaluacion_matching.py','114 escenarios, semilla 42, motivos, ganadores, restricciones y referencia de máxima asignación.'),
 ('[13] Discapacidad','data/analisis_cierre/contexto_discapacidad.json','Dato histórico secundario de Evalúa basado en ENUT 2019; no se reconstruyeron microdatos ni intervalos de confianza.'),
 ('[14] Privacidad corregida','docs/privacidad/aviso-v1.1.md; docs/privacidad/informe-v1.1.md','Originales conservados en docs/privacidad/originales; los textos corregidos son diseño del escenario privado, sin certificación jurídica.'),
 ('[15] Publicación y revisión','docs/entrega/cierre_final/VALIDACION.json; ESTADO_Y_EVIDENCIA.md; RESULTADOS_RECORRIDO_TECNICO.csv','Los dos últimos están en la misma carpeta. Evidencia de pruebas, artefactos públicos y recorridos; código funcional publicado 2ee217c y cierre documentado hasta 7704185.')]:
    h(b,title);p(b,path);p(b,note)
p(b, 'Autoría de trabajo documentada: Marlon, integración; Karla, datos/GIS y aportación jurídica; Azael, simuladores y análisis empresarial. El informe consolida la evidencia existente y distingue trabajo realizado de propuestas. No se atribuyen convenios, validaciones institucionales ni participantes inexistentes.')

b = section('Anexo A. Otros antecedentes de la investigación', 'Referencias complementarias; no sostienen el presupuesto central')
p(b, 'La investigación conserva otras referencias usadas en las pantallas y documentos previos. En este cierre no se recotejaron íntegramente sus páginas originales. Se incluyen para conservar el contexto y permitir revisión; sus cifras no intervienen en el costo central ni en los umbrales de empresas. No tienen el mismo grado de verificación que las fuentes de la sección 13.')
for title,url,note in [
 ('INEGI. Censos Económicos, resultados CDMX.', 'https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2025/ce/CE_2024_Def_CdMx.pdf', 'Antecedente de participación de mujeres en comercio minorista y alojamiento/alimentos. Universo económico distinto de familias cuidadoras de Iztapalapa.'),
 ('Data México. Comercio al por menor.', 'https://www.economia.gob.mx/datamexico/es/profile/industry/retail-trade', 'Antecedente sectorial nacional de rotación de 2019; no tasa actual de mujeres cuidadoras.'),
 ('Data México. Alojamiento y alimentos.', 'https://www.economia.gob.mx/datamexico/es/profile/industry/accommodation-and-food-services', 'Misma precaución: sectores, tamaños y fechas propios; no efecto de una intervención de cuidados.'),
 ('IFC. Políticas favorables a las familias, México.', 'https://www.ifc.org/content/dam/ifc/doc/2025/family-friendly-policies-in-the-private-sector-in-mexico-en.pdf', 'Referencia previa de casos empresariales como Gentera. Acceso bloqueado al intentar el recotejo; no se atribuye una nueva comprobación.'),
 ('IFC y Grupo Coppel.', 'https://www.ifc.org/es/pressroom/2025/ifc-and-grupo-coppel-study', 'Antecedente empresarial referenciado; no evidencia propia de rentabilidad o comprensión de nuestra app.'),
 ('CECI en Empresa. Documento de referencia.', 'https://sidof.segob.gob.mx/notas/docFuente/5784757', 'Antecedente de posible colaboración. Los requisitos, obligaciones y pagos dependen del marco y del convenio; no se incorpora una tarifa universal ni un retorno garantizado.')]:
    h(b,title);p(b,note);b.append(('url',url))
p(b, 'Los diagnósticos previos de distancias a servicios y otros grupos de edad permanecen en el repositorio y en los apartados correspondientes de la aplicación. No se mezclan con la población objetivo del programa. Las rutas institucionales fallidas y las fuentes no recotejadas no se usan para presentar ubicaciones o cifras como vigentes.')

# Gráficas calculadas sobre los mismos insumos, insertadas después de su explicación.
from graficas_informe_integral import generar_graficas

figures = generar_graficas(ROOT, OUT / 'figuras_informe_integral')
for figure in figures:
    index = next(i for i, (title, _, _) in enumerate(sections)
                 if title.startswith(figure['after']))
    sections.insert(index + 1, (figure['title'], 'Lectura visual de la evidencia', [
        ('p', figure['intro']), ('figure', figure['path']), ('p', figure['caption'])]))

# Artefacto de trazabilidad: hashes de los insumos leídos y de documentos sustantivos.
tracked = [
 'data/analisis_cierre/hallazgos.json',
 'data/analisis_cierre/contexto_discapacidad.json',
 'data/analisis_cierre/insumos_costos.json',
 'data/analisis_cierre/supuestos_comparacion.json',
 'cliente_flutter/assets/data/directorio_infantil.json',
 'data/analisis_cierre/costos_calculados.json',
 'cliente_flutter/assets/data/comparacion_enfoques.json',
 'data/auditoria/cotejo_cinco_fichas.json',
 'cliente_flutter/assets/data/calidad_directorio.json',
 'cliente_flutter/assets/data/alcaldias.json',
 'data/evaluacion_algoritmo/evaluacion.json',
 'data/analisis_cierre/fuentes_verificadas.json',
 'docs/entrega/FICHA_PROGRAMA_SOCIAL.md',
 'docs/entrega/cierre_final/VALIDACION.json',
 'docs/privacidad/aviso-v1.1.md',
 'docs/privacidad/informe-v1.1.md',
]
OUT.mkdir(parents=True, exist_ok=True)
manifest = {'fecha_corte': '2026-12-01', 'version_documento': '1.1',
 'alcance': 'Informe académico consolidado; no presupuesto ejecutivo ni evaluación de impacto.',
 'sha256_insumos': {path:hashlib.sha256((ROOT/path).read_bytes()).hexdigest() for path in tracked},
 'sha256_fuentes_pdf': {s['id']:s['sha256_pdf'] for s in sources},
 'sha256_pdf_directorio':audit['sha256_pdf'],
 'figuras': [{'titulo': f['title'],
              'archivo': str(f['path'].relative_to(ROOT)),
              'sha256': hashlib.sha256(f['path'].read_bytes()).hexdigest()}
             for f in figures]}
(OUT/(STEM+'_TRAZABILIDAD.json')).write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

# Markdown.
md=['# Observatorio de Economía del Cuidado CDMX', '\n## Informe final integral',f'\nCorte documental: {DATE}. Equipo del Observatorio.\n',
 'Diagnóstico, ubicaciones, fuentes, propuesta pública y empresarial, costos y evaluación.\n']
for title,subtitle,blocks in sections:
    md += ['\n## '+title+'\n']
    if subtitle:md += [subtitle+'\n']
    for kind,value in blocks:
        if kind=='h':md += ['\n### '+value+'\n']
        elif kind in ('p','url'):md += [value+'\n']
        elif kind=='figure':md += ['![Gráfica de los datos del apartado]('+str(value.relative_to(OUT))+')\n']
        else:
            headers,rows=value
            md += ['| '+' | '.join(headers)+' |','| '+' | '.join('---' for _ in headers)+' |']
            md += ['| '+' | '.join(str(c).replace('\n',' ') for c in row)+' |' for row in rows]
            md += ['']
(OUT/(STEM+'.md')).write_text('\n'.join(md),encoding='utf-8')

# Word editable.
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

doc=Document()
sec=doc.sections[0]
sec.top_margin=sec.bottom_margin=Inches(.72)
sec.left_margin=sec.right_margin=Inches(.78)
sec.page_width=Inches(8.27);sec.page_height=Inches(11.69)
normal=doc.styles['Normal'];normal.font.name='Calibri';normal.font.size=Pt(10.5)
normal.paragraph_format.space_after=Pt(7)
normal.paragraph_format.line_spacing=1.12
for name,size in [('Title',30),('Heading 1',20),('Heading 2',12),('Subtitle',12)]:
    doc.styles[name].font.name='Calibri';doc.styles[name].font.size=Pt(size)
    doc.styles[name].font.color.rgb=RGBColor(0,0,0)
normal.font.color.rgb=RGBColor(0,0,0)
doc.add_paragraph('OBSERVATORIO DE ECONOMÍA DEL CUIDADO CDMX','Subtitle')
doc.add_paragraph('Informe final\nintegral','Title')
doc.add_paragraph('Diagnóstico y ubicaciones documentadas\nPropuesta pública y colaboración empresarial\nJustificación de datos, costos y evaluación','Subtitle')
doc.add_paragraph('Corte documental: '+DATE)
doc.add_paragraph('Equipo del Observatorio · Entrega académica')
doc.add_paragraph('Documento de respaldo para la exposición. Distingue datos publicados, cálculos propios, supuestos y resultados técnicos. No acredita operación con familias, convenios o inversión autorizada.')
doc.add_page_break()
doc.add_heading('Contenido',level=2)
for title,_,_ in sections:doc.add_paragraph(title,style='Normal')
for title,subtitle,blocks in sections:
    doc.add_page_break();doc.add_heading(title,level=1)
    if subtitle:doc.add_paragraph(subtitle,style='Subtitle')
    for kind,value in blocks:
        if kind=='h':doc.add_heading(value,level=2)
        elif kind in ('p','url'):
            para=doc.add_paragraph(value)
            if kind=='url':
                for run in para.runs:run.font.size=Pt(8);run.font.color.rgb=RGBColor(0,0,0)
        elif kind=='figure':
            doc.add_picture(str(value),width=Inches(6.5))
        else:
            headers,rows=value
            t=doc.add_table(rows=1, cols=len(headers));t.style='Table Grid'
            # Bordes negros explícitos y celdas blancas; sin colores de tema.
            borders=OxmlElement('w:tblBorders')
            for edge in ['top','left','bottom','right','insideH','insideV']:
                border=OxmlElement('w:'+edge)
                for key,val in [('val','single'),('sz','4'),('color','000000')]:border.set(qn('w:'+key),val)
                borders.append(border)
            t._tbl.tblPr.append(borders)
            repeat=OxmlElement('w:tblHeader');t.rows[0]._tr.get_or_add_trPr().append(repeat)
            for cell,txt in zip(t.rows[0].cells,headers):cell.text=txt
            for row in rows:
                for cell,txt in zip(t.add_row().cells,row):cell.text=str(txt)
            for row_index,row in enumerate(t.rows):
                for cell in row.cells:
                    shading=OxmlElement('w:shd');shading.set(qn('w:fill'),'FFFFFF')
                    shading.set(qn('w:val'),'clear');cell._tc.get_or_add_tcPr().append(shading)
                    for para in cell.paragraphs:
                        para.paragraph_format.space_after=Pt(4)
                        for run in para.runs:
                            run.font.size=Pt(9);run.font.color.rgb=RGBColor(0,0,0)
                            if row_index==0:run.bold=True
                cant=OxmlElement('w:cantSplit');row._tr.get_or_add_trPr().append(cant)
            doc.add_paragraph()
doc.core_properties.title='Informe final integral · Observatorio de Economía del Cuidado CDMX'
doc.core_properties.author='Equipo del Observatorio'
doc.core_properties.subject='Fuentes, diagnóstico territorial, propuestas y costos; cierre académico'
doc.save(OUT/(STEM+'.docx'))

# PDF de lectura con fuentes Unicode, enlaces y tablas que conservan su encabezado.
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
fontdir=Path('/usr/share/fonts/truetype/dejavu')
for font,file in [('DejaVu','DejaVuSans.ttf'),('DejaVu-Bold','DejaVuSans-Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(font,str(fontdir/file)))
pdfmetrics.registerFontFamily('DejaVu',normal='DejaVu',bold='DejaVu-Bold',italic='DejaVu',boldItalic='DejaVu-Bold')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyCustom',fontName='DejaVu',fontSize=9.5,leading=14,spaceAfter=8,textColor=colors.black))
styles.add(ParagraphStyle(name='SmallCustom',parent=styles['BodyCustom'],fontSize=8,leading=11,wordWrap='CJK'))
styles.add(ParagraphStyle(name='HeadCustom',fontName='DejaVu-Bold',fontSize=19,leading=24,spaceAfter=10,textColor=colors.black))
styles.add(ParagraphStyle(name='SubCustom',parent=styles['BodyCustom'],fontSize=10,leading=14,textColor=colors.black,spaceAfter=15))
styles.add(ParagraphStyle(name='H2Custom',fontName='DejaVu-Bold',fontSize=11,leading=15,spaceBefore=7,spaceAfter=6,textColor=colors.black,keepWithNext=True))
styles.add(ParagraphStyle(name='CellCustom',parent=styles['BodyCustom'],fontSize=8.1,leading=11,spaceAfter=0))
styles.add(ParagraphStyle(name='CellHead',parent=styles['CellCustom'],fontName='DejaVu-Bold',textColor=colors.black))
styles.add(ParagraphStyle(name='Cover',parent=styles['HeadCustom'],fontSize=33,leading=41,spaceAfter=24))
styles.add(ParagraphStyle(name='CompactCustom',parent=styles['BodyCustom'],fontSize=9,leading=12,spaceAfter=5))
styles.add(ParagraphStyle(name='CompactHead',parent=styles['H2Custom'],fontSize=10,leading=12,spaceBefore=4,spaceAfter=3))

def para(text,style='BodyCustom'):
    return Paragraph(escape(str(text)).replace('\n','<br/>'),styles[style])

story=[Spacer(1,32),para('OBSERVATORIO DE ECONOMÍA\nDEL CUIDADO · CDMX','SubCustom'),Spacer(1,30),para('Informe final\nintegral','Cover'),
 para('Diagnóstico y ubicaciones documentadas\nPropuesta pública y colaboración empresarial\nJustificación de datos, costos y evaluación','SubCustom'),
 Spacer(1,24),para('Corte documental: '+DATE),para('Equipo del Observatorio · Entrega académica'),
 Spacer(1,20),para('Documento de respaldo para la exposición. Distingue datos publicados, cálculos propios, supuestos y resultados técnicos. No acredita operación con familias, convenios o inversión autorizada.'),
 Spacer(1,20),para('Lectura sugerida','H2Custom'),para('Para presentar: resumen, tres hallazgos y escenarios. Para defender las cifras: costos, equilibrio y fuentes. Para preparar una fase real: calidad de información, privacidad y pendientes.')]
W=A4[0]-92
for title,subtitle,blocks in sections:
    story.extend([PageBreak(),para(title,'HeadCustom')])
    if subtitle:story.append(para(subtitle,'SubCustom'))
    compact = title.startswith('14.')
    for kind,value in blocks:
        if kind=='h':story.append(para(value,'CompactHead' if compact else 'H2Custom'))
        elif kind=='p':story.append(para(value,'CompactCustom' if compact else 'BodyCustom'))
        elif kind=='url':story.append(Paragraph('<link href="'+escape(value,quote=True)+'" color="black">'+escape(value)+'</link>',styles['SmallCustom']))
        elif kind=='figure':
            from PIL import Image as RasterImage
            with RasterImage.open(value) as raster:
                image_width,image_height=raster.size
            graphic=Image(str(value),width=W,height=image_height*W/image_width)
            story.extend([graphic,Spacer(1,14)])
        else:
            headers,rows=value
            cells=[[para(c,'CellHead') for c in headers]]+[[para(c,'CellCustom') for c in row] for row in rows]
            if len(headers)==2:widths=[W*.30,W*.70]
            else:widths=[W*.29]+[W*.71/(len(headers)-1)]*(len(headers)-1)
            t=Table(cells,colWidths=widths,repeatRows=1,hAlign='LEFT')
            t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('LINEBELOW',(0,0),(-1,0),.7,colors.black),('LINEBELOW',(0,1),(-1,-1),.25,colors.black)]))
            story.extend([t,Spacer(1,10)])

SimpleDocTemplate(str(OUT/(STEM+'.pdf')),pagesize=A4,rightMargin=46,leftMargin=46,topMargin=52,bottomMargin=46,title='Informe final integral · Observatorio de Economía del Cuidado CDMX',author='Equipo del Observatorio').build(story)
print('Generados: '+', '.join(STEM+ext for ext in ['.md','.docx','.pdf','_TRAZABILIDAD.json']))
