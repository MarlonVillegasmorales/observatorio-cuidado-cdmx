# Presentación visual · ocho diapositivas

- [PowerPoint editable](PRESENTACION_VISUAL.pptx)
- [PDF para exponer](PRESENTACION_VISUAL.pdf)
- [Guion, fuentes y notas de defensa](GUION_Y_FUENTES.md)
- [Trazabilidad de insumos](TRAZABILIDAD.json)

Versión simplificada solicitada: ocho láminas, títulos afirmativos, cifras protagonistas, gráficos de anillo y mapa territorial. Utiliza la paleta de la aplicación, con morado `#7036C4`, morado oscuro `#4C1D95`, fondo `#F6F3FC` y acentos verdes. Las ilustraciones de datos se generan desde los insumos del repositorio; no representan participantes o disponibilidad actual.

La información detallada para defender cada afirmación está en las notas del PowerPoint y en el guion. Los datos históricos conservan sus universos y años visibles; el reparto 75/25 se identifica como propuesta y los 114 casos como escenarios sintéticos. No se atribuyen ahorros, renuncias, convenios o participantes no medidos.

Se conservan las presentaciones anteriores en la carpeta superior. Esta es la versión recomendada para la exposición simplificada de 5–7 minutos.

Regeneración desde la raíz del repositorio:

```bash
python scripts/generar_presentacion_visual.py
```

Dependencias: python-pptx, reportlab, matplotlib y Pillow; fuentes DejaVu. Los textos y las formas son editables; los anillos y el mapa son imágenes generadas en `recursos`. No se modifican las aplicaciones ni se consulta la red para generar el documento.

Verificación: ocho páginas PDF y ocho láminas PPTX; notas en todas; cifras y fuentes presentes; texto dentro de márgenes; enlace de acceso; huellas de diez insumos. Revisión visual de las ocho láminas mediante el PDF. No se dispone de una aplicación PowerPoint para comprobar su renderizado nativo.
