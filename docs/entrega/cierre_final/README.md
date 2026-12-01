# Documento consolidado de entrega

Corte documental: **1 de diciembre de 2026**.

- [Informe final integral, PDF](INFORME_FINAL_INTEGRAL.pdf): versión para leer, compartir o imprimir; 18 páginas.
- [Informe final integral, Word](INFORME_FINAL_INTEGRAL.docx): versión editable.
- [Contenido en Markdown](INFORME_FINAL_INTEGRAL.md): versión revisable en el repositorio.
- [Trazabilidad de insumos](INFORME_FINAL_INTEGRAL_TRAZABILIDAD.json): huellas SHA-256 de archivos utilizados y documentos originales cotejados.

El informe reúne hallazgos, cinco ubicaciones documentadas, calidad de datos, justificación pública y empresarial, costo operativo de referencia, escenarios de financiamiento, punto de equilibrio, evaluación algorítmica, inclusión, privacidad y estado técnico. Separa la evidencia publicada de los supuestos y de las actividades futuras. No incorpora nuevos botones de descarga en las aplicaciones.

## Regeneración

Desde la raíz del repositorio, con `python-docx`, `reportlab` y las fuentes DejaVu instalados:

```bash
python scripts/generar_informe_integral.py
```

El generador lee los datos de cierre existentes y comprueba la fórmula del costo y los tres umbrales empresariales antes de producir los documentos. No instala dependencias ni modifica las aplicaciones. Si cambian los insumos, revisar también la narración, el corte documental y las evidencias de publicación: no todos los párrafos son cálculos automáticos.

Validación realizada: cifras clave y cinco nombres presentes en los tres formatos; 11 tablas en Word; enlaces activos y texto dentro de márgenes en el PDF; revisión visual de portada, costos, escenarios y fuentes; correspondencia de las 16 huellas de insumos. No se volvió a ejecutar la batería de las aplicaciones para este cambio exclusivamente documental; sus resultados anteriores se citan como evidencia del cierre técnico.
