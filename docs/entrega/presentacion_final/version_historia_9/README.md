# Presentación final · historia de nueve diapositivas

- [Presentación en PDF](PRESENTACION_FINAL_9.pdf)
- [PowerPoint editable](PRESENTACION_FINAL_9.pptx)
- [Guion, fuentes y notas para defender las cifras](GUION_Y_FUENTES.md)
- [Trazabilidad de insumos](TRAZABILIDAD.json)

Versión actual: pregunta inicial, dimensión del territorio, explicación accesible del indicador de cobertura, herramienta construida, enfoque público, incentivo empresarial, financiamiento compartido, valor para cada parte y cierre con QR. Duración orientativa: 7–9 minutos.

La identidad visual reproduce la paleta de la app: morado `#7036C4`, morado oscuro `#4C1D95`, fondo `#F6F3FC` y acentos verdes. El mapa procede de las geometrías del repositorio. El gráfico de 100 figuras tiene cinco completas y media sexta resaltadas para representar el 5.5% publicado; no son participantes. Los grises no significan ausencia de cualquier cuidado, porque el indicador solo describe una modalidad. Se mantienen población, año y fuente visibles.

Los $33,934 son una referencia de contratación de Grupo BMV de 2025. Los $3.66 millones son una aportación empresarial hipotética del escenario central, no recursos comprometidos ni ahorro obtenido. El programa de orientación es una propuesta. Las notas del PowerPoint explican el alcance de cada afirmación y conservan las fuentes.

Regenerar desde la raíz del repositorio:

```bash
python scripts/generar_presentacion_historia.py
```

Dependencias: python-pptx, reportlab, matplotlib y Pillow, con fuentes DejaVu. No instala paquetes ni consulta servicios externos para generar los documentos. El QR se genera localmente y enlaza a Firebase. Las versiones anteriores se conservan en sus carpetas.

Comprobaciones: nueve láminas PPTX y nueve páginas PDF, notas en todas, cifras y fuentes presentes, texto dentro de márgenes, enlaces a la aplicación, huellas de los insumos y revisión visual de las nueve láminas en PDF. PowerPoint conserva texto y formas editables; el mapa, las figuras y el QR se insertan como imágenes. No hay una aplicación PowerPoint instalada para revisar el renderizado nativo. Corte de evidencia: 01/12/2026; no se atribuye una nueva verificación de las webs públicas.
