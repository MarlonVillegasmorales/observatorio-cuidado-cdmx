"""Desde la raíz: python -m scripts.evaluar_matching."""
import argparse
import csv
import json
from pathlib import Path

from cuidado.services.evaluacion_matching import construir_evaluacion


def guardar(carpeta, permutaciones=100, semilla=42):
    resultado = construir_evaluacion(permutaciones, semilla)
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / "evaluacion.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=2)+"\n", encoding="utf8")
    metricas = [c["metricas"] for c in resultado["casos"]]
    filas = [{"caso": c["metricas"]["caso"], "orden": i, **r} for c in resultado["casos"] for i, r in enumerate(c["resultados"])]
    for nombre, datos in [("escenarios.csv", metricas), ("asignaciones.csv", filas)]:
        with (carpeta / nombre).open("w", encoding="utf8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(datos[0]))
            writer.writeheader()
            writer.writerows(datos)
    print(json.dumps({"casos": resultado["numero_casos"], "permutaciones": resultado["permutaciones"], "salida": str(carpeta)}, ensure_ascii=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--salida", type=Path, default=Path(__file__).resolve().parents[1]/"data/evaluacion_algoritmo")
    parser.add_argument("--permutaciones", type=int, default=100)
    parser.add_argument("--semilla", type=int, default=42)
    args = parser.parse_args()
    guardar(args.salida, args.permutaciones, args.semilla)
