# Requisitos y avances verificables · cierre académico

Estado actual del prototipo. La fuente de resultados analíticos es [el cierre académico](entrega/CIERRE_ACADEMICO.md); la publicación anterior está documentada en [evidencia de privacidad](privacidad/evidencia-validacion.json). Cambios locales posteriores se distinguen de una publicación nueva.

**Implementación:** implementado, parcial, pendiente o propuesta futura. **Validación:** documental/datos públicos, sintética/local, publicación verificada, diseño académico o pendiente. Se elimina el uso ambiguo de «real/piloto» para datos oficiales o pruebas de interfaz: no hay un piloto con participantes.

| ID | Requisito | Implementación | Validación / evidencia | Pendiente que no se da por resuelto |
| --- | --- | --- | --- | --- |
| DAT-01 | Integrar 16 alcaldías | implementado | Datos públicos preparados, catálogo y calidad en `data/processed/mapa_alcaldias/` | Actualización periódica y revisión independiente de todas las fuentes |
| DAT-02 | Indicadores interpretables | implementado | Fuente, año, población y unidad; tres hallazgos en `docs/entrega/HALLAZGOS_Y_DECISIONES.md` | No extrapolar demanda desde población ni mezclar edades/periodos |
| DAT-03 | Controles de calidad | implementado | Unicidad, geometrías, rangos y conciliación en `calidad_mapa.json` y pruebas | No equivalen a auditoría semántica, anonimización ni reproducción de originales ausentes |
| ACA-01 | Evidencia para decidir | implementado como prototipo | Hallazgos de cobertura, volumen demográfico y vacío documental, cada uno con decisión y límite | Comprensión y utilidad con usuarios |
| ACA-02 | Programa social | implementado como diseño | `docs/entrega/FICHA_PROGRAMA_SOCIAL.md`: población, acceso, actores, recursos y seguimiento | Responsable efectivo, convenios, piloto autorizado y resultados con familias |
| UI-01 | Consulta y navegación | implementado | Streamlit/Flutter publicados; fuentes de publicación en evidencia 1.1. Accesos conservados a mapa, comparación, propuestas, búsqueda, simuladores y privacidad | Accesibilidad completa y teléfono físico |
| UI-02 | Conservar valores en búsqueda | implementado | Pruebas de recorrido en Streamlit y Flutter; en modo gratuito Flutter abre Streamlit con solo la sección | Evaluación de comprensión con usuarios |
| UI-03 | Resultados pendientes | implementado | Reglas de filtros y pruebas sintéticas/locales | Revisión con usuarios |
| UI-04 | Accesibilidad completa | parcial | Pruebas en anchos emulados y controles de interfaz | Teclado, lector, foco, ampliación y hardware de forma sistemática |
| ALG-01 | Matching explicable | implementado | `centros-v1`; 114 casos en `data/evaluacion_algoritmo/`; métricas, motivos y restricciones | Disponibilidad y centros verificados para operación |
| ALG-02 | Evaluar alternativas | parcial | Referencia de máxima cardinalidad y contraejemplo; 100 permutaciones con semilla | Evaluación poblacional, criterios de equidad y cualquier modelo avanzado exigido por rúbrica |
| ALG-03 | Separar recomendación/confirmación | implementado en demo | Etiquetas y servicios internos separados | Admisión y convenio institucional real |
| PRI-01 | Gobernanza y aviso | parcial | Informe/aviso 1.1, inventario, responsabilidades, ARCO y conservación como diseño | Cotejo jurídico, contacto efectivo, retención y controles operativos probados |
| PRI-02 | Demo sin registro familiar | implementado | Datos sintéticos y directorio institucional; enlaces no transportan contactos ni filtros | Auditoría de logs, cookies y proveedores del alojamiento |
| OPE-01 | Directorio operativo y cupos | parcial | Directorio documental, fuente y periodo por ficha | No equivale a centro verificado para convenio ni garantiza vacantes; Iztapalapa: 0/42 con dato fechado incorporado |
| OPE-02 | Seguimiento transaccional | parcial | Servicios internos y pruebas SQLite | Roles, canales, PostgreSQL y operación autorizada |
| INT-01 | Entregas del equipo | implementado localmente | Contratos, loaders, simuladores y créditos de Marlon/Karla/Azael | Revisión independiente de fuentes originales restantes |
| DAT-04 | Movilidad/CONAPO | parcial | Procesados y validadores; se distinguen proyección y relación ruta-parada | Originales, cruce territorial y tiempos de viaje no disponibles |
| B2B-01 | Escenarios y costos | parcial | Cinco PDF cotejados, página impresa/PDF, fórmula y 27 escenarios de sensibilidad en `data/analisis_cierre/` | Costo completo de intervención, recursos comprometidos y ahorro atribuible; flujos B2G no son recaudación adicional |
| DEP-01 | Publicación | implementado | Firebase Hosting y Streamlit públicos verificados en evidencia de publicación | Cambios posteriores requieren verificación de despliegue; cuotas gratuitas pueden pausar |
| ACA-03 | Entrega académica | parcial | Cierre PDF/Markdown, anexos CSV/JSON y guion de defensa | Revisión docente, presentación del equipo y requisitos de piloto/modelo avanzado si la rúbrica los exige |

## Responsabilidades y límites vigentes

Marlon: arquitectura, interfaz e integración; Karla: datos/GIS y aportación jurídica; Azael: simuladores y análisis empresarial. Los roles de institución, centro y responsable del piloto son hipotéticos hasta acuerdo efectivo. No se atribuye participación por aparecer como fuente o antecedente.

La capa tecnológica y parte del análisis están preparadas. No se acreditan familias participantes, atención recibida, empleo generado, ahorro observado, impacto causal, certificación ISO ni cumplimiento jurídico integral. Las fuentes verificadas de costos no validan automáticamente cada fuente del repositorio.

El cierre separa tres escalas: datos oficiales/documentales, funcionamiento con escenarios sintéticos y operación/impacto real pendiente. Una aplicación publicada no cambia esa distinción.
