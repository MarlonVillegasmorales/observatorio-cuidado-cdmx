# Protección de datos personales y seguridad de la información

Observatorio de la Economía del Cuidado CDMX · Aportación jurídica interdisciplinaria · Grupo 702 · Universidad Nacional Rosario Castellanos.

Revisión académica 1.1, 30 de noviembre de 2026, sobre el documento de Karla aportado por el equipo. Se preservan originales en `docs/privacidad/originales/`. La revisión integra la retroalimentación docente, sin atribuir a la autora decisiones operativas ni validación jurídica posterior.

## 1. Diagnóstico y alcance

La aplicación integra mapa de 16 alcaldías, oferta infantil documentada, indicadores, propuestas públicas y escenarios empresariales. La API expone búsqueda sintética y simulación; no constituye sistema de inscripción. El piloto real no opera. Los parámetros históricos de tres empresas, 20 familias, niñas y niños de 2 a 3 años y seis meses son antecedentes no confirmados, no compromisos de esta revisión. Se adopta para el ejercicio un piloto hipotético de orientación en Iztapalapa.

## 2. Inventario actual y evidencia ETL

CONAPO contiene proyecciones 2021–2030; movilidad contiene relaciones ruta-parada, no trayectorias personales ni tiempos de viaje; empresas usa datos sintéticos. Censo y cartografía cubren 16 alcaldías. El directorio muestra datos institucionales con fuentes y periodos, sin garantizar cupos actuales.

El informe original declara cero nulos, cero duplicados completos, reproducibilidad y portabilidad de tres bases. Esa afirmación histórica no se da por revalidada sin salidas específicas y fuentes correspondientes. Las pruebas actuales de `tests/test_entregas.py` comprueban 320 registros CONAPO, 22,532 relaciones de movilidad, 50 empresas sintéticas y coberturas/rangos concretos; no prueban anonimización ni toda la reproducibilidad desde originales. `tests/test_directorio_infantil.py` verifica estructura y campos permitidos, no el contenido semántico de cada nota. `tests/test_evidencia.py` comprueba datos preparados de 16 alcaldías. Las salidas y hashes de esta revisión se registran en `docs/privacidad/evidencia-validacion.json`.

No se sustituyen faltantes por cero ni se confunde calidad con privacidad. La reproducción desde fuentes ETL ausentes y la revisión humana de contenido siguen como verificaciones separadas.

## 3. Inventario y 4. Flujo de tratamiento del escenario elegido

Los siguientes apartados son compartidos con el aviso 1.1 y sustituyen las categorías amplias de nombre del menor, ingresos y permanencia laboral del diseño anterior.


## Escenario, responsable y límites

Escenario académico hipotético: una asociación civil privada ficticia, denominada únicamente para este ejercicio «Asociación de Orientación del Cuidado (hipotética)», decidiría las finalidades y medios de un piloto de orientación a familias en Iztapalapa. No se afirma que esa entidad esté constituida. No hay acuerdo atribuido a la universidad, alcaldía, empresas o centros del directorio. El régimen elegido para este aviso es el de particulares. El financiamiento público y la ubicación en CDMX no determinan por sí solos el régimen.

El enlace de privacidad y el equipo de orientación son roles de diseño, no servicios actualmente atendidos. Antes de captar datos reales se necesitan identidad legal efectiva, domicilio, contacto operativo, fundamento y revisión jurídica, proveedores contratados y controles probados. Este documento no habilita inscripciones ni solicita consentimiento real.

## Finalidades y minimización

La finalidad primaria del piloto sería responder una solicitud de orientación y mostrar opciones por zona, rango de edad, tipo de servicio y horario. La compatibilidad se refiere a criterios publicados; no verifica elegibilidad, admisión ni vacantes. El centro elegido determina sus requisitos de inscripción mediante su propio procedimiento.

