# Presentación visual · ocho diapositivas

- [PowerPoint editable](PRESENTACION_VISUAL.pptx)
- [PDF para exponer](PRESENTACION_VISUAL.pdf)
- [Guion, fuentes y notas de defensa](GUION_Y_FUENTES.md)
- [Defensa de enfoques y cifras, PDF de cuatro páginas](DEFENSA_ENFOQUES_Y_CIFRAS.pdf)
- [Defensa revisable en Markdown](DEFENSA_ENFOQUES_Y_CIFRAS.md)
- [Trazabilidad de insumos](TRAZABILIDAD.json)

Versión simplificada solicitada: ocho láminas, títulos afirmativos, cifras protagonistas, gráficos de anillo y mapa territorial. Utiliza la paleta de la aplicación, con morado `#7036C4`, morado oscuro `#4C1D95`, fondo `#F6F3FC` y acentos verdes. Las ilustraciones de datos se generan desde los insumos del repositorio; no representan participantes o disponibilidad actual.

La información detallada para defender cada afirmación está en las notas del PowerPoint, el guion y el respaldo de cuatro páginas. Los datos históricos conservan sus universos y años visibles. La lámina pública muestra cobertura 5.5% y 10.7% (0–2 años, 2023); la empresarial muestra el costo de contratación de $33,934 y la Sala de Lactancia reportados por Grupo BMV (2025, páginas 184 y 198). Se fundamenta la necesidad y la evaluación de una propuesta; no se afirma eficacia o ahorro causal.

El reparto 75/25 pasó de la lámina empresarial al respaldo: es un supuesto propio, no evidencia empírica. Los 114 casos se conservan identificados como escenarios sintéticos. No se atribuyen ahorros, renuncias, convenios o participantes no medidos. El gráfico anterior de financiamiento se conserva como recurso, sin aparecer en esta versión principal.

Se conservan las presentaciones anteriores en la carpeta superior. Esta es la versión recomendada para la exposición simplificada de 5–7 minutos.

Regeneración desde la raíz del repositorio:

```bash
python scripts/generar_presentacion_visual.py
```

Dependencias: python-pptx, reportlab, matplotlib y Pillow; fuentes DejaVu. Los textos y las formas son editables; el anillo de cuidados y el mapa son imágenes generadas en `recursos`. El generador llama a `scripts/generar_defensa_enfoques.py` para mantener el respaldo actualizado. No se modifican las aplicaciones ni se consulta la red para generar el documento.

Verificación: ocho páginas PDF y ocho láminas PPTX; cuatro páginas de defensa; notas en todas; cifras y fuentes presentes; texto dentro de márgenes; enlace de acceso; huellas de trece insumos. Se recotejaron cobertura y referencias empresariales en las páginas originales de los PDF conservados, con huellas coincidentes con el registro. Revisión visual de las láminas modificadas y del respaldo mediante el PDF. No se dispone de una aplicación PowerPoint para comprobar su renderizado nativo.
