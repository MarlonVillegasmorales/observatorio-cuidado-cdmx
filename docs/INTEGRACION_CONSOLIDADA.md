# Integración consolidada

## Estado vigente del cierre

Las aplicaciones están publicadas en Firebase Hosting y Streamlit; la evidencia de la revisión publicada está en `privacidad/evidencia-validacion.json`. El modo gratuito de Flutter abre búsqueda y simuladores en Streamlit. La API Python existe como opción explícita, pero no necesita un backend de pago para esta entrega. Se conservan mapa, comparación, propuestas, directorio y privacidad 1.1.

El cierre incorpora tres hallazgos, programa social propuesto, fuentes y fórmulas de costos y 114 casos sintéticos de evaluación: [entrega/CIERRE_ACADEMICO.md](entrega/CIERRE_ACADEMICO.md). Sus cambios posteriores se distinguen de la revisión que ya fue publicada. No se acreditan piloto, convenios, ahorro atribuible ni impacto real.

Las secciones siguientes documentan etapas anteriores de integración; sus restricciones de publicación se interpretan en el momento descrito, no como un bloqueo de la versión gratuita vigente.

## Rama y commits incorporados

La integración se preparó sobre `integracion/base-consolidada`, creada desde
`origin/main` en `a016a25`. Se conservaron los respaldos Flutter existentes.

| Aportación | Commit incorporado | Procedencia |
|---|---|---|
| ETL de CONAPO, movilidad y empresas sintéticas | `4c46b39` | `origin/entrega/karla-etl` |
| Parámetros y notebook de simuladores | `00c8c91` | `origin/entrega/azael-simuladores` |
| Cliente Flutter | `80ca9b5` | `feature/flutter-mobile-mvp` |

La documentación Flutter de `d8fa8d4` no agregó cambios porque ya estaba
incorporada en la base. Las ramas de navegación, mapa, comparación y
rediseño no se copiaron de nuevo: sus cambios útiles ya eran ancestros de la
base. Se omitieron diagnósticos y versiones históricas que duplicaban esa
funcionalidad.

## Correcciones y procedencia

- `ETL_Datos/` conserva los CSV y scripts originales de Karla. El nuevo
  [cargador canónico](../cuidado/pipelines/entregas.py) valida los procesados
  disponibles antes de consumirlos.
- CONAPO se marca como proyección 2021–2030; movilidad conserva relaciones
  ruta-parada y no las convierte en tiempos de viaje; las empresas se marcan
  como sintéticas y los códigos postales se leen como texto.
- La relación TR13/SEMOVI no se corrige silenciosamente. Si aparece en una
  fuente futura, la validación falla y exige revisar el origen.
- `simulador_b2b_b2g_parametros.csv` conserva el original recibido. La copia
  [canónica](../data/processed/simulador_b2b_b2g_parametros.csv) repara su
  estructura sin inventar valores y deja `costo_intervencion` vacío.
- [simulador_b2b_b2g.py](../cuidado/services/simulador_b2b_b2g.py) es la única
  implementación reutilizable. Separa ahorro bruto, impuestos ISN y
  aportaciones patronales; no calcula beneficio neto sin costo de intervención.
- Flutter recupera sus 34 archivos fuente y consume
  [alcaldias.json](../cliente_flutter/assets/data/alcaldias.json), derivado
  del GeoParquet territorial existente. No se versionan `build`, `.dart_tool`,
  configuración local ni secretos.

## Arquitectura resultante

Streamlit continúa siendo la aplicación principal y usa `cuidado/ui`,
`cuidado/services`, `cuidado/domain`, `cuidado/database` y
`cuidado/pipelines`. La integración de entregas ocurre mediante loaders
explícitos; no se ejecutan ETL ni notebooks durante una visita.

