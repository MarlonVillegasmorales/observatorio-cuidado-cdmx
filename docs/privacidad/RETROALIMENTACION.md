# Corrección de privacidad 1.1 · 30 de noviembre de 2026

Revisión de los dos PDF aportados por el usuario y de las ocho observaciones docentes. Se publica una propuesta académica coherente, no un piloto operativo ni un dictamen de cumplimiento. Se conservan mapa, directorio, búsquedas, simuladores y demás funciones existentes.

## Documentos vigentes y trazabilidad

- [Informe corregido](informe-v1.1.md) y [PDF descargable](../../cliente_flutter/assets/privacidad/informe.pdf).
- [Aviso corregido](aviso-v1.1.md) y [PDF descargable](../../cliente_flutter/assets/privacidad/aviso.pdf).
- [Inventario común](../../cliente_flutter/assets/privacidad/inventario.json), reproducido sin diferencias en ambos documentos.
- [Resumen compartido de pantalla](../../cliente_flutter/assets/privacidad/aviso.json): versión, fecha, alcance, cambios y datos de navegación por plataforma.
- [Informe original 1.0](originales/informe-v1.0.pdf) y [aviso original 1.0](originales/aviso-v1.0.pdf), conservados sin modificación.
- [Evidencia de validación](evidencia-validacion.json): comandos, resultados y hashes del contenido revisado. Los hashes identifican artefactos, no acreditan privacidad ni anonimización.

## Respuesta a las ocho observaciones

| Observación | Corrección académica incorporada | Verificación o decisión pendiente fuera del documento |
| --- | --- | --- |
| 1. Escenario y régimen | Asociación privada ficticia de orientación en Iztapalapa; responsable hipotético, sin atribuir acuerdos. El aviso usa particulares; el informe conserva la comparación pública | Si se abre el piloto: entidad real, domicilio, canal y revisión jurídica |
| 2. Actual y futuro | Tarjeta de privacidad del visitante diferenciada para Streamlit y Flutter Web, separada del piloto. Se documentan API y configuración de estadísticas | Consolas, cookies/IP, registros, proveedores, accesos y retención de producción no comprobados |
| 3. Inventario | Mismos campos y reglas en ambos documentos. Se excluyen nombre del menor, ingresos, empleador, domicilio exacto e historial laboral. Se elimina la elegibilidad indeterminada | Revisar cambios de alcance antes de añadir campos; no existe captura real nueva |
| 4. Salud y consentimiento | Centro recibe inscripción directamente bajo su responsabilidad. Salud/alergias/discapacidad identificables son sensibles; consentimiento escrito y representación cuando proceda. No pasan por Observatorio | Procedimientos reales de cada centro y representación deben comprobarse si hay inscripción |
| 5. Finalidades | Orientación primaria; indicadores con fuentes públicas. No se reutilizan solicitudes personales para investigación opcional | Cualquier uso posterior exige fundamento y aviso/decisión previa adecuados |
| 6. Derechos y mecanismos | Rol de enlace, acuse, verificación proporcional, ARCO, revocación, destinatarios, cierre, 30 días de aclaraciones y respaldos propuestos de hasta 90 días. Empresas solo reciben agregado público o sintético | Canal atendido y domicilio reales; validar cómputo legal, justificación de plazos y ejecutar/probar eliminación antes del piloto |
| 7. CDMX | Apartado 5.3 incorpora referencia docente al decreto del 13/07/2026 y artículos 20–23/ARCOP para comparar régimen público; no se mezclan con aviso privado | Cotejo oficial del texto vigente, transitorios y autoridad bloqueado por red; no se declara revisión jurídica concluida |
| 8. Seguridad y referencias | Matriz con prioridad razonada, control actual/propuesto, rol, evidencia y riesgo residual; referencias directas. Se retiran afirmaciones de calidad/reproducción no respaldadas por esta ejecución | Revisar contenido humano de fuentes y PDF originales de soporte; pruebas de columnas o cero nulos no demuestran anonimización. Referencias oficiales e ISO requieren cotejo |

