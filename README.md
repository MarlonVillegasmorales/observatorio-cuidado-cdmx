# Observatorio de la Economía del Cuidado CDMX

Proyecto académico y prototipo de observatorio de datos para comprender la
economía del cuidado en las 16 alcaldías de Ciudad de México. Su propósito es
convertir datos en evidencia para decisiones y explorar una vinculación B2B2C
con centros comunitarios; no es una plataforma de contratación ni demuestra
todavía un piloto social real.

La propuesta académica del PDF `PROBLEMA PROTOTÍPICO 7° SEM LCDN 2026-2.pdf`
plantea la secuencia datos → evidencia → decisión → programa de innovación
social (pp. 4–5 y 18).
El [análisis académico](docs/ANALISIS_PROBLEMA_PROTOTIPICO.md) distingue ese
caso didáctico de lo que ya está implementado en este repositorio.

## Alcance comprobado

- **Actual:** mapa y directorio documental, comparación, propuesta pública,
  alianza público privada, búsqueda sintética, simuladores, proyecto y privacidad.
  Flutter mantiene consulta territorial y abre las herramientas Python en Streamlit gratuito.
- **Datos:** ETL reproducible y GeoParquet preparado para 16 alcaldías, con
  metadata y reporte de calidad.
- **Vinculación:** matching explicable por tipo, días, horario, distancia
  geográfica y cupo; las ofertas y solicitudes de la demostración son
  sintéticas.
- **Límites:** no hay centros verificados, personas participantes, convenio,
  confirmación operativa ni impacto social medido. Las aplicaciones sí están publicadas.

El estado verificable, los criterios de aceptación y los bloqueos están en
[Requisitos y avances](docs/REQUISITOS_Y_AVANCES.md). El propósito, la
arquitectura y las responsabilidades están en
[CONTEXTO_PROYECTO.md](CONTEXTO_PROYECTO.md).

## Entrega y publicación

- [Guía visual de estudio y defensa individual](docs/entrega/guia_estudio_final/README.md): 20 infografías, 31 preguntas y kit sin conexión.
- [Cierre académico en lenguaje claro (PDF)](docs/entrega/CIERRE_ACADEMICO.pdf) y [texto editable](docs/entrega/CIERRE_ACADEMICO.md).
- [Anexo técnico separado (PDF)](docs/entrega/ANEXO_TECNICO.pdf): códigos, archivos, cálculos y métodos para una revisión especializada.
- [Tres hallazgos y decisiones](docs/entrega/HALLAZGOS_Y_DECISIONES.md).
- [Ficha del programa social propuesto](docs/entrega/FICHA_PROGRAMA_SOCIAL.md).
- [Fuentes, páginas y reconstrucción de costos](docs/entrega/TRAZABILIDAD_COSTOS.md).
- [Evaluación sintética del algoritmo](docs/entrega/EVALUACION_ALGORITMO.md): 114 casos, 100 permutaciones y referencia de máxima cardinalidad.

Sitios publicados: https://proyecto-cuidado-21dcb.web.app/ y https://observatorio-cuidado-cdmx-9tklh8utkwwfn6kgsjwtsf.streamlit.app/. La evidencia de publicación registra la revisión que se comprobó; cambios locales posteriores no implican despliegue automático de Flutter. Se utilizan recursos gratuitos existentes, sin facturación vinculada y sujetos a cuotas/inactividad.

Reconstruir análisis desde la raíz: `python -m scripts.construir_cierre_academico`. Para renderizar PDF, `python scripts/generar_informe_cierre.py` con ReportLab 4.4.9 y fuentes DejaVu. No se modifica el motor de recomendación; se documentan sus límites.

## Ejecución local (Python 3.12)

