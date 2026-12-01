import 'dart:convert';
import 'presentacion.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

/// Solo muestra estadísticas agregadas; no solicita información de salud.
class ContextoCuidados extends StatefulWidget {
  const ContextoCuidados({super.key, this.hallazgos = false});
  final bool hallazgos;

  @override
  State<ContextoCuidados> createState() => _ContextoCuidadosState();
}

class _ContextoCuidadosState extends State<ContextoCuidados> {
  late final Future<Map<String, dynamic>> datos = rootBundle
      .loadString('assets/data/contexto_cuidados.json')
      .then((raw) => jsonDecode(raw) as Map<String, dynamic>);

  Widget bloque(Map<String, dynamic> d, {bool discapacidad = false}) => Card(
        child: ExpansionTile(
          title: Text(d['titulo'] as String),
          expandedCrossAxisAlignment: CrossAxisAlignment.start,
          childrenPadding: const EdgeInsets.all(16),
          children: [
            Text(d['dato'] as String),
            if (discapacidad) ...[
              const SizedBox(height: 12),
              Text(d['fuente'] as String),
              EnlaceFuente('${d['url']}#page=79'),
            ],
            const SizedBox(height: 12),
            Text('Cómo interpretarlo: ${d['limite']}'),
            const SizedBox(height: 12),
            Text('Decisión propuesta: ${d['decision']}'),
            if (discapacidad) ...[
              const SizedBox(height: 12),
              Text(d['orientacion'] as String),
            ],
          ],
        ),
      );

  @override
  Widget build(BuildContext context) => FutureBuilder<Map<String, dynamic>>(
        future: datos,
        builder: (context, snapshot) {
          if (snapshot.hasError) {
            return const Text('No se pudo cargar el contexto. Consulta el cierre académico.');
          }
          if (!snapshot.hasData) return const Text('Cargando contexto…');
          final d = snapshot.data!;
          if (!widget.hallazgos) {
            return bloque(d['discapacidad'] as Map<String, dynamic>, discapacidad: true);
          }
          return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text('Hallazgos y decisiones', style: Theme.of(context).textTheme.titleLarge),
            for (final h in d['hallazgos'] as List) bloque(h as Map<String, dynamic>),
          ]);
        },
      );
}
