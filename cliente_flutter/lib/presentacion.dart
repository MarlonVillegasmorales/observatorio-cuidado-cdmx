import 'dart:convert';
import 'package:flutter/foundation.dart';
import 'herramientas_nativas.dart' if (dart.library.js_interop) 'herramientas_web.dart';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

const turquesa = Color(0xFF086F68);
const ambar = Color(0xFF895407);
const rojo = Color(0xFFA62136);

class DatosPreparados extends StatefulWidget {
  const DatosPreparados({super.key, required this.builder});
  final Widget Function(BuildContext, Map<String, dynamic>) builder;
  @override
  State<DatosPreparados> createState() => _DatosPreparadosState();
}

class _DatosPreparadosState extends State<DatosPreparados> {
  late final datos = rootBundle
      .loadString('assets/data/redisenio.json')
      .then((s) => jsonDecode(s) as Map<String, dynamic>);
  @override
  Widget build(BuildContext context) => FutureBuilder<Map<String, dynamic>>(
    future: datos,
    builder: (context, s) {
      if (s.hasError) {
        return const Text(
          'Información por confirmar: no se pudieron cargar los datos preparados.',
        );
      }
      if (!s.hasData) return const Text('Cargando información…');
      return widget.builder(context, s.data!);
    },
  );
}

class Etiqueta extends StatelessWidget {
  const Etiqueta(this.texto, {super.key, this.color = ambar});
  final String texto;
  final Color color;
  @override
  Widget build(BuildContext context) => Container(
    padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
    margin: const EdgeInsets.only(bottom: 10),
    decoration: BoxDecoration(
      color: color.withValues(alpha: .1),
      borderRadius: BorderRadius.circular(20),
    ),
    child: Text(
      texto,
      style: TextStyle(color: color, fontWeight: FontWeight.w700, fontSize: 12),
    ),
  );
}

class DatoClave extends StatelessWidget {
  const DatoClave(
    this.valor,
    this.titulo,
    this.nota, {
    super.key,
    this.color = turquesa,
  });
  final String valor, titulo, nota;
  final Color color;
  @override
  Widget build(BuildContext context) => Column(
    crossAxisAlignment: CrossAxisAlignment.start,
    children: [
      Text(
        valor,
        style: TextStyle(
          color: color,
          fontSize: 27,
          fontWeight: FontWeight.w800,
        ),
      ),
      Text(titulo, style: const TextStyle(fontWeight: FontWeight.w700)),
      const SizedBox(height: 4),
      Text(
        nota,
        style: const TextStyle(fontSize: 12, color: Color(0xFF475569)),
      ),
    ],
  );
}

class GrupoDatos extends StatelessWidget {
  const GrupoDatos({super.key, required this.children});
  final List<Widget> children;
  @override
  Widget build(BuildContext context) => Container(
    padding: const EdgeInsets.all(18),
    margin: const EdgeInsets.symmetric(vertical: 12),
    decoration: BoxDecoration(
      color: Colors.white,
      borderRadius: BorderRadius.circular(18),
      border: Border.all(color: const Color(0xFFD9D3E6)),
    ),
    child: LayoutBuilder(
      builder: (context, c) {
        final columns = c.maxWidth >= 650
            ? children.length
            : c.maxWidth >= 420
            ? 2
            : 1;
        final width = (c.maxWidth - 16 * (columns - 1)) / columns;
        return Wrap(
          spacing: 16,
          runSpacing: 18,
          children: [
            for (final child in children) SizedBox(width: width, child: child),
          ],
        );
      },
    ),
  );
}

/// Barras de importes con cero común, sin semántica de progreso o metas.
class BarrasImportes extends StatelessWidget {
  const BarrasImportes({super.key, required this.labels, required this.values});
  final List<String> labels;
  final List<double> values;
  @override
  Widget build(BuildContext context) {
    final maximo = values.fold<double>(0, (a, b) => a > b ? a : b);
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        for (var i = 0; i < labels.length; i++)
          Padding(
            padding: const EdgeInsets.only(bottom: 14),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  '${labels[i]} · \$${(values[i] / 1000000).toStringAsFixed(2)} millones/año',
                ),
                const SizedBox(height: 6),
                Semantics(
                  label:
                      '${labels[i]}: ${values[i].toStringAsFixed(2)} pesos; escala desde cero',
                  child: LayoutBuilder(
                    builder: (context, c) => Align(
                      alignment: Alignment.centerLeft,
                      child: Container(
                        width: maximo == 0
                            ? 0
                            : c.maxWidth * values[i] / maximo,
                        height: 16,
                        decoration: BoxDecoration(
                          color: i == 0 ? const Color(0xFF7036C4) : turquesa,
                        ),
                      ),
                    ),
                  ),
                ),
              ],
            ),
          ),
        Text(
          '0 — ${(maximo / 1000000).toStringAsFixed(2)} millones de MXN · escala común',
          style: const TextStyle(fontSize: 12),
        ),
      ],
    );
  }
}

class LecturaIntegra extends StatelessWidget {
  const LecturaIntegra(this.secciones, {super.key});
  final List<dynamic> secciones;
  @override
  Widget build(BuildContext context) => Column(
    crossAxisAlignment: CrossAxisAlignment.start,
    children: [
      for (final s in secciones) ...[
        Padding(
          padding: const EdgeInsets.only(top: 18, bottom: 8),
          child: Text(
            s['titulo'],
            style: Theme.of(context).textTheme.titleMedium
                ?.copyWith(fontWeight: FontWeight.w700),
          ),
        ),
        Text(s['texto']),
        for (final fila in s['filas'] as List)
          Padding(
            padding: const EdgeInsets.only(top: 10),
            child: Text(
              (fila as Map).entries
                  .map((e) => '${e.key}: ${e.value}')
                  .join('\n'),
            ),
          ),
      ],
    ],
  );
}

class EnlaceFuente extends StatelessWidget {
  const EnlaceFuente(this.url,{super.key,this.titulo='Consultar fuente original'});
  final String url,titulo;
  @override
  Widget build(BuildContext context)=>kIsWeb?TextButton.icon(onPressed:()=>abrirHerramienta(url),icon:const Icon(Icons.open_in_new,size:16),label:Text(titulo)):SelectableText('$titulo: $url');
}