El observatorio mantiene como función central producir indicadores territoriales con fuentes públicas agregadas y datos sintéticos. Este escenario excluye reutilizar solicitudes identificables para investigación, publicidad, evaluación laboral o perfiles. No hay finalidades secundarias opcionales con expedientes personales en esta versión. Generar estadísticas a partir de datos personales seguiría siendo tratamiento y requeriría informar y justificar ese uso antes de realizarlo; no basta llamar al resultado «estadístico».

## Inventario único del piloto hipotético

| Campo | Clasificación | Finalidad | Destinatario | Conservación propuesta |
| --- | --- | --- | --- | --- |
| Folio | Identificador vinculado a una solicitud | Tramitar y cerrar la orientación | Personal de orientación autorizado | Hasta 30 días naturales después del cierre |
| Alcaldía o zona aproximada | Dato personal si se vincula a la solicitud | Seleccionar opciones territoriales; sin domicilio ni coordenadas familiares | Personal de orientación autorizado | Hasta 30 días naturales después del cierre |
| Rango de edad, tipo de servicio, días y franja horaria requerida | Datos de necesidades de cuidado; especial protección por referirse a menores | Comparar criterios con servicios publicados, sin verificar admisión | Personal de orientación autorizado | Hasta 30 días naturales después del cierre |
| Un medio de contacto, solo si se solicita respuesta | Dato personal de contacto de la persona adulta | Responder y atender aclaraciones | Personal de orientación; proveedor encargado solo bajo instrucciones | Hasta 30 días naturales después del cierre |
| Expediente mínimo de derechos ARCO o revocación | Datos de identidad y representación, cuando sean indispensables | Acreditar legitimación y resolver la solicitud de derechos | Enlace de privacidad autorizado | Durante el trámite; después solo lo exigido por obligación legal identificada, con bloqueo y fecha de revisión |

Estos campos no se captan mediante nuevos formularios en esta entrega. Los criterios aislados pueden no identificar a una persona; vinculados con contacto, folio o combinaciones que permitan identificarla se tratan como datos personales.

Se excluyen nombre del menor, CURP, domicilio exacto, coordenadas familiares, ingreso, nombre del empleador, salario individual, asistencia y permanencia laboral. No se solicita nombre completo para orientar. No hay un campo abierto de «elegibilidad» ni texto libre sobre menores.

## Salud, accesibilidad y representación

El Observatorio no recabaría, almacenaría ni transmitiría salud, alergias, diagnósticos o discapacidad. Salud y alergias son datos sensibles cuando se vinculan a una persona identificada o identificable; las necesidades de accesibilidad también pueden revelar esa información. Se publican características de la instalación, como rampa o acceso sin escalones, solo cuando hay evidencia, sin solicitar un diagnóstico familiar.

La familia contactaría directamente al centro que elija. Su inscripción es un tratamiento independiente bajo el aviso y responsabilidad del centro. Si un centro privado necesita datos sensibles, debe obtener consentimiento expreso y por escrito salvo excepción legal aplicable, mediante firma autógrafa, electrónica u otro mecanismo legal de autenticación, e identificar la excepción si procede. Debe comprobar representación mediante documentación adecuada al trámite (por ejemplo acta de nacimiento y acreditación de identidad o documento de tutela, según el caso). El Observatorio no recibe copias ni expediente clínico. La consulta pública y la orientación descrita no verifican representación de menores ni constituyen inscripción.

## Destinatarios, encargados y empresas

El contacto y los criterios de una solicitud no se enviarían a centros ni empleadores: las opciones se entregan a la persona adulta. No se prevén transferencias de expedientes identificables en este diseño. Los centros no son encargados del Observatorio por figurar en el directorio. Un proveedor que procese información por instrucciones del responsable requeriría contrato, acceso mínimo y obligaciones de seguridad, eliminación y confidencialidad; se documentaría como encargado según su función. No se equipara automáticamente una remisión a una transferencia.