## Validación y límites

Se ejecutan pruebas Python existentes y de privacidad, navegación desde Inicio, regreso al mapa y descarga de ambos PDF en navegador a 390 y 1440 px. Se inspecciona el diseño de los PDF renderizados. La suite verifica estructura, integración y comportamientos concretos; no certifica cumplimiento jurídico, hardware móvil, accesibilidad completa ni producción.

Flutter se validó con 3.47.9 / Dart 3.13.7, conservando el lockfile. Se ejecutaron análisis sin incidencias y 12 pruebas; Python completó 42 pruebas, incluidos enlaces directos y cálculo real en Streamlit. Se restauraron los accesos a búsqueda y simuladores junto a las propuestas, sin retirar funciones.

El modo gratuito de Flutter enlaza al Streamlit existente mediante `?seccion=busqueda` o `?seccion=simuladores`. Los enlaces solo contienen el nombre de la sección; no envían filtros ni cifras. Streamlit ejecuta la lógica Python mediante su interfaz. La API opcional se conserva sin activarla por defecto y no se usa Streamlit como API.

Firebase Hosting se mantiene en el proyecto existente sin vincular facturación. Google rechazó la habilitación autorizada de las APIs administrativas de Cloud Run/Functions porque exige una cuenta de facturación; ambas permanecieron deshabilitadas y no se desplegó un backend. Los planes gratuitos pueden pausar el servicio o rechazar operaciones al agotar cuotas; no se autoriza superar límites ni activar servicios de pago.

La validación de código, el push, la compilación y la comprobación del sitio público se registran como hechos separados en la evidencia. La configuración de logs/analítica y el cotejo jurídico siguen pendientes; no se presenta certificación de privacidad ni se abre captación real.

## Regeneración documental

Desde la raíz, con Python y `reportlab==4.4.9` disponibles, ejecutar `python scripts/generar_documentos_privacidad.py`. Se requieren las fuentes DejaVu en `/usr/share/fonts/truetype/dejavu`. No añade dependencias al runtime de la app. Editar Markdown, `inventario.json` y resumen de pantalla de manera coherente; la prueba `tests/test_privacidad.py` comprueba la coincidencia del inventario. Regenerar los PDF y revalidar descargas después de editar.

Los originales, fuentes Markdown y generador permiten revisar cambios futuros sin borrar aportaciones del equipo. No se habilitan formularios, canales ficticios ni recopilación de datos reales.

## Actualización de caché

Se corrigió el orden de las cabeceras de Hosting: las reglas específicas de entradas y privacidad se aplican después de las generales. Bootstrap y código principal usan una URL de actualización; Flutter carga `aviso-v1.1.json` y los PDF versionados para evitar versiones antiguas almacenadas en navegadores. El generador conserva también los nombres estables y los originales. Estas rutas se validan contra el contenido de las fuentes.

## Publicación comprobada

- Firebase Hosting: https://proyecto-cuidado-21dcb.web.app/ — despliegue confirmado; navegador público verificó aviso 1.1, descargas idénticas al checkout y apertura de búsqueda gratuita en Streamlit.
- Streamlit: https://observatorio-cuidado-cdmx-9tklh8utkwwfn6kgsjwtsf.streamlit.app/ — se despertó la aplicación suspendida por inactividad; en su iframe público se verificaron aviso 1.1, ambos PDF, recorrido completo de búsqueda y cálculo del simulador.
- Se comprobó que las cabeceras de entradas y privacidad ya exigen revalidación. La evidencia identifica release y hashes. Se mantienen originales y funciones existentes.
- No se vinculó facturación. Se utilizan los servicios gratuitos existentes; al agotar cuotas o por inactividad pueden pausarse. No se despliega una API de pago ni se usan límites de facturación como sustituto de una cuota gratuita.

Las verificaciones de alojamiento y funcionamiento no resuelven por sí mismas el cotejo jurídico ni la auditoría de registros/analítica; esos pendientes continúan identificados en el informe.
