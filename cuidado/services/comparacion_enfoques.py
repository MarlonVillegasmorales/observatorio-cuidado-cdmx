"""Sensibilidad financiera de un mismo servicio; no estima impactos ni demanda."""
from decimal import Decimal, ROUND_CEILING
import json

from cuidado.config import ROOT_DIR
from cuidado.services.costos import calcular_costos, cargar_insumos, centavos


def cargar_supuestos():
    return json.loads((ROOT_DIR / 'data/analisis_cierre/supuestos_comparacion.json').read_text())


def comparar(ocupados, empresas, variacion_pct, *, costo_base=None, capacidad=None):
    """Presupuestos fijos del caso central; aportación unitaria empresarial fija.

    Se conserva precisión Decimal hasta publicar los resultados. Los excedentes
    no se convierten automáticamente en plazas, ahorros o beneficios sociales.
    """
    capacidad = cargar_insumos()['plazas_por_centro_tipo'] if capacidad is None else capacidad
    valores = [Decimal(str(v)) for v in (ocupados, empresas, variacion_pct, capacidad)]
    if any(not v.is_finite() for v in valores):
        raise ValueError('Los parámetros deben ser finitos')
    o, n, v, cap = valores
    if cap <= 0 or cap != int(cap) or o != int(o) or not 0 <= o <= cap or n != int(n) or n < 0 or v <= -100:
        raise ValueError('Ocupación, empresas o variación fuera de rango')
    base = calcular_costos()['costo_actualizado_centro'] if costo_base is None else Decimal(str(costo_base))
    if not base.is_finite() or base <= 0:
        raise ValueError('El costo base debe ser positivo y finito')
    costo = base * (1 + v / 100)
    supuestos = cargar_supuestos()
    publico_mixto = base * Decimal(str(supuestos['porcentaje_publico_mixto'])) / 100
    aporte_empresa = base * Decimal(str(supuestos['porcentaje_empresarial_central'])) / 100 / Decimal(str(supuestos['empresas_centrales']))
    necesidad_privada = max(costo-publico_mixto, Decimal(0))
    # Normalizar únicamente el error de redondeo Decimal en fronteras enteras.
    cociente = necesidad_privada / aporte_empresa
    cercano = cociente.to_integral_value()
    if abs(cociente-cercano) < Decimal('1e-20'):
        cociente = cercano
    empresas_equilibrio = int(cociente.to_integral_value(rounding=ROUND_CEILING))

    def balance(publico, privado):
        disponible = publico + privado
        return dict(aporte_publico=publico, aporte_empresas=privado,
                    financiamiento=disponible, faltante=max(costo-disponible, Decimal(0)),
                    excedente=max(disponible-costo, Decimal(0)))

    return dict(ocupados=int(o), empresas=int(n), capacidad=int(cap), variacion_pct=v,
                ocupacion_pct=o/cap*100, costo_anual=costo,
                costo_por_ocupado=costo/o if o else None,
                aporte_por_empresa=aporte_empresa,
                empresas_equilibrio=empresas_equilibrio,
                empresas_adicionales=max(empresas_equilibrio-int(n), 0),
                diferencia_gasto=costo-base,
                diferencia_aporte_empresas=base*Decimal(str(supuestos['porcentaje_empresarial_central']))/100-aporte_empresa*n,
                publico=balance(base, Decimal(0)),
                mixto=balance(publico_mixto, aporte_empresa*n))


def pesos(value):
    return 'No calculable sin ocupación' if value is None else f'${centavos(value):,.2f} MXN'
