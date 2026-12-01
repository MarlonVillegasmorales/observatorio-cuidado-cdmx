import 'package:flutter/material.dart';
import 'package:flutter/foundation.dart';

import 'presentacion.dart';
import 'herramientas_nativas.dart'
    if (dart.library.js_interop) 'herramientas_web.dart';

class ComparacionEnfoques extends StatefulWidget {
  const ComparacionEnfoques({super.key, this.soloPublico = false});
  final bool soloPublico;
  @override
  State<ComparacionEnfoques> createState() => _ComparacionEnfoquesState();
}

class _ComparacionEnfoquesState extends State<ComparacionEnfoques> {
  String seleccionado = 'central';
  @override
  Widget build(BuildContext context) => DatosPreparados(
    builder: (context, d) {
      final escenarios = (d['escenarios'] as List).cast<Map<String, dynamic>>();
      final s = escenarios.firstWhere((s) => s['id'] == seleccionado);
      final v = s['valores'];
      final c = s['cifras'];
      final tipo = widget.soloPublico ? 'publico' : 'mixto';
      final p = s['presentacion'][tipo];
      return Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Etiqueta('Simulación'),
          DropdownButtonFormField<String>(
            initialValue: seleccionado,
            isExpanded: true,
            decoration: const InputDecoration(
              labelText: 'Escenario de demostración',
            ),
            items: [
              for (final s in escenarios)
                DropdownMenuItem(
                  value: s['id'] as String,
                  child: Text(s['nombre']),
                ),
            ],
            onChanged: (value) {
              if (value != null) setState(() => seleccionado = value);
            },
          ),
          const SizedBox(height: 8),
          const Text(
            'Importes en MXN al año · M = millones',
            style: TextStyle(fontSize: 12),
          ),
          GrupoDatos(
            children: widget.soloPublico
                ? [
                    DatoClave(
                      s['costo_legible'],
                      'Operación estimada',
                      'Centro tipo · 117 lugares',
                      color: ambar,
                    ),
                    DatoClave(
                      '\$${(double.parse(v[tipo]['financiamiento']) / 1000000).toStringAsFixed(2)} M/año',
                      'Financiamiento hipotético',
                      'Presupuesto fijo del caso central',
                      color: ambar,
                    ),
                    DatoClave(
                      p['monto'],
                      p['estado'],
                      'Saldo anual simulado',
                      color: p['estado'] == 'Faltante' ? rojo : ambar,
                    ),
                  ]
                : [
                    DatoClave(
                      s['aporte_legible'],
                      'Aportación por empresa',
                      'MXN al año · monto fijo hipotético',
                      color: ambar,
                    ),
                    DatoClave(
                      '${v['empresas']}',
                      'Empresas participantes',
                      'Supuesto; sin empresas inscritas',
                      color: ambar,
                    ),
                    DatoClave(
                      p['monto'],
                      p['estado'],
                      'Saldo anual simulado',
                      color: p['estado'] == 'Faltante' ? rojo : ambar,
                    ),
                  ],
          ),
          Text(
            p['frase'],
            style: TextStyle(
              fontSize: 20,
              fontWeight: FontWeight.w800,
              color: p['estado'] == 'Faltante' ? rojo : ambar,
            ),
          ),
          const SizedBox(height: 8),
          Text(
            'Gasto: ${v['variacion_pct']}% frente a la referencia. ${s['resumen']}',
          ),
          const SizedBox(height: 16),
          BarrasImportes(
            labels: widget.soloPublico
                ? ['Costo común', 'Financiamiento público']
                : [
                    'Costo común',
                    'Financiamiento público',
                    'Financiamiento de la alianza',
                  ],
            values: [
              double.parse(v['costo_anual']),
              double.parse(v['publico']['financiamiento']),
              if (!widget.soloPublico)
                double.parse(v['mixto']['financiamiento']),
            ],
          ),
          const SizedBox(height: 10),
          const Text(
            'La colaboración redistribuye quién paga. No demuestra menor costo ni ahorro observado.',
          ),
          if (!widget.soloPublico)
            ExpansionTile(
              title: const Text(
                '¿Qué provoca el faltante y cuántas empresas harían falta?',
              ),
              expandedCrossAxisAlignment: CrossAxisAlignment.start,
              children: [
                for (final k in ['gasto', 'empresas', 'umbral', 'limite'])
                  Text(s['explicacion_financiera'][k]),
              ],
            ),
          ExpansionTile(
            title: const Text('Desglose, fuentes y supuestos'),
            expandedCrossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                'Operación anual del mismo servicio: ${c['costo_anual']}\nCosto anual por lugar ocupado: ${c['costo_por_ocupado']}\nAportación fija por empresa: ${c['aporte_por_empresa']}',
              ),
              for (final e
                  in widget.soloPublico ? ['publico'] : ['publico', 'mixto'])
                Padding(
                  padding: const EdgeInsets.symmetric(vertical: 10),
                  child: Text(
                    '${e == 'publico' ? 'Enfoque público' : 'Alianza público privada'}\nAportación pública: ${c[e]['aporte_publico']}\nEmpresas: ${c[e]['aporte_empresas']}\nFinanciamiento: ${c[e]['financiamiento']}\nFaltante: ${c[e]['faltante']}\nExcedente teórico: ${c[e]['excedente']}',
                  ),
                ),
              const Text(
                'Costo = referencia × (1 + variación/100). Costo por lugar ocupado = costo / ocupados. Aporte empresarial = aporte fijo por empresa × empresas. Faltante = máximo(costo − financiamiento, 0). Excedente = máximo(financiamiento − costo, 0).',
              ),
              Text(d['fuente']),
              EnlaceFuente(d['url_fuente']),
              for (final k in [
                'justificacion',
                'regla_costos',
                'regla_financiamiento',
                'precision',
              ])
                Text(d['supuestos'][k]),
              Text(d['limites']),
            ],
          ),
          if (kIsWeb)
            OutlinedButton.icon(
              onPressed: () => abrirHerramienta(
                Uri.base.resolve('entrega/${s['csv']}').toString(),
              ),
              icon: const Icon(Icons.download),
              label: Text('Descargar escenario ${s['nombre']} (CSV)'),
            )
          else
            Text(
              'CSV: https://proyecto-cuidado-21dcb.web.app/entrega/${s['csv']}',
            ),
        ],
      );
    },
  );
}

class EvaluacionBusqueda extends StatelessWidget {
  const EvaluacionBusqueda({super.key});
  @override
  Widget build(BuildContext context) => DatosPreparados(
    builder: (context, d) => ExpansionTile(
      title: const Text('Cómo comprobamos las recomendaciones'),
      expandedCrossAxisAlignment: CrossAxisAlignment.start,
      children: [
        const Etiqueta('Simulación'),
        Text(d['busqueda']['resumen']),
        for (final x in d['busqueda']['ejemplos'] as List)
          Text('${x['solicitud']}: ${x['explicacion']}'),
        Text(d['busqueda']['orden']),
        Text(d['busqueda']['limite']),
        const Text(
          'Evaluación reproducible: 114 casos, incluidos horarios, radio, capacidad y orden. Una recomendación no confirma disponibilidad real.',
        ),
      ],
    ),
  );
}
