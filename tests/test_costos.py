from decimal import Decimal
import pytest

from cuidado.services.costos import calcular_costos, cargar_insumos, centavos, repartir_costo


def test_conversion_de_unidades_actualizacion_y_reparto_conservan_total():
    x = {"costo_total_mdp_2024": "2", "centros_propuestos": 2,
         "plazas_por_centro_tipo": 100, "inpc_base_dic_2024": "100",
         "inpc_objetivo_oct_2026": "150", "costo_contratacion_bmv_2025": "30000"}
    r = calcular_costos(x)
    assert r["costo_actualizado_centro"] == Decimal("1500000")
    assert r["costo_plaza_ocupacion_plena"] == Decimal("15000")
    reparto = repartir_costo(r["costo_actualizado_centro"], 25, 10)
    assert reparto["aporte_publico"]+reparto["aporte_privado"] == r["costo_actualizado_centro"]
    assert reparto["aporte_por_empresa"] == Decimal("37500")


def test_reconstruye_cifras_publicadas_desde_insumos_fuente():
    costos = calcular_costos()
    assert centavos(costos["costo_actualizado_centro"]) == Decimal("14624331.31")
    assert centavos(repartir_costo(costos["costo_actualizado_centro"], 25, 40)["aporte_por_empresa"]) == Decimal("91402.07")
    x = cargar_insumos()
    x["inpc_base_dic_2024"] = "0"
    with pytest.raises(ValueError):
        calcular_costos(x)


@pytest.mark.parametrize("porcentaje,empresas", [(101, 10), (25, 0), (25, 1.5)])
def test_rechaza_repartos_no_interpretables(porcentaje, empresas):
    with pytest.raises(ValueError):
        repartir_costo(100, porcentaje, empresas)
