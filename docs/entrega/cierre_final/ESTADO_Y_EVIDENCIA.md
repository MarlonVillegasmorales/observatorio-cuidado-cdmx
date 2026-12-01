# Cierre de las mejoras de entrega

## Implementado

- Simuladores: costo anual de intervención opcional, beneficio neto condicional, bajas/porcentaje de reducción necesarios para equilibrar y alerta si supera el 100% o no hay bajas de referencia. Se distingue costo desconocido de cero. Se muestra el caso de efecto cero y se exportan parámetros/resultados actuales en CSV.
- Alianza: explicación aritmética del saldo y umbral de empresas con aportación y presupuesto público fijos. Los perfiles requieren 24, 40 y 64 empresas; en el adverso de 20 empresas, faltan 44 para alcanzar el umbral. Los CSV conservan estos datos. No se predice participación ni ahorro real.
- Mapa: calidad de información por territorio y cinco fichas cotejadas contra el documento histórico del Congreso CDMX. Se revisan nombre, domicilio y horario; capacidad actual, edades, accesibilidad y vacantes no se acreditan. Se registra la variante Yunuén/Yunúen sin renombrar el directorio.
- Revisión técnica de comprensión: cinco tareas, a 360 y 1440 px, mediante navegador. Se usan una sede real documentada y supuestos sintéticos. Por falta de tiempo no participan personas usuarias; no se inventan encuestas ni respuestas.
- Exposición: guion de aproximadamente seis minutos y dos casos institucionales publicados, Apolocalco y Grupo BMV. Son antecedentes documentales, no participantes ni pruebas de impacto del proyecto.

## Verificación local

77 pruebas Python y 21 Flutter aprobadas; análisis Flutter sin incidencias; compilación web release correcta. Los recorridos verifican beneficio 2,320 y equilibrio 16.23% en el caso explícito de costo 10,000, dos bajas y costo sintético por baja 30,800; también costo no recuperable, umbral de 64 empresas, CSV, privacidad interna/regreso y calidad documental.

Se corrigió una agrupación de semántica en la tarjeta Flutter del directorio para que el lector de pantalla conserve el texto del cotejo, y se evitó que las descargas de CSV provoquen un rerun innecesario en Streamlit.

## Archivos para la entrega

- GUION_EXPOSICION.md: recorrido oral y preparación.
- CASOS_REALES_Y_LIMITES.md: fuentes y alcance de los dos antecedentes publicados.
- AUDITORIA_CINCO_FICHAS.md/.csv: cotejo documental y límites por campo.
- REVISION_COMPRENSION_TECNICA.md: método, tareas y diferencia con prueba humana.
- RESULTADOS_RECORRIDO_TECNICO.csv: resultados observados; no son resultados de participantes.
- VALIDACION.json: estado de publicación separado por destino, pruebas y huellas de archivos.

Los documentos académicos, los originales de privacidad, el mapa, los simuladores existentes y el motor de recomendaciones se conservan. No se incorporaron registros de familias, diagnósticos ni nuevos servicios de pago.

## Estado de publicación comprobado después de enviar el código

Código de funciones: `2ee217c`, rama de trabajo `work`, enviado a `main`.

- Firebase: la CLI rechazó credenciales y solicita `login --reauth`. Esta revisión no fue publicada. La URL del nuevo JSON de calidad devuelve el HTML de fallback; no se confunde un HTTP 200 con la presencia del archivo. Se solicitó renovar la sesión mediante el script existente.
- Streamlit: la web pública ya muestra calidad/auditoría y cobertura; esas tareas pasaron a 360 px. Alianza no incluye todavía el apartado nuevo de umbral de empresas, incluso en sesión nueva. Se solicitó reinicio desde la cuenta administradora para terminar la actualización. Los recorridos locales completos a ambos anchos sí están registrados.

La publicación de funciones nuevas queda pendiente de esas dos acciones del propietario. No se vuelven a solicitar participantes: la alternativa acordada fue el recorrido técnico con casos institucionales publicados, con sus límites explícitos.
