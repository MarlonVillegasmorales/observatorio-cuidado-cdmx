# Documento consolidado de entrega

Corte documental: **1 de diciembre de 2026**.

- [Informe final integral, PDF](INFORME_FINAL_INTEGRAL.pdf): versión para leer, compartir o imprimir; 24 páginas y seis figuras.
- [Informe final integral, Word](INFORME_FINAL_INTEGRAL.docx): versión editable.
- [Contenido en Markdown](INFORME_FINAL_INTEGRAL.md): versión revisable en el repositorio.
- [Trazabilidad de insumos](INFORME_FINAL_INTEGRAL_TRAZABILIDAD.json): huellas SHA-256 de archivos utilizados y documentos originales cotejados.

El informe reúne hallazgos, cinco ubicaciones documentadas, calidad de datos, justificación pública y empresarial, costo operativo de referencia, escenarios de financiamiento, punto de equilibrio, evaluación algorítmica, inclusión, privacidad y estado técnico. Separa la evidencia publicada de los supuestos y de las actividades futuras. No incorpora nuevos botones de descarga en las aplicaciones.

Formato 1.1: texto negro, tablas sin rellenos de color, sin encabezados ni pies de página. Las seis figuras son monocromas y se insertan después del apartado que interpretan: territorio, calidad documental, financiamiento, equilibrio empresarial, algoritmo y cuidados/discapacidad. Sus archivos independientes PNG y PDF vectorial se conservan en [figuras_informe_integral](figuras_informe_integral).

## Regeneración

Desde la raíz del repositorio, con `python-docx`, `reportlab`, `matplotlib`, `numpy`, `Pillow` y las fuentes DejaVu instalados:

```bash
python scripts/generar_informe_integral.py
```

El generador lee los datos de cierre existentes y comprueba la fórmula del costo y los tres umbrales empresariales antes de producir los documentos. Usa `scripts/graficas_informe_integral.py` para dibujar las figuras a partir de los archivos fuente. No instala dependencias ni modifica las aplicaciones. Si cambian los insumos, revisar también la narración, el corte documental y las evidencias de publicación: no todos los párrafos son cálculos automáticos.

Validación realizada: cifras clave y cinco nombres presentes en los tres formatos; 11 tablas y seis imágenes en Word; seis figuras completas en el PDF; enlaces activos y contenido dentro de márgenes; ausencia de encabezados, pies y rellenos de color; imágenes monocromas; revisión visual de las seis figuras y de las tablas; correspondencia de las 16 huellas de insumos y de las seis imágenes insertadas. No se volvió a ejecutar la batería de las aplicaciones para este cambio exclusivamente documental; sus resultados anteriores se citan como evidencia del cierre técnico.
