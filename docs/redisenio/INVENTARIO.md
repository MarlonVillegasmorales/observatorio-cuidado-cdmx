# Inventario de redistribución

No se modifica el motor de búsqueda ni las fórmulas de costos. Los documentos académicos y sus fuentes permanecen en el repositorio.

| Bloque actual | Destino en ambas apps | Respaldo conservado | Comprobación de cierre |
| --- | --- | --- | --- |
| Propósito, funciones y estado académico | Proyecto: cuatro bloques breves | README, docs/entrega, INTEGRACIONES | Cuatro bloques y enlaces internos; sin finanzas ni PDF |
| Equipo y procedencia | Proyecto: créditos documentados | README: repositorio Marlon y original KarlaKsanova | Sin atribuir actores o integrantes no documentados |
| Tres hallazgos y decisiones | Comparar: desplegable de evidencia territorial | contexto_cuidados.json, hallazgos.json | Periodos y universos separados |
| Comparación financiera y tres perfiles | Alianza; presupuesto público en Propuesta pública | comparacion_enfoques.json, supuestos_comparacion.json, costos.py | Tarjetas, frase, barras y CSV del mismo perfil |
| Formulario de reparto empresarial | Simuladores | funciones/controles de Alianza originales | Recalcular al cambiar supuestos |
| Evidencia laboral, precedentes y límites CECI | Alianza: investigación desplegable | componentes originales y fuentes institucionales | Textos y fuentes conservados |
| Cobertura, distancias, expansión y costos | Propuesta pública: síntesis y respaldo desplegable | componentes originales, Evalúa e INPC | 5.5% y 10.7%, 0–2 años, 2023 |
| Ficha del programa social | Propuesta pública: resumen y ficha íntegra desplegable | FICHA_PROGRAMA_SOCIAL.md | Propuesta distinguida de operación real |
| Discapacidad y personas cuidadoras | Propuesta pública: contexto separado | contexto_discapacidad.json; Evalúa/ENUT 2019 | CDMX, 12+, cuidadores, no prevalencia |
| Recorrido sintético y evaluación | Búsqueda demo | evaluacion_algoritmo, comparacion_enfoques.json | Sin prometer plazas reales |
| Comparación de alcaldías | Comparar | mapa_alcaldias, directorio_infantil, ITER 2020 | 16 alcaldías; Iztapalapa y Cuauhtémoc; denominadores y periodos |
| Directorio y campos incompletos | Mapa | directorio_infantil.json | Por confirmar en horario, edades/capacidad o vacantes sin dato |
| Simuladores B2B/B2G | Simuladores, con enlaces desde enfoques | servicios y formularios actuales | Mantener cálculos e indicar supuestos |
| Aviso resumido y PDF | Privacidad: texto integral interno y regreso | aviso-v1.1.md y originales archivados | Vínculo permanente; ningún botón PDF |
| PDF académicos y ficha de enfoques | Fuera del recorrido; repositorio y archivos históricos | docs/entrega, docs/privacidad | Ninguna investigación eliminada |
| Exportación financiera global | CSV del escenario seleccionado | ESCENARIOS_ENFOQUES.csv y filas por escenario | Dos filas del perfil elegido con importes exactos |

## Contraste de cierre

- Las filas del inventario quedaron redistribuidas en ambas interfaces; los respaldos extensos permanecen desplegables en su sección.
- Se conservaron sin cambios el motor, los insumos de costos, las fórmulas, el directorio, las 16 alcaldías y el aviso fuente 1.1. Los SHA-256 están en VALIDACION.json.
- Las fuentes de cobertura requeridas coinciden con lo documentado: 5.5% y 10.7%, población de 0 a 2 años, CACI públicos de jornada completa, 2023. No se mezclan con la población de 0 a 4 años de 2020 ni el contexto de cuidadores de 2019.
- Los controles de reparto se mantienen en Simuladores; al cambiar empresas de 40 a 20 se recalcula la aportación. Los simuladores B2B/B2G y la búsqueda sintética conservan sus pruebas funcionales.
- Cada botón de descarga identifica el escenario y entrega sus dos filas exactas en CSV. No hay botones de PDF en el recorrido.
- El aviso integral procede del Markdown vigente, incluye inventario y derechos, abre dentro de la aplicación y regresa a la vista anterior.
- Firebase: rediseño publicado y recorrido comprobado en la URL pública a 360 y 1440 px.
- Streamlit: rediseño comprobado localmente a ambos anchos y código enviado a main; la URL pública aún muestra el cierre académico anterior. Falta que su instancia cargue la revisión nueva, mediante administración/reinicio del propietario.
