"""Evaluación sintética del matching; no modifica el motor ni mide impacto real."""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, replace
from datetime import time
from hashlib import sha256
from pathlib import Path
import random

from cuidado.domain.centros import Necesidad, Oferta, VERSION, distancia, recomendar
from cuidado.services.simulacion import escenario

MOTIVOS = ("compatible", "sin_servicio_compatible", "sin_compatibilidad_horaria", "fuera_de_radio", "sin_cupo")


def compatibles(solicitud, ofertas, radio):
    """Aristas admisibles antes de asignar cupos; no depende del orden greedy."""
    return [o for o in ofertas if o.verificado and o.tipo == solicitud.tipo
            and o.inicio <= solicitud.inicio and o.fin >= solicitud.fin
            and solicitud.dias <= o.dias and distancia(solicitud, o) <= radio]


def maximo_asignable(solicitudes, ofertas, radio):
    """Referencia de máxima cardinalidad por caminos aumentantes bipartitos.

    Expande cada oferta en plazas independientes (acotadas por N solicitudes).
    Solo maximiza cantidad; no minimiza distancia ni mide justicia/impacto.
    """
    plazas = {o.servicio_id: [(o.servicio_id, j) for j in range(min(o.cupos, len(solicitudes)))] for o in ofertas}
    aristas = {s.solicitud_id: [p for o in compatibles(s, ofertas, radio) for p in plazas[o.servicio_id]] for s in solicitudes}
    ocupadas = {}

    def aumentar(sid, visitadas):
        for plaza in aristas[sid]:
            if plaza in visitadas:
                continue
            visitadas.add(plaza)
            anterior = ocupadas.get(plaza)
            if anterior is None or aumentar(anterior, visitadas):
                ocupadas[plaza] = sid
                return True
        return False

    for solicitud in solicitudes:
        aumentar(solicitud.solicitud_id, set())
    return len(ocupadas)


def serializar(item):
    return {k: sorted(v) if isinstance(v, frozenset) else v.isoformat() if isinstance(v, time) else v
            for k, v in asdict(item).items()}


def evaluar_caso(nombre, familia, solicitudes, ofertas, radio, ganadores_base=None):
    resultados = recomendar(solicitudes, ofertas, radio)
    por_id = {s.solicitud_id: s for s in solicitudes}
    por_oferta = {o.servicio_id: o for o in ofertas}
    seleccionados = [r for r in resultados if r["estado"] == "recomendada"]
    uso = Counter(r["servicio_id"] for r in seleccionados)
    violaciones = []
    if len(resultados) != len(solicitudes) or {r["solicitud_id"] for r in resultados} != set(por_id):
        violaciones.append("cobertura_de_salida")
    if len({r["solicitud_id"] for r in seleccionados}) != len(seleccionados):
        violaciones.append("solicitud_duplicada")
    for r in seleccionados:
        admisibles = {o.servicio_id for o in compatibles(por_id[r["solicitud_id"]], ofertas, radio)}
        if r["servicio_id"] not in admisibles:
            violaciones.append("asignacion_incompatible")
    if any(n > por_oferta[sid].cupos for sid, n in uso.items()):
        violaciones.append("sobreasignacion")
    if violaciones:
        raise AssertionError(f"{nombre}: {violaciones}")
    ganadores = {r["solicitud_id"] for r in seleccionados}
    union = ganadores | ganadores_base if ganadores_base is not None else None
    distancias = [distancia(por_id[r["solicitud_id"]], por_oferta[r["servicio_id"]]) for r in seleccionados]
    motivos = Counter(r["motivo"] for r in resultados)
    referencia = maximo_asignable(solicitudes, ofertas, radio)
    cupos = sum(o.cupos for o in ofertas)
    n = len(solicitudes)
    metricas = {
        "caso": nombre, "familia": familia, "radio_km": radio, "solicitudes": n,
        "cupos_iniciales": cupos,
        "compatibles_antes_de_cupo": sum(bool(compatibles(s, ofertas, radio)) for s in solicitudes),
        "recomendadas": len(seleccionados), "pendientes": n-len(seleccionados),
        "cobertura_pct": round(100*len(seleccionados)/n, 6) if n else None,
        "utilizacion_cupo_pct": round(100*len(seleccionados)/cupos, 6) if cupos else None,
        "maximo_asignable": referencia, "brecha_cardinalidad": referencia-len(seleccionados),
        "distancia_media_km": round(sum(distancias)/len(distancias), 6) if distancias else None,
        "jaccard_ganadores_vs_base": round(len(ganadores & ganadores_base)/len(union), 6) if union else (1.0 if ganadores_base is not None else None),
        "violaciones_restricciones": len(violaciones),
        **{m: motivos[m] for m in MOTIVOS},
    }
    return {"metricas": metricas, "entradas": {"solicitudes": [serializar(s) for s in solicitudes], "ofertas": [serializar(o) for o in ofertas]}, "resultados": resultados}


