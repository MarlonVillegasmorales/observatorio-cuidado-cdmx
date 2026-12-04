# Presentación final del Observatorio

**Nueva historia en preparación:** [investigación y estructura propuesta](investigacion_nueva_historia/README.md). Incorpora ENASIC, discapacidad, vínculo cuidado–empleo, planeación de centros y el caso Gentera verificado en IFC. Todavía no se han generado diapositivas de esta propuesta.

**Versión actual:** [historia de nueve diapositivas con pregunta inicial y gráficos accesibles](version_historia_9/README.md). Incluye mapa, gráfico de 100 figuras, propuesta pública, enfoque empresarial, colaboración financiera y QR. PowerPoint, PDF y guion disponibles.

**Versión anterior centrada en el valor del programa:** [ocho diapositivas con diseño de la app](version_valor_programa/README.md). Incluye referencia empresarial real, financiamiento compartido y aportación por lugar ocupado, con sus unidades y alcance.

**Versión simplificada anterior:** [presentación visual de ocho diapositivas](version_visual_8/README.md), con PowerPoint, PDF y guion. Conserva el branding y reduce las cifras a los datos protagonistas de la historia. Los archivos siguientes son la propuesta inicial de doce diapositivas con respaldo.

- [PowerPoint editable](PRESENTACION_FINAL.pptx): 12 diapositivas principales y cinco de respaldo; incluye notas para exponer en cada lámina.
- [PDF para presentar o compartir](PRESENTACION_FINAL.pdf): las mismas 17 láminas, en formato 16:9.
- [Estructura, tiempos y guion de defensa](ESTRUCTURA_Y_GUION.md): apertura sugerida, explicación por diapositiva, límites y respuestas al jurado.
- [Trazabilidad](TRAZABILIDAD.json): huellas de los insumos y procedencia del branding.

Duración orientativa: 8 minutos y 30 segundos de explicación, más transiciones o una demostración breve. Las cinco láminas de respaldo se reservan para preguntas.

Los colores provienen de `cliente_flutter/lib/main.dart`. La presentación conserva la distinción entre datos publicados, cálculos, supuestos y resultados técnicos. El corte de la evidencia es el 1 de diciembre de 2026: preparar las láminas no constituye una nueva comprobación de las aplicaciones públicas.

La apertura utiliza un dato histórico de cuidados por dependencia asociada a discapacidad, con su universo visible. No afirma que estén aumentando las renuncias ni que la intervención haya reducido costos. La propuesta conserva el alcance de orientación infantil; el dato inicial es contexto de desigualdad de cuidados.

## Regeneración

Desde la raíz del repositorio, con `python-pptx` y `reportlab` disponibles y fuentes DejaVu instaladas:

```bash
python scripts/generar_presentacion_final.py
```

No modifica las aplicaciones. La mayoría de los textos son una propuesta editorial: si cambian las fuentes o los escenarios, revisar las afirmaciones y la fecha de corte además de ejecutar el script.

Verificación realizada: 17 páginas PDF y 17 láminas PPTX; notas presentes; fuentes y cifras clave conservadas; texto dentro de márgenes; enlaces del PDF; revisión visual del conjunto y de la apertura; huellas de insumos coincidentes. El PowerPoint se genera con texto y formas editables; no se rasteriza como imágenes. La comprobación visual se realizó sobre el PDF, sin una aplicación PowerPoint instalada.