Flutter Web es un cliente independiente. Para esta fase usa archivos estáticos
preparados, no Streamlit como API y no un servicio HTTP adicional. El matching
y los simuladores permanecen en Python; la API posteriormente implementada tiene contrato, validación y CORS documentados; el modo gratuito actual usa enlaces a Streamlit.

## Ejecución local

Desde `D:\git\observatorio-cuidado-cdmx`:

```powershell
python -m streamlit run app_dashboard.py
```

```powershell
cd cliente_flutter
flutter pub get
flutter run -d chrome
```

El ETL integrado solo puede regenerar los procesados cuando se incorporen las
fuentes originales no incluidas en esta copia:

```powershell
python ETL_Datos\03_Scripts_Python\etl_movilidad_conapo.py
```

La aplicación no ejecuta ese comando automáticamente.

## Validación y límites

Las pruebas focalizadas validan 16 alcaldías, 22.532 relaciones de movilidad,
50 empresas sintéticas y 30 escenarios financieros. También se comprueban
valores finitos, rangos y ausencia de beneficio neto sin costo de intervención.

Los procesados no sustituyen la revisión de las fuentes originales. Las
proyecciones no son conteos observados, las empresas son sintéticas y una
relación ruta-parada no representa tiempo de viaje ni disponibilidad de
servicio. Flutter conserva pantallas demostrativas de búsqueda y comparación;
no ofrece reservas, centros verificados ni impacto social.

La publicación requiere revisar los resultados en Streamlit y Flutter Web,
confirmar accesibilidad, incorporar fuentes originales con autorización y
ejecutar las pruebas completas en el entorno de publicación. No se hizo push,
despliegue ni integración a `main`.

## Estado funcional y Firebase

Flutter está dividido en pantallas verificables: Inicio, consulta territorial,
comparación y búsqueda demostrativa. El mapa y comparación consumen
`cliente_flutter/assets/data/alcaldias.json`, generado por
`python scripts/generar_json_flutter.py` desde el parquet preparado del mapa.
El generador valida las 16 claves oficiales, nombres con acentos, periodos,
unidades, duplicados y valores faltantes; no reemplaza faltantes por cero ni
suma silenciosamente grupos incompletos.

Las tarjetas de Inicio navegan a las mismas secciones que la barra inferior.
El mapa territorial consume `cliente_flutter/assets/data/alcaldias.geojson`,
derivado de las geometrías oficiales preparadas en
`data/processed/mapa_alcaldias/alcaldias.geojson`. Se dibuja localmente sin
teselas externas y permite seleccionar por polígono o lista. Si falla la
cartografía, la consulta por lista conserva los 16 indicadores.

La comparación usa proporciones observadas derivadas del Censo 2020 para 0–14
y 60 años o más. La búsqueda conserva filtros, permite retroceder y
restablecer, y muestra explícitamente que su resultado es un ejemplo fijo
predefinido, sin consultar disponibilidad ni ejecutar el matching Python.
En esa fase no existían la pantalla de simuladores ni la API Python. Actualmente ambas están implementadas y el modo gratuito abre las herramientas en Streamlit. Cualquier integración HTTP debe aceptar entradas validadas y devolver errores;
no debe duplicar fórmulas Dart ni usar Streamlit como API.

El notebook vigente es `modulo_b2b_b2g.integracion.ipynb`. Importa la
implementación canónica de `cuidado/services/simulador_b2b_b2g.py`, usa el CSV
corregido de `data/processed/simulador_b2b_b2g_parametros.csv` y valida los 30
escenarios desde una raíz portátil. `modulo_b2b_b2g.ipynb` permanece como
histórico de procedencia y no es la versión vigente.

Firebase Hosting tiene configuración local en `firebase.json`. Usa
`cliente_flutter/build/web` como directorio público, reescribe rutas a
`index.html`, evita caché persistente de `index.html` y excluye mapas de código
fuente. En la etapa inicial faltaba seleccionar proyecto. Actualmente `.firebaserc` identifica `proyecto-cuidado-21dcb` y Firebase Hosting tiene publicación verificada.

