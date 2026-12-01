from cuidado.services.evaluacion_matching import construir_evaluacion
from cuidado.services.evaluacion_matching import compatibles, maximo_asignable


def test_referencia_detecta_perdida_greedy_y_efecto_de_orden():
    datos = construir_evaluacion(permutaciones=10)
    casos = {c["metricas"]["caso"]: c["metricas"] for c in datos["casos"]}
    assert casos["base"]["recomendadas"] == casos["base"]["maximo_asignable"] == 5
    assert casos["capacidad_0"]["recomendadas"] == 0
    assert casos["horario_reducido"]["recomendadas"] == 0
    assert casos["flexible_primero"]["recomendadas"] == 1
    assert casos["flexible_primero"]["maximo_asignable"] == 2
    assert casos["restringida_primero"]["recomendadas"] == 2
    assert all(c["violaciones_restricciones"] == 0 for c in casos.values())
    assert all(c["recomendadas"] <= c["maximo_asignable"] for c in casos.values())


def test_experimento_es_reproducible_e_invariante_al_orden_de_ofertas():
    datos = construir_evaluacion(permutaciones=10, semilla=42)
    assert datos == construir_evaluacion(permutaciones=10, semilla=42)
    casos = {c["metricas"]["caso"]: c for c in datos["casos"]}
    assert casos["base"]["resultados"] == casos["ofertas_inversas"]["resultados"]
    assert datos["permutaciones"]["ordenes_con_distintos_ganadores"] > 0


def test_referencia_coincide_con_enumeracion_exhaustiva_en_casos_pequenos():
    from datetime import time
    import random
    from cuidado.domain.centros import Necesidad, Oferta

    azar = random.Random(21)
    dias = frozenset({"lun"})
    for _ in range(30):
        ofertas = [Oferta(f"o{i}", f"c{i}", "infantil", 19.35, -99.06,
                          time(azar.choice([8, 10])), time(azar.choice([12, 18])),
                          dias, azar.randrange(3)) for i in range(3)]
        solicitudes = [Necesidad(f"s{i}", "infantil", 19.35, -99.06,
                                time(azar.choice([9, 11])), time(12), dias) for i in range(4)]

        def enumerar(i, cupos):
            if i == len(solicitudes):
                return 0
            opciones = [enumerar(i+1, cupos)]
            for oferta in compatibles(solicitudes[i], ofertas, 10):
                if cupos[oferta.servicio_id]:
                    restantes = dict(cupos)
                    restantes[oferta.servicio_id] -= 1
                    opciones.append(1+enumerar(i+1, restantes))
            return max(opciones)

        assert maximo_asignable(solicitudes, ofertas, 10) == enumerar(0, {o.servicio_id: o.cupos for o in ofertas})