Las empresas recibirían exclusivamente indicadores públicos agregados o escenarios sintéticos, sometidos a revisión de riesgo de reidentificación. No se entregan listas familiares, contactos ni cruces con expedientes laborales. Un cambio de destinatarios o tratamiento exige actualizar el diseño y el aviso y resolver el consentimiento o fundamento que corresponda antes de efectuarlo.

## Procedimiento académico ARCO, negativa y revocación

El enlace de privacidad recibiría solicitudes de acceso, rectificación, cancelación, oposición o revocación por el canal institucional que el responsable efectivo habilite. No se publica un correo ficticio como si funcionara. El acceso público al aviso no se confunde con un canal para ejercer derechos.

1. Recibir la petición y entregar acuse con folio, fecha, derecho solicitado y medio seguro de respuesta.
2. Verificar proporcionalmente identidad y, en su caso, representación. Solicitar solo documentos indispensables por un canal seguro, nunca mediante repositorio público. Precisar datos y petición; aplicar los requisitos y prevenciones legales pertinentes.
3. Registrar la búsqueda y el análisis por el enlace de privacidad, con acceso limitado. Comunicar determinación motivada dentro de un máximo de 20 días desde la recepción; si procede, hacerla efectiva en los 15 días siguientes a esa comunicación. El modelo toma estos plazos de la referencia federal señalada en la retroalimentación (artículo 31); su cómputo y texto vigente deben cotejarse antes de operar. Solo prever una ampliación por un periodo igual cuando exista justificación legal, comunicándola a la persona.
4. Entregar acceso o corrección de forma segura; ejecutar cancelación o atender oposición según proceda, explicando impedimentos y medios de protección ante la autoridad competente conforme al régimen vigente.
5. Para revocación, usar el mismo canal y folio; explicar alcance, obligaciones de conservación y tratamientos que deban cesar. No atribuirle efectos retroactivos ni prometer eliminar datos sujetos a obligación legal.

No se condiciona la consulta del mapa a aceptar investigaciones. No hay tratamientos personales opcionales en este diseño; si se añadieran, se requerirían información y decisión separadas, mecanismo sencillo de negativa y conservación del servicio principal cuando corresponda.

Ejemplo puramente sintético: ORI-DEMO-001 se abre con zona «Iztapalapa», rango «2–3 años» y horario «09:00–12:00». Se entregan opciones a la persona adulta y se cierra la orientación. No incluye identidad ni contacto real. Un ejercicio ARCO-DEMO-001 permite ensayar acuse, verificación con documentos simulados, determinación y cierre sin activar un canal real.

## Conservación, cierre, bloqueo y respaldos

Propuesta de diseño: contacto y criterios se mantienen mientras se responde y durante 30 días naturales después del cierre, para aclaraciones. Este plazo es una decisión académica basada en esa finalidad, no una obligación legal ni una configuración implementada. Si la persona abandona el trámite, el protocolo propone cerrarlo tras 30 días naturales sin respuesta desde el último contacto; desde el cierre corre el plazo anterior. Informar ese cierre y permitir cancelación cuando proceda.

El enlace de privacidad autorizaría la eliminación y el rol técnico la ejecutaría al vencer el plazo. Conservar únicamente constancia mínima de folio, categoría de acción, fecha y rol ejecutor, sin contacto ni contenido del expediente. Si existe obligación o controversia que exige conservación, registrar fundamento, campos indispensables, acceso restringido, fecha de revisión y bloqueo; no prolongar todo el expediente indefinidamente. El expediente de derechos sigue su obligación legal aplicable, identificada antes de operar.

Los respaldos del piloto tendrían un ciclo máximo propuesto de 90 días. Tras borrar en el sistema activo, restringir las copias a recuperación, registrar una orden de supresión y reaplicarla antes de habilitar cualquier restauración. Documentar expiración de copias y comprobarla. Estos plazos no describen los registros de Firebase, Streamlit u otros proveedores actuales, cuyo alcance debe verificarse por separado.

