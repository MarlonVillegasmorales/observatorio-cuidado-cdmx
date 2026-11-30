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

Flutter no está instalado en esta máquina. Su suite se actualiza para la pantalla 1.1, pero no se declara ejecutada ni construido el cliente. Descargar el SDK oficial requiere `storage.googleapis.com`, bloqueado por la política de red. Firebase CLI se instaló fuera del checkout y `projects:list` no logró autenticar con las credenciales disponibles; el endpoint `firebasehosting.googleapis.com` también está bloqueado. No se sustituye Hosting con archivos aislados ni se cambia la URL de API o el resto de funciones para sortearlo.

Un push al repositorio y una publicación del alojamiento son hechos distintos. Antes de considerar publicada la web: verificar que Streamlit procese la revisión y descargar sus PDF; reconstruir Flutter con la URL de API vigente, analizar/probar, desplegar al sitio existente autorizado y comprobar ambos documentos y navegación en ese sitio. El contenido de producción no se considera verificado en este entorno.

## Regeneración documental

Desde la raíz, con Python y `reportlab==4.4.9` disponibles, ejecutar `python scripts/generar_documentos_privacidad.py`. Se requieren las fuentes DejaVu en `/usr/share/fonts/truetype/dejavu`. No añade dependencias al runtime de la app. Editar Markdown, `inventario.json` y resumen de pantalla de manera coherente; la prueba `tests/test_privacidad.py` comprueba la coincidencia del inventario. Regenerar los PDF y revalidar descargas después de editar.

Los originales, fuentes Markdown y generador permiten revisar cambios futuros sin borrar aportaciones del equipo. No se habilitan formularios, canales ficticios ni recopilación de datos reales.
