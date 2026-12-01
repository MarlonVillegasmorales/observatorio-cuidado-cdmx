import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter/foundation.dart';

import 'presentacion.dart';
import 'herramientas_nativas.dart'
    if (dart.library.js_interop) 'herramientas_web.dart';

class CalidadInformacion extends StatelessWidget {
  const CalidadInformacion({super.key, this.territorio});
  final String? territorio;
  @override
  Widget build(BuildContext context) => ExpansionTile(
    title: const Text('Calidad de la información'),
    expandedCrossAxisAlignment: CrossAxisAlignment.start,
    children: [_DetalleCalidad(territorio: territorio)],
  );
}

class _DetalleCalidad extends StatefulWidget {
  const _DetalleCalidad({this.territorio});
  final String? territorio;
  @override
  State<_DetalleCalidad> createState() => _DetalleCalidadState();
}

class _DetalleCalidadState extends State<_DetalleCalidad> {
  late final datos = rootBundle
      .loadString('assets/data/calidad_directorio.json')
      .then((s) => jsonDecode(s) as Map<String, dynamic>);
  @override
  Widget build(BuildContext context) => FutureBuilder<Map<String, dynamic>>(
    future: datos,
    builder: (context, s) {
      if (s.hasError) {
        return const Text(
          'El cotejo documental está por confirmar: no se pudo cargar.',
        );
      }
      if (!s.hasData) return const Text('Cargando cotejo documental…');
      final d = s.data!;
      final c = widget.territorio == null
          ? d['total']
          : d['territorios'][widget.territorio];
      if (c == null) {
        return const Text('No hay información de calidad para esta selección.');
      }
      final a = d['auditoria'];
      return Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Etiqueta('Dato documental', color: turquesa),
          Text(
            '${widget.territorio ?? 'Compilación CDMX'} · fuentes de distintos años',
          ),
          Text(
            'Horarios: ${c['con_horario']} de ${c['sedes']} sedes. Capacidad exacta: ${c['con_capacidad']} de ${c['sedes']}.',
          ),
          Text(
            'Vacantes con fecha incorporadas: ${c['con_vacantes_fechadas']} de ${c['sedes']}. Los lugares libres están por confirmar; no equivale a cero plazas.',
          ),
          Text(d['alcance']),
          if (widget.territorio == null ||
              widget.territorio == 'Iztapalapa') ...[
            const SizedBox(height: 12),
            Text(
              'Cotejo documental de cinco fichas · ${a['fecha_cotejo']} · datos históricos de 2020',
              style: const TextStyle(fontWeight: FontWeight.bold),
            ),
            Text(a['alcance']),
            for (final f in a['fichas'] as List)
              Padding(
                padding: const EdgeInsets.symmetric(vertical: 8),
                child: Text(
                  '${f['nombre']} · ${f['horario']} · página ${f['pagina_pdf']}, fila ${f['fila_directorio']}.\n${f['resultado']}. ${f['nota_capacidad']} ${f['nota_vacantes']}',
                ),
              ),
            EnlaceFuente(
              a['fuente_url'],
              titulo: 'Consultar documento histórico original',
            ),
            if (kIsWeb)
              OutlinedButton(
                onPressed: () => abrirHerramienta(
                  Uri.base
                      .resolve('entrega/AUDITORIA_CINCO_FICHAS.csv')
                      .toString(),
                ),
                child: const Text('Descargar cotejo de cinco fichas (CSV)'),
              ),
          ],
        ],
      );
    },
  );
}
