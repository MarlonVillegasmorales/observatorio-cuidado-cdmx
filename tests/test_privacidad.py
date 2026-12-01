import json
from pathlib import Path

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "cliente_flutter/assets/privacidad"


def test_documentos_comparten_inventario_y_version_publicada():
    aviso = json.loads((ASSETS / "aviso.json").read_text(encoding="utf8"))
    assert (ASSETS / f"aviso-v{aviso['version']}.json").read_bytes() == (ASSETS / "aviso.json").read_bytes()
    inventario = json.loads((ASSETS / "inventario.json").read_text(encoding="utf8"))
    for nombre, campo in [("aviso", "archivo"), ("informe", "informe")]:
        documento = (ROOT / f"docs/privacidad/{nombre}-v{aviso['version']}.md").read_text(encoding="utf8")
        for fila in inventario:
            assert "| " + " | ".join(fila.values()) + " |" in documento
        pdf = ASSETS / aviso[campo]
        assert pdf.parent == ASSETS
        assert pdf.read_bytes().startswith(b"%PDF-")
        assert pdf.stat().st_size > 1000


def test_privacidad_desde_inicio_y_regreso_al_mapa():
    app = AppTest.from_file(str(ROOT / "app_dashboard.py"), default_timeout=90).run()
    app.button(key="inicio_privacidad").click().run()
    assert not app.exception
    assert app.session_state["seccion_activa"] == "Privacidad"
    textos = " ".join(str(e.value) for collection in (app.subheader, app.markdown, app.caption) for e in collection)
    assert "Privacidad al visitar esta app" in textos
    assert "gatherUsageStats = false" in textos
    assert "Versión 1.1" in textos
    assert "2026-11-30" in textos
    assert "no habilita captación de datos reales" in textos
    descargas = app.get("download_button")
    assert not descargas
    assert "Procedimiento académico ARCO, negativa y revocación" in textos
    app.button(key="volver_privacidad").click().run()
    assert app.session_state["seccion_activa"] == "Inicio"
    app.button(key="nav_mapa").click().run()
    assert not app.exception
    assert app.session_state["seccion_activa"] == "Mapa"