def construir_evaluacion(permutaciones=100, semilla=42):
    if permutaciones < 1:
        raise ValueError("Se requiere al menos una permutación")
    solicitudes, ofertas = escenario()
    ganadores = {r["solicitud_id"] for r in recomendar(solicitudes, ofertas) if r["estado"] == "recomendada"}
    casos = [evaluar_caso("base", "base", solicitudes, ofertas, 10, ganadores)]
    for radio in [0.15, 0.75, 1.2, 20]:
        casos.append(evaluar_caso(f"radio_{radio}", "radio", solicitudes, ofertas, radio))
    for nombre, fin in [("reducido", time(11)), ("ampliado", time(21))]:
        casos.append(evaluar_caso(f"horario_{nombre}", "horario", solicitudes, [replace(o, fin=fin) for o in ofertas], 10))
    for cupos in [(0, 0), (1, 1), (6, 4)]:
        casos.append(evaluar_caso(f"capacidad_{sum(cupos)}", "capacidad", solicitudes, [replace(o, cupos=c) for o, c in zip(ofertas, cupos)], 10))
    casos.append(evaluar_caso("solicitudes_inversas", "orden", solicitudes[::-1], ofertas, 10, ganadores))
    casos.append(evaluar_caso("ofertas_inversas", "orden_ofertas", solicitudes, ofertas[::-1], 10, ganadores))
    azar = random.Random(semilla)
    for i in range(permutaciones):
        orden = list(solicitudes)
        azar.shuffle(orden)
        casos.append(evaluar_caso(f"permutacion_{i:03}", "permutacion", orden, ofertas, 10, ganadores))
    dias = frozenset({"lun"})
    oferta_amplia = Oferta("amplia", "centro-a", "infantil", 19.35, -99.06, time(8), time(18), dias, 1)
    oferta_corta = Oferta("corta", "centro-b", "infantil", 19.35, -99.061, time(8), time(12), dias, 1)
    flexible = Necesidad("flexible", "infantil", 19.35, -99.06, time(9), time(11), dias)
    restringida = Necesidad("restringida", "infantil", 19.35, -99.06, time(13), time(14), dias)
    for nombre, orden in [("flexible_primero", [flexible, restringida]), ("restringida_primero", [restringida, flexible])]:
        casos.append(evaluar_caso(nombre, "contraejemplo", orden, [oferta_amplia, oferta_corta], 10))
    permutations = [c["metricas"] for c in casos if c["metricas"]["familia"] == "permutacion"]
    model = Path(__file__).resolve().parents[1] / "domain/centros.py"
    return {
        "version_modelo": VERSION, "sha256_modelo": sha256(model.read_bytes()).hexdigest(),
        "semilla": semilla, "numero_casos": len(casos),
        "alcance": "Casos sintéticos controlados; no estima desempeño poblacional, justicia distributiva ni impacto social.",
        "definiciones": {
            "cobertura": "recomendadas / solicitudes de ese caso; no es cobertura institucional real",
            "compatibles_antes_de_cupo": "solicitudes con al menos una oferta admisible por verificación, tipo, días, horario y radio, ignorando cupos",
            "motivo": "resultado de filtros secuenciales; no enumera todas las causas posibles",
            "jaccard": "intersección / unión de IDs recomendadas frente a base; se usa solo con idénticos recursos y solicitudes",
            "referencia": "máxima cardinalidad bipartita con las mismas restricciones; no minimiza distancia",
        },
        "permutaciones": {
            "cantidad": permutaciones,
            "min_recomendadas": min(p["recomendadas"] for p in permutations),
            "max_recomendadas": max(p["recomendadas"] for p in permutations),
            "ordenes_con_distintos_ganadores": sum(p["jaccard_ganadores_vs_base"] != 1 for p in permutations),
            "min_jaccard": min(p["jaccard_ganadores_vs_base"] for p in permutations),
        },
        "casos": casos,
    }
