# Presentación · valor del programa

- [PDF para presentar](PRESENTACION_PROGRAMA.pdf)
- [PowerPoint editable con notas](PRESENTACION_PROGRAMA.pptx)
- [Guion y fuentes](GUION_Y_FUENTES.md)
- [Trazabilidad y cálculos centrales](TRAZABILIDAD.json)

Ocho diapositivas, 16:9, duración orientativa de 6–8 minutos. La versión centra la historia en el cuidado, la cobertura documentada, el directorio, la referencia empresarial de contratación, el financiamiento compartido y la aportación por lugar ocupado. El simulador tiene una mención secundaria.

Se conservan los colores de la app: morado `#7036C4`, morado oscuro `#4C1D95`, fondo `#F6F3FC` y acentos verdes. Los textos y las formas del PowerPoint son editables; los anillos y el mapa conservado como recurso son imágenes generadas desde los insumos del repositorio.

La cifra de $33,934 es una referencia de contratación reportada por Grupo BMV en 2025. Los $3.66 millones y los $36,930 por lugar ocupado son cálculos del escenario central, no aportaciones obtenidas ni ahorro por persona. La unidad de lugar ocupado no equivale automáticamente a una persona trabajadora. El guion y las notas conservan denominadores, periodos y alcance.

Regeneración desde la raíz del repositorio:

```bash
python scripts/generar_presentacion_programa.py
```

Dependencias: python-pptx, reportlab, matplotlib y Pillow, con fuentes DejaVu. No consulta la red ni modifica las aplicaciones.

Verificación: ocho páginas PDF y ocho láminas PPTX, notas en todas, cifras y fuentes presentes, texto dentro de márgenes, enlace a la aplicación y huellas de los insumos coincidentes. Se revisaron visualmente las ocho láminas en el PDF. El corte de evidencia sigue siendo 01/12/2026; generar esta presentación no acredita una nueva revisión de las webs públicas. No hay una aplicación PowerPoint instalada para verificar el renderizado nativo.
