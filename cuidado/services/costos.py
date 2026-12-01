"""Costos indicativos reconstruibles; no son presupuesto ni retorno medido."""
from decimal import Decimal, ROUND_HALF_UP
import json

from cuidado.config import ROOT_DIR

INSUMOS = ROOT_DIR / "data/analisis_cierre/insumos_costos.json"


def cargar_insumos():
    return json.loads(INSUMOS.read_text(encoding="utf8"))


def calcular_costos(insumos=None):
    x = cargar_insumos() if insumos is None else insumos
    nombres = ["costo_total_mdp_2024", "centros_propuestos", "plazas_por_centro_tipo", "inpc_base_dic_2024", "inpc_objetivo_oct_2026", "costo_contratacion_bmv_2025"]
    d = {k: Decimal(str(x[k])) for k in nombres}
    if any(not v.is_finite() or v <= 0 for v in d.values()):
        raise ValueError("Los insumos de costo deben ser finitos y positivos")
    base = d["costo_total_mdp_2024"] * 1_000_000 / d["centros_propuestos"]
    factor = d["inpc_objetivo_oct_2026"] / d["inpc_base_dic_2024"]
    actualizado = base * factor
    return {"costo_base_centro": base, "factor_inpc": factor,
            "costo_actualizado_centro": actualizado,
            "costo_plaza_ocupacion_plena": actualizado/d["plazas_por_centro_tipo"],
            "costo_contratacion_referencia": d["costo_contratacion_bmv_2025"]}


def repartir_costo(costo, porcentaje_privado, empresas):
    costo, p, n = (Decimal(str(v)) for v in (costo, porcentaje_privado, empresas))
    if not all(v.is_finite() for v in (costo, p, n)) or costo <= 0 or not 0 <= p <= 100 or n <= 0 or n != int(n):
        raise ValueError("Reparto inválido")
    privado = costo * p / 100
    return {"aporte_privado": privado, "aporte_publico": costo-privado, "aporte_por_empresa": privado/n}


def centavos(valor):
    return Decimal(valor).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
