# Presentación final · historia de nueve diapositivas

- [Presentación en PDF](PRESENTACION_FINAL_9.pdf)
- [PowerPoint editable](PRESENTACION_FINAL_9.pptx)
- [Guion, fuentes y notas para defender las cifras](GUION_Y_FUENTES.md)
- [Origen de los costos y fórmula del escenario, PDF de tres páginas](RESPALDO_RENUNCIAS_Y_COSTOS.pdf)
- [Tabla de escenarios de renuncias, CSV](ESCENARIOS_RENUNCIAS.csv)
- [Trazabilidad de insumos](TRAZABILIDAD.json)

Versión actual: pregunta inicial, dimensión del territorio, explicación accesible del indicador de cobertura, herramienta construida, enfoque público, objetivo de prevenir renuncias por cuidado, origen de la aportación empresarial, gráfica de sensibilidad del saldo económico y cierre con QR. Duración orientativa: 7–9 minutos. La última revisión cambia solo las diapositivas 6, 7 y 8; las páginas 1–5 y 9 conservan píxeles renderizados idénticos a la versión previa.

La identidad visual reproduce la paleta de la app: morado `#7036C4`, morado oscuro `#4C1D95`, fondo `#F6F3FC` y acentos verdes. El mapa procede de las geometrías del repositorio. El gráfico de 100 figuras tiene cinco completas y media sexta resaltadas para representar el 5.5% publicado; no son participantes. Los grises no significan ausencia de cualquier cuidado, porque el indicador solo describe una modalidad. Se mantienen población, año y fuente visibles.

Los $33,934 son una referencia de contratación de Grupo BMV de 2025, no el costo publicado de una renuncia. La lámina 6 explica la cadena hipotética: apoyo al cuidado → renuncia evitada → reemplazo evitado. La lámina 7 reconstruye la aportación anual ($14,624,331.31 × 25% ÷ 40 = $91,402.07) y muestra la fuente y actualización del costo base de operación. Los porcentajes y empresas son supuestos. El costo de referencia corresponde al centro, no al portal u orientación.

La lámina 8 incluye una gráfica con cero a cuatro renuncias por cuidado evitadas supuestas. Cada una se asocia a un reemplazo no realizado, suponiendo que la referencia BMV resulta aplicable y completamente evitable. Con tres, el saldo neto hipotético es $10,399.93, presentado como $10,400; con cero, es −$91,402.07. No es retorno observado, predicción de eficacia o ahorro por persona atendida. No utiliza el costo sintético de $30,800 del ejemplo ESC_001. Se preservan las condiciones en las notas, el guion, el CSV y el respaldo de fuentes. El programa y la colaboración financiera son propuestas, sin convenios ni aportaciones comprometidas.

Regenerar desde la raíz del repositorio:

```bash
python scripts/generar_presentacion_historia.py
```

Dependencias: python-pptx, reportlab, matplotlib y Pillow, con fuentes DejaVu. El generador utiliza `scripts/respaldo_presentacion_renuncias.py` para producir el respaldo y el CSV desde los mismos valores. No instala paquetes ni consulta servicios externos. El QR se genera localmente y enlaza a Firebase. Las versiones anteriores se conservan en sus carpetas.

Comprobaciones: nueve láminas PPTX y nueve páginas PDF, tres páginas de respaldo, notas y fuentes, márgenes, enlaces a la aplicación y huellas de 14 insumos. Se reconstruyeron costo de operación, cuota anual/mensual, cinco casos de saldo y valores del CSV. Revisión visual de las láminas y del respaldo; comparación de píxeles de las páginas 1–5 y 9, que siguen idénticos. PowerPoint conserva texto y formas editables; mapa, figuras, gráfica y QR se insertan como imágenes. No hay una aplicación PowerPoint instalada para revisar el renderizado nativo. Corte de evidencia: 01/12/2026; no se atribuye una nueva verificación de las webs públicas.