Desde `D:\git\observatorio-cuidado-cdmx`:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app_dashboard.py
```

Para validar cambios:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

La configuración del intérprete local está en
[.vscode/settings.json](.vscode/settings.json) y usa una ruta relativa a
`${workspaceFolder}`.

## Documentación relacionada

- [Privacidad: corrección 1.1 y respuesta a retroalimentación](docs/privacidad/RETROALIMENTACION.md)
- [Créditos y procedencia](CREDITOS.md)
- [Integración consolidada](docs/INTEGRACION_CONSOLIDADA.md)
- [Análisis del problema prototípico](docs/ANALISIS_PROBLEMA_PROTOTIPICO.md)
- [Requisitos y avances](docs/REQUISITOS_Y_AVANCES.md)
- [Arquitectura y límites](docs/ARQUITECTURA.md)
- [Contratos de integración](docs/CONTRATOS.md)
- [Inventario del repositorio](docs/INVENTARIO_REPOSITORIO.md)
- [Evidencia del segundo avance](docs/SEGUNDO_AVANCE.md)
- [Despliegue en Streamlit](docs/STREAMLIT.md)
- [Cliente Flutter](cliente_flutter/README.md)

## Repositorio y procedencia

El repositorio activo es
[MarlonVillegasmorales/observatorio-cuidado-cdmx](https://github.com/MarlonVillegasmorales/observatorio-cuidado-cdmx).
Conserva el historial y los créditos del repositorio original
[KarlaKsanova/ECONOMIA-DEL-CUIDADO](https://github.com/KarlaKsanova/ECONOMIA-DEL-CUIDADO),
documentado como `upstream`. Marlon administra el repositorio activo; la publicación
existente y sus comprobaciones están registradas en la evidencia de privacidad.

### Discapacidad y cuidados

Propuesta pública muestra un contexto histórico de CDMX (ENUT 2019, análisis de Evalúa), separado de los indicadores infantiles. Comparar muestra tres hallazgos y decisiones. Ambas apps leen `cliente_flutter/assets/data/contexto_cuidados.json`, generado con `.venv/bin/python -m scripts.preparar_contexto_cuidados`. Fuente cotejada y alcance en `data/analisis_cierre/contexto_discapacidad.json`. No se recopilan diagnósticos ni se certifica accesibilidad de centros; el enfoque infantil en Iztapalapa se conserva.

### Demostración de los dos enfoques

Inicio → Comparar los dos enfoques → Alianza permite elegir Favorable, Central y Adverso. Se compara el financiamiento del mismo centro tipo de 117 lugares; se mantienen fijos los presupuestos públicos y la aportación por empresa del caso central. Los perfiles son supuestos exploratorios, sin calibración empírica ni probabilidades. No representan compromisos de gasto ni atención real.

- [Ficha de demostración y guion](docs/entrega/DEMOSTRACION_ENFOQUES.md) y [PDF](docs/entrega/DEMOSTRACION_ENFOQUES.pdf).
- [Escenarios y cálculos CSV](docs/entrega/ESCENARIOS_ENFOQUES.csv).
- Supuestos: `data/analisis_cierre/supuestos_comparacion.json`; cálculo canónico: `cuidado/services/comparacion_enfoques.py`.
- Ambas apps leen el mismo `cliente_flutter/assets/data/comparacion_enfoques.json`. Reconstruir con `.venv/bin/python -m scripts.construir_cierre_academico` y `python scripts/generar_informe_cierre.py`.

### Interfaz por tareas

Proyecto contiene cuatro bloques breves. Los hallazgos están en Comparar; la cobertura, el programa propuesto y el contexto de discapacidad, en Propuesta pública; los perfiles financieros, en Alianza; la evaluación, en Búsqueda demo; y el reparto editable, en Simuladores. El aviso integral se consulta dentro de la app mediante el vínculo permanente Aviso de privacidad. Las descargas del recorrido son CSV del escenario seleccionado.

El [inventario de redistribución](docs/redisenio/INVENTARIO.md) conserva el destino y respaldo de cada bloque; la [validación](docs/redisenio/VALIDACION.json) separa las comprobaciones locales de la publicación. `python -m scripts.preparar_redisenio` reconstruye lecturas y CSV desde las fuentes existentes; también se ejecuta al reconstruir el cierre académico.

### Cierre de entrega: economía, calidad y demostración

Simuladores permite introducir el costo anual de intervención, calcular beneficio neto hipotético y comprobar si el punto de equilibrio supera el 100% de reducción de bajas. Alianza explica el faltante y el umbral de empresas, manteniendo los presupuestos del caso central. Mapa incorpora completitud documental y el cotejo histórico de cinco fichas.

El [estado y la evidencia del cierre](docs/entrega/cierre_final/ESTADO_Y_EVIDENCIA.md) incluye el [guion de exposición](docs/entrega/cierre_final/GUION_EXPOSICION.md), [casos institucionales publicados](docs/entrega/cierre_final/CASOS_REALES_Y_LIMITES.md), [auditoría](docs/entrega/cierre_final/AUDITORIA_CINCO_FICHAS.md) y [revisión técnica de comprensión](docs/entrega/cierre_final/REVISION_COMPRENSION_TECNICA.md). No hubo participantes humanos ni se presentan respuestas inventadas. Los recorridos son reproducibles con `python scripts/verificar_cierre_navegador.py` y `python scripts/verificar_cierre_flutter.py`, con Playwright y Chromium disponibles; las variables de URL documentadas en esos scripts permiten verificar las webs públicas.
