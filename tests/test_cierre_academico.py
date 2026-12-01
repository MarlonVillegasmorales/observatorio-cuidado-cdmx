import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_documento_web_es_el_mismo_informe_revisado():
    documento = (ROOT / "docs/entrega/CIERRE_ACADEMICO.pdf").read_bytes()
    assert documento.startswith(b"%PDF-")
    assert documento == (ROOT / "cliente_flutter/web/entrega/CIERRE_ACADEMICO.pdf").read_bytes()


def test_hallazgos_conservan_universos_y_salidas_de_evaluacion():
    hallazgos = json.loads((ROOT / "data/analisis_cierre/hallazgos.json").read_text())["hallazgos"]
    assert len(hallazgos) == 3
    assert all(h["fuente"] and h["periodo"] and h["poblacion"] and h["limite"] and h["decision"] for h in hallazgos)
    evaluacion = json.loads((ROOT / "data/evaluacion_algoritmo/evaluacion.json").read_text())
    assert evaluacion["numero_casos"] == len(evaluacion["casos"]) == 114
    assert all(c["metricas"]["recomendadas"] + c["metricas"]["pendientes"] == c["metricas"]["solicitudes"] for c in evaluacion["casos"])
