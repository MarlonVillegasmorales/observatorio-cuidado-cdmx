# API mínima del observatorio

La API separa transporte HTTP de las reglas de negocio. Matching y simuladores
usan los servicios existentes en `cuidado/services`.

## Ejecutar localmente

```powershell
python -m uvicorn api.main:app --host 127.0.0.1 --port 8000
```

Health: `GET /api/health`

## Matching

`POST /api/matching`

```json
{
  "tipo": "infantil",
  "inicio": "09:00",
  "fin": "12:00",
  "dias": ["lun", "mar"],
  "radio_km": 10
}
```

Devuelve resultados explicables del servicio sintético y conserva motivos como
`compatible`, `sin_servicio_compatible`, `sin_compatibilidad_horaria`,
`fuera_de_radio` y `sin_cupo`.

## Simulador

`POST /api/simular`

Acepta las entradas numéricas validadas por el simulador canónico. Un
`costo_intervencion` ausente produce `beneficio_neto: null`; no se convierte en
ahorro cero.

## CORS y despliegue

La URL de Flutter se configura con `--dart-define=OBSERVATORIO_API_URL=<URL>`.
Los orígenes se separan con una variable `OBSERVATORIO_CORS_ORIGINS`.

`Dockerfile.api` prepara un contenedor Python. No existe un destino público
autorizado para este backend en la infraestructura disponible, por lo que
Flutter no se publica con una URL pública inexistente.

## Publicación académica sin facturación

La versión gratuita de Flutter no requiere desplegar esta API. Cuando `OBSERVATORIO_API_URL` está vacío (predeterminado), ofrece enlaces directos al Streamlit existente: `?seccion=busqueda` y `?seccion=simuladores`. Allí se ejecutan los servicios Python canónicos mediante su interfaz; Streamlit no se usa como API. No se envían filtros ni cifras por esos enlaces y no se duplican fórmulas en Dart. La variante API y sus pruebas se conservan para una URL explícita futura o desarrollo local.

Se verificó acceso a Firebase Hosting del proyecto existente. Google rechazó habilitar las APIs administrativas de Cloud Run/Functions porque el proyecto carece de cuenta de facturación. Ambas permanecieron deshabilitadas; no se desplegó backend ni se vinculó facturación. Esta observación no prueba la ausencia de servidores fuera del proyecto examinado.

Se utiliza Hosting existente sin activar un plan de pago y Streamlit Community Cloud. Los límites gratuitos pueden implicar pausa o indisponibilidad, no se propone superar cuotas ni contratar capacidad. Antes de cambiar de plan, recursos o proveedor se requiere una decisión expresa del propietario.
