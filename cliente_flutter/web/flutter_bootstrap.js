{{flutter_js}}
{{flutter_build_config}}

// El parámetro evita reutilizar los archivos que versiones anteriores
// publicaron con una política de caché inmutable.
for (const build of _flutter.buildConfig.builds) {
  if (build.mainJsPath) {
    build.mainJsPath += '?release=privacidad-1.1-gratis';
  }
}

_flutter.loader.load({
  serviceWorkerSettings: {
    serviceWorkerVersion: {{flutter_service_worker_version}}
  }
});