## Cambios, contacto y apertura del piloto

La sección «Privacidad y uso de datos» de ambas aplicaciones mostrará versión, fecha, alcance de cambios y documentos vigentes descargables. Una modificación que requiera nuevo consentimiento debe resolverse antes del nuevo uso. El responsable real deberá identificar la autoridad competente, los medios de impugnación, domicilio y canal atendido según el régimen vigente. No se inventan contactos ni se presentan canales inexistentes como operativos.

Hasta satisfacer esos requisitos, se publica exclusivamente documentación académica y continúan el mapa, directorio y demostraciones existentes. No se abre un piloto a familias reales.

## 5. Marco jurídico y referencias voluntarias

### 5.1. Constitución y derechos de la niñez

Los artículos 1, 4, 6 y 16 constitucionales orientan no discriminación, interés superior de la niñez, privacidad y protección de datos. El artículo 76 de la ley de derechos de niñas, niños y adolescentes respalda su intimidad. La condición de menor exige especial protección, pero no convierte automáticamente cada dato en sensible.

### 5.2. Sujetos obligados

Si una institución pública determinara finalidades dentro de sus atribuciones, correspondería analizar régimen de sujetos obligados, atribuciones y responsabilidades. Un particular que solo procese bajo instrucciones podría actuar como encargado. No basta financiamiento público ni uso de datos oficiales para decidirlo.

### 5.3. Norma local de la Ciudad de México

Se incorpora la referencia de la retroalimentación a la ley local expedida por decreto publicado el 13 de julio de 2026. Para un eventual responsable público local, revisar artículos 20 a 23 sobre modalidades y contenido del aviso, y derechos ARCOP, incluida portabilidad en sus términos legales. Este régimen se conserva como comparación académica: no se traslada automáticamente al aviso privado de este escenario. Texto vigente, transitorios y alcance requieren cotejo oficial antes de operar.

### 5.4. Particulares

La asociación hipotética decide finalidades y medios; el aviso se diseña bajo el régimen de particulares. Define ARCO, revocación, destinatarios, minimización y conservación sin presentar entidades o contactos ficticios como reales. El centro elegido tiene su tratamiento propio, no recibe un expediente del Observatorio.

### 5.5. Normativa laboral

Los artículos 2 y 3 de la Ley Federal del Trabajo orientan evitar discriminación. El diseño excluye vínculos entre solicitud familiar y asistencia, salario o permanencia individual. Las empresas solo reciben resultados públicos agregados o escenarios sintéticos.

### 5.6. ISO/IEC

27001:2022 orienta gestión de seguridad, 27002:2022 controles, y 27701:2025 gestión de privacidad. Se citan como referencias voluntarias; no certifican al equipo ni demuestran implementación.

## 6. Matriz cualitativa de riesgos

Prioridad combina impacto y posibilidad de exposición; es un juicio de diseño, no medición cuantitativa. Los roles propuestos deben asignarse a personas antes del piloto.

