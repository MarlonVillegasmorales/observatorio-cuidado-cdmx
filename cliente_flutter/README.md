# Cliente Flutter

Cliente publicado del Observatorio de la Economía del Cuidado CDMX. Mantiene Inicio, Mapa, Comparar, Propuesta pública, Alianza y Proyecto, con accesos a búsqueda, simuladores y privacidad. La integración gratuita abre las herramientas Python en Streamlit.

Esta fase usa Material 3, navegación inferior en pantallas estrechas y
navegación lateral desde 900 px. El mapa consume un archivo JSON estático
derivado del GeoParquet territorial preparado; no ejecuta ETL, no usa
Streamlit como API y no solicita registros familiares. Los metadatos de visitantes del alojamiento requieren auditoría aparte. La comparación utiliza datos preparados; la búsqueda trabaja con oferta sintética y no genera reservas. La API opcional se conserva, pero la versión gratuita utiliza enlaces a Streamlit.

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
- Búsqueda: abre la herramienta Python en Streamlit en modo gratuito; el matching usa oferta sintética, sin disponibilidad real ni reservas.
- Proyecto: límites y procedencia.
- Simuladores: acceso gratuito al cálculo Python en Streamlit; la variante HTTP queda disponible para una URL explícita.

```powershell
flutter analyze
flutter test
flutter run -d chrome
```

## Versión gratuita publicada

El modo predeterminado conserva mapa, comparación, directorio, propuestas y privacidad en Flutter. Búsqueda y simuladores se abren en el Streamlit gratuito existente mediante enlaces de sección; no se pasan criterios personales o financieros por la URL. El código de integración HTTP se conserva y solo se activa si se define `OBSERVATORIO_API_URL` explícitamente.

Toolchain validado: Flutter 3.47.9 / Dart 3.13.7. Ejecutar `flutter pub get --enforce-lockfile`, `flutter analyze`, `flutter test` y `flutter build web --release --no-pub --no-web-resources-cdn`. El último parámetro empaqueta los recursos del motor para servirlos desde el propio Hosting. No se necesita un backend de pago. Mantener Firebase sin facturación vinculada; no se garantiza disponibilidad por encima de las cuotas gratuitas.