## Matriz funcional

| Función | Streamlit | Flutter | Dependencia | Estado |
|---|---|---|---|---|
| Consulta territorial 16 alcaldías | Implementada | Implementada con JSON local | Datos preparados | Verificada localmente |
| Mapa y selección por lista | Implementada en Streamlit | Geometrías GeoJSON locales con selección | Recurso GeoJSON | Verificada por pruebas |
| Comparación | Implementada | Implementada con Censo 2020 | Datos preparados | Verificada localmente |
| Matching sintético | Servicio Python canónico | Enlace a Streamlit; API opcional | Streamlit gratuito existente | Publicación verificada |
| Simuladores B2B/B2G | Servicio Python canónico | Enlace a Streamlit; API opcional | Streamlit gratuito existente | Publicación verificada |
| Información y créditos | Implementada | Implementada | Documentación local | Verificada |

## Publicación y bloqueo del backend

- PR integrado: `MarlonVillegasmorales/observatorio-cuidado-cdmx#7`.
- SHA de integración: `d8fb528069250d47e968b0dc3480f9730e57d9a7`.
- Streamlit público registrado: `https://observatorio-cuidado-cdmx-9tklh8utkwwfn6kgsjwtsf.streamlit.app/`.
- Firebase Flutter está publicado en modo gratuito. La API HTTP no se despliega por defecto: las herramientas se abren en Streamlit, sin transmitir filtros por el enlace.
- `Dockerfile.api` y `docs/API_OBSERVATORIO.md` preparan el backend, pero no se
  desplegará hasta disponer de una plataforma Python autorizada.
- La vista previa de Flutter anterior no se considera evidencia de esta
  integración completa y no fue reemplazada.

Preparación reproducible:

```powershell
python scripts/generar_json_flutter.py
cd cliente_flutter
flutter pub get
flutter build web
firebase.json usa cliente_flutter/build/web como public
firebase deploy --only hosting
```

El último comando requiere iniciar sesión y seleccionar previamente un proyecto
Firebase existente; no se ejecutará desde esta integración. Streamlit conserva
su alojamiento independiente y no se utiliza como servidor de archivos ni API.

## Destino de revisión previsto en la etapa anterior

- Proyecto Firebase: `proyecto-cuidado-21dcb`.
- Sitio Hosting único identificado: `proyecto-cuidado-21dcb`.
- Canal previsto: `revision-integracion`, con caducidad de 7 días.
- `.firebaserc` asocia únicamente el proyecto predeterminado; no contiene
  credenciales ni selecciona otra cuenta.
- La vista previa no reemplaza el canal live ni el sitio principal.

## Cierre de validación local

Automatizado:
- Suite Python aprobada.
- `flutter analyze`, `flutter test` y `flutter build web` aprobados.
- JSON territorial generado desde el parquet preparado y probado contra 16
  claves únicas.

Recorrido navegador comprobado:
- Streamlit respondió en http://localhost:8501 y mostró Inicio, navegación y
  datos territoriales en el recorrido disponible.
- Flutter Web respondió en http://localhost:8080 y quedó renderizada su pantalla
  Inicio después de completar la carga inicial del motor web.

Comprobación manual pendiente en navegador:
- Clic normal por las cinco secciones de Flutter y recorrido de selección.
- Comparación con dos alcaldías.
- Restablecimiento de búsqueda y conservación entre secciones.
- Verificación física móvil y escritorio; las pruebas actuales usan tamaños
  emulados de 360, 390, 768 y 1440 px.
- Foco por teclado, 200 % de ampliación y estados de carga/error completos.

La búsqueda gratuita de Flutter abre Streamlit, que ejecuta el matching Python con oferta sintética. La variante HTTP se conserva para una API explícita. Ninguna modalidad acredita disponibilidad real ni genera reservas.
