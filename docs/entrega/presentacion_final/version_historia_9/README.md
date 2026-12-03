# Presentación final · historia de nueve diapositivas

- [Presentación en PDF](PRESENTACION_FINAL_9.pdf)
- [PowerPoint editable](PRESENTACION_FINAL_9.pptx)
- [Guion, fuentes y notas para defender las cifras](GUION_Y_FUENTES.md)
- [Trazabilidad de insumos](TRAZABILIDAD.json)

Versión actual: pregunta inicial, dimensión del territorio, explicación accesible del indicador de cobertura, herramienta construida, enfoque público, costo de contratación y ahorro bruto hipotético, contraste con la aportación de una empresa, beneficios concretos para cada parte y cierre con QR. Duración orientativa: 7–9 minutos. La última revisión cambia solo las diapositivas 6, 7 y 8; las páginas 1–5 y 9 conservan píxeles renderizados idénticos a la versión previa.

La identidad visual reproduce la paleta de la app: morado `#7036C4`, morado oscuro `#4C1D95`, fondo `#F6F3FC` y acentos verdes. El mapa procede de las geometrías del repositorio. El gráfico de 100 figuras tiene cinco completas y media sexta resaltadas para representar el 5.5% publicado; no son participantes. Los grises no significan ausencia de cualquier cuidado, porque el indicador solo describe una modalidad. Se mantienen población, año y fuente visibles.

Los $33,934 son una referencia de contratación de Grupo BMV de 2025. La lámina 6 calcula $101,802 de ahorro bruto hipotético si se evitaran tres contrataciones bajo ese costo. La lámina 7 descuenta la aportación anual del escenario central, $91,402.07, y presenta el neto redondeado de $10,400 y la cuota mensual aproximada de $7,617.

El ejemplo supone que tres contrataciones de reemplazo se evitan y que el costo promedio BMV resulta aplicable y completamente evitable. No es retorno observado, predicción de eficacia o ahorro por persona atendida. No utiliza el costo sintético de $30,800 del ejemplo ESC_001. Con efecto cero, el neto sería negativo por el importe de la aportación. Se preservan estas condiciones en las notas y el guion. El programa de orientación y la colaboración financiera son propuestas; no hay convenios ni aportaciones comprometidas.

Regenerar desde la raíz del repositorio:

```bash
python scripts/generar_presentacion_historia.py
```

Dependencias: python-pptx, reportlab, matplotlib y Pillow, con fuentes DejaVu. No instala paquetes ni consulta servicios externos para generar los documentos. El QR se genera localmente y enlaza a Firebase. Las versiones anteriores se conservan en sus carpetas.

Comprobaciones: nueve láminas PPTX y nueve páginas PDF, notas en todas, cifras y fuentes presentes, texto dentro de márgenes, enlaces a la aplicación, huellas de los insumos, cálculo bruto/neto/mensual y revisión visual de las láminas modificadas. Se compararon los píxeles de las páginas 1–5 y 9 con el PDF previo y permanecen idénticos. PowerPoint conserva texto y formas editables; el mapa, las figuras y el QR se insertan como imágenes. No hay una aplicación PowerPoint instalada para revisar el renderizado nativo. Corte de evidencia: 01/12/2026; no se atribuye una nueva verificación de las webs públicas.
