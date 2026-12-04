# Investigación y estructura para la nueva historia

- [Evidencia mexicana adicional: CDMX y Altex–Hipocampus en otros estados](evidencia_mexico/README.md)
- [Estructura propuesta de doce láminas](ESTRUCTURA_PROPUESTA.md)
- [Revisión de supuestos con nuevas referencias](REVISION_DE_SUPUESTOS.md)
- [Evidencia de calibración y límites](EVIDENCIA_CALIBRACION.json)
- [Sensibilidad del efecto con referencias externas, CSV](SENSIBILIDAD_EFECTO_CON_REFERENCIAS.csv)
- [Fuentes, cifras, denominadores y límites](FUENTES_Y_HALLAZGOS.json)
- [Escenarios exploratorios, CSV](ESCENARIOS_ATRIBUCION_CUIDADOS.csv)
- [Supuestos y escenarios, JSON](ESCENARIOS_ATRIBUCION_CUIDADOS.json)

Esta fase investiga y propone la estructura. No genera una presentación nueva ni modifica las anteriores o las aplicaciones.

Se descargaron y cotejaron dos fuentes INEGI: ENASIC 2022 y Censos Económicos 2024, resultados de CDMX. Sus originales están en `fuentes/`. Tras habilitar `www.ifc.org`, se revisaron el informe de casos de políticas familiares, el caso Coppel y su comunicado. Los archivos de trabajo de IFC se conservan fuera de Git en `/workspace/observatorio-artifacts/investigacion-presentacion`; el registro conserva URL y SHA-256 para reproducir la consulta.

Los nuevos datos permiten ampliar la narrativa: aproximadamente 23.8 millones de mujeres cuidadoras; 5.6 millones de personas del grupo discapacidad/dependencia ENASIC; aproximadamente 2.25 millones de mujeres cuidadoras principales de ese grupo; conflictos de horarios; y el antecedente Gentera–Advenio con permanencia posterior a maternidad reportada. Cada población, año y cálculo está registrado. La cifra de nueve de cada diez salidas por cuidado corresponde a composición por sexo, citada por IFC a IMCO 2023; no es porcentaje de renuncias atribuibles a cuidado.

Los porcentajes de atribución de salidas (10/20/30%), las 30 salidas de mujeres y el efecto de 50% del ejemplo empresarial son **supuestos de sensibilidad**, sin calibración empírica. Se muestran escenarios negativos y positivos. No son datos de Iztapalapa o una empresa observada ni una estimación estadística del efecto del programa.

La revisión posterior consultó directamente IMCO, Data México y IFC 2017. Localizó antecedentes de un tercio de reducción de rotación en Nalt (Vietnam) y una atribución gerencial aproximada de 15% en Martur (Turquía). Sirven para escenarios exploratorios, con diferencias de población y sin atribución causal validada para nuestro programa. No se recomienda 50% como efecto central respaldado. Con seis renuncias supuestas y reducción de un tercio, el saldo del componente de contratación sería −$23,534.07. Se distingue este resultado del umbral de tres renuncias evitadas que compensaría la cuota bajo los supuestos elegidos.

La ampliación mexicana halló una referencia femenina voluntaria de 6.6% en Grupo BMV, datos de una encuesta a 46 usuarios de Altex–Hipocampus y una afirmación comercial del operador de hasta 60% de reducción de rotación. Esta última permite identificar la procedencia de un escenario alto, pero no demuestra una eficacia de 50% ni lo convierte en valor central. Ver población, periodo y límites en la carpeta `evidencia_mexico`.

Se revisó visualmente la tabla de cuidadoras principales de ENASIC (p. 26), y las páginas de alcance y permanencia de Gentera en IFC (PDF pp. 21–22). La discrepancia de población entre el título y narrativa del cuadro ENASIC p. 33 se registró y ese porcentaje no se usa. Las fórmulas de cuidadoras y de los tres escenarios se comprobaron, al igual que las huellas de los documentos originales descargados.