| Riesgo y prioridad justificada | Control existente | Control propuesto y rol | Evidencia y riesgo restante |
| --- | --- | --- | --- |
| Identidad/salud de menores: crítica por daño potencial y vulnerabilidad | Directorio con campos institucionales permitidos | No captar esos campos; el centro gestiona inscripción independiente. Enlace de privacidad | Prueba de campos; sigue riesgo de texto libre en fuentes, requiere revisión humana |
| Ubicación familiar: alta por reconstrucción de rutinas | Consulta sin geolocalización familiar | Usar zona aproximada, excluir coordenadas de hogares. Equipo técnico | Revisión de mapa/importador; faltan auditoría de producción y cruces |
| Discriminación laboral: alta por perjuicio de decisiones individuales | Escenarios sintéticos y advertencias | No cruzar expedientes familiares/laborales ni entregarlos a empresas. Responsable | Pruebas de simuladores; no prueba decisiones de terceros |
| Acceso no autorizado: alta por exposición de expedientes | No se abre captura personal en esta entrega | Roles, autenticación reforzada, cifrado, bitácoras y pruebas. Operador | Pendiente entorno operativo; no se declaran controles existentes |
| Filtración en Git: alta por distribución persistente | `.gitignore` excluye secretos y bases locales | Revisión de diffs y contenido antes de publicar. Equipo técnico | Exclusión no equivale a escaneo completo ni cubre archivos ya versionados |
| Reidentificación: alta por cruces y grupos pequeños | Indicadores públicos y datos sintéticos | Evaluar cruces y suprimir/agrupar resultados identificables. Equipo analítico | Conteos y ausencia de nulos no acreditan anonimización |
| Uso secundario: alta por desvío de finalidad | No hay investigación de solicitudes reales | Excluir reutilización; revisar cualquier cambio antes de iniciar. Responsable | Aviso/inventario; falta supervisión si se abre el piloto |
| Conservación excesiva: media-alta por acumulación | No hay expediente personal del piloto activo | Cierre, 30 días, supresión y respaldos de hasta 90 días. Enlace y operador | Procedimiento académico; ejecución y obligaciones deben verificarse |
| Alteración de indicadores: media-alta por decisiones erróneas | Validadores y datos versionados | Revisar fuentes, cambios y procedencia. Equipo ETL | Pruebas focalizadas; fuentes originales incompletas limitan reproducción |
| Confundir demo con reserva: media por falsas expectativas | Etiquetas de oferta sintética | Recorrido de mensajes y resultados. Equipo UI | Pruebas API/matching y revisión humana; no certifica comprensión del público |
| Navegación/IP: alta por tratamiento poco visible | Estadísticas Streamlit desactivadas en configuración | Auditar políticas, consolas, logs, cookies, acceso y retención. Operador de alojamiento | Pendiente comprobación de producción; no afirmar ausencia de rastreo |

## 7. Incidente crítico

Relacionar domicilio y horario de una niña con ausencias de su madre permitiría reconstruir rutinas o discriminar laboralmente. El valor social de conocer sedes y brechas no exige ese enlace. Se excluyen expedientes individuales del módulo público y se revisan los cruces de indicadores.

## 8. Protocolo de protección e integración técnica

La consulta pública y simuladores se conservan. No se agregan formularios familiares, envío de expedientes ni controles de consentimiento ficticios. Ante exposición: detener la publicación afectada, limitar acceso, preservar evidencia restringida, evaluar daño, documentar y notificar según la norma aplicable. No subir información real al repositorio.

Para el piloto se proponen mínimo privilegio, MFA, cifrado, recuperación protegida, control de acceso y formación; requieren implementación y pruebas antes de operar. Para actualizar documentación: editar fuentes en `docs/privacidad`, inventario y resumen compartidos; regenerar PDFs, probar versiones/descargas y reconstruir Flutter antes de publicar. Los originales permanecen disponibles para trazabilidad.

## 9. Aviso y consistencia

El aviso 1.1 y este informe usan el mismo inventario compartido. Ambos identifican escenario privado ficticio, límites del centro, finalidades, ARCO/revocación y reglas propuestas de conservación. La pantalla muestra versión, fecha, cambios, documentos y datos de navegación propios de cada plataforma. No se presenta como servicio de derechos ya operativo.

## 10. Cierre académico y pendientes operativos

La respuesta a las ocho observaciones se registra en `docs/privacidad/RETROALIMENTACION.md`. Una corrección documental no acredita conformidad jurídica ni apertura del piloto. Quedan responsables efectivos, canal, domicilio, cotejo legal, revisión de proveedores y controles de producción. Las funciones previas de mapa, directorio, búsqueda y simulación se mantienen.


## Privacidad al visitar las aplicaciones actuales

