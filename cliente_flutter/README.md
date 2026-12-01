# Cliente Flutter

Primera fase visual del Observatorio de la Economía del Cuidado CDMX. La
aplicación contiene cinco destinos navegables: Inicio, Mapa, Comparar,
Búsqueda demo y Proyecto.

Esta fase usa Material 3, navegación inferior en pantallas estrechas y
navegación lateral desde 900 px. El mapa consume un archivo JSON estático
derivado del GeoParquet territorial preparado; no ejecuta ETL, no usa
Streamlit como API y no recoge datos personales. La búsqueda y comparación
siguen siendo demostrativas, sin API, persistencia ni reservas.

## Regenerar datos territoriales

Desde la raíz del proyecto:

```powershell
python scripts/generar_json_flutter.py
flutter build web
```

El comando lee `data/processed/mapa_alcaldias/indicadores_alcaldia.parquet`,
valida 16 alcaldías únicas y genera
`cliente_flutter/assets/data/alcaldias.json` de forma determinista.

## Funciones y límites

- Inicio: navegación y presentación del proyecto.
- Mapa: datos territoriales observados del Censo 2020.
- Comparar: proporciones observadas 0–14 y 60+ derivadas del Censo 2020.
- Búsqueda: recorrido de interfaz con resultado fijo predefinido; no realiza
  matching, consulta disponibilidad ni crea reservas.
- Proyecto: límites y procedencia.
- Simuladores: no están implementados en Flutter; no deben presentarse como
  conectados hasta contar con una API Python validada.

```powershell
flutter analyze
flutter test
flutter run -d chrome
```

## Versión gratuita publicada

El modo predeterminado conserva mapa, comparación, directorio, propuestas y privacidad en Flutter. Búsqueda y simuladores se abren en el Streamlit gratuito existente mediante enlaces de sección; no se pasan criterios personales o financieros por la URL. El código de integración HTTP se conserva y solo se activa si se define `OBSERVATORIO_API_URL` explícitamente.

Toolchain validado: Flutter 3.47.9 / Dart 3.13.7. Ejecutar `flutter pub get --enforce-lockfile`, `flutter analyze`, `flutter test` y `flutter build web --release --no-pub --no-web-resources-cdn`. El último parámetro empaqueta los recursos del motor para servirlos desde el propio Hosting. No se necesita un backend de pago. Mantener Firebase sin facturación vinculada; no se garantiza disponibilidad por encima de las cuotas gratuitas.