El mapa consulta sedes institucionales e indicadores agregados sin registro familiar ni geolocalización del visitante. La búsqueda demostrativa usa criterios contra oferta sintética; no crea reservas. En la versión gratuita, Flutter abre búsqueda y simuladores en el Streamlit existente mediante un enlace que solo contiene la sección. No transfiere filtros, contactos ni cifras en el enlace; los ejemplos se introducen en Streamlit. La integración opcional con una API se conserva para versiones expresamente configuradas; en ese caso envía criterios a `/api/matching` y parámetros a `/api/simular`. El alojamiento y cualquier backend configurado podrían registrar metadatos de solicitudes. No introducir datos personales o empresariales individuales en los simuladores.

En Streamlit, los filtros y resultados se mantienen en la sesión y `.streamlit/config.toml` fija `gatherUsageStats = false`. Eso solo acredita esa configuración: no desactiva ni audita registros de Community Cloud, infraestructura o terceros. En Flutter Web, Firebase Hosting entrega archivos. La versión gratuita utiliza enlaces a Streamlit para las herramientas Python; la variante con API solo se utiliza si se configura expresamente. El comportamiento de proveedores se debe contrastar con sus políticas y configuración real; este repositorio no permite confirmar ausencia de IP, cookies, registros o analítica ni fijar sus plazos de retención.

No se verificaron consolas de producción ni políticas vigentes de los proveedores en esta revisión. La red del entorno impidió acceder a destinos ajenos a su lista permitida. El operador debe documentar por plataforma: proveedor y destino del backend, cuentas y formularios activos, registros de acceso/IP, cookies y almacenamiento local, analítica, finalidades, acceso, retención, eliminación y enlaces de contacto. Las políticas documentadas del proveedor y los ajustes observados del proyecto se registran por separado. Pendiente no significa desactivado.

## Referencias directas y alcance de la revisión normativa

Las referencias federales siguientes apuntan a textos legislativos, no a portales generales. La referencia local y el alcance de los artículos 20 a 23 se incorporan conforme a la retroalimentación docente. La consulta de textos oficiales vigentes fue bloqueada por la red de este entorno el 30 de noviembre de 2026; no se declara cotejo jurídico independiente ni validación del régimen transitorio. Antes del piloto, contrastar textos, reformas, autoridad y cómputo de plazos.

- Constitución Política de los Estados Unidos Mexicanos: https://www.diputados.gob.mx/LeyesBiblio/pdf/CPEUM.pdf
- Ley Federal de Protección de Datos Personales en Posesión de los Particulares: https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPDPPP.pdf
- Ley General de Protección de Datos Personales en Posesión de Sujetos Obligados: https://www.diputados.gob.mx/LeyesBiblio/pdf/LGPDPPSO.pdf
- Ley General de los Derechos de Niñas, Niños y Adolescentes: https://www.diputados.gob.mx/LeyesBiblio/pdf/LGDNNA.pdf
- Ley Federal del Trabajo: https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf
- Ley de Protección de Datos Personales en Posesión de Sujetos Obligados de la Ciudad de México, decreto publicado el 13 de julio de 2026, referencia facilitada en la retroalimentación: https://paot.org.mx/centro/leyes-normas-htmls/ley-de-protecci-n-3052.html
- ISO/IEC 27001:2022, ficha de la norma: https://www.iso.org/standard/27001
- ISO/IEC 27002:2022, ficha de la norma: https://www.iso.org/standard/75652.html
- ISO/IEC 27701:2025, ficha de la norma: https://www.iso.org/standard/85819.html
- Firebase, documentación de privacidad a contrastar con configuración del proyecto: https://firebase.google.com/support/privacy
- Streamlit, documentación de seguridad a contrastar con el alojamiento: https://docs.streamlit.io/deploy/streamlit-community-cloud/get-started/trust-and-security

Citar ISO no acredita certificación ni controles implementados. Los enlaces de referencia deben cotejarse antes de presentar una verificación normativa como concluida.
