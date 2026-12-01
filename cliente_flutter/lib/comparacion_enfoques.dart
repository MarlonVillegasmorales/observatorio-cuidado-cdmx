import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter/foundation.dart';
import 'herramientas_nativas.dart'
    if (dart.library.js_interop) 'herramientas_web.dart';

/// Ambos clientes muestran el mismo cálculo canónico, preparado en Python.
class ComparacionEnfoques extends StatefulWidget {
  const ComparacionEnfoques({super.key});
  @override
  State<ComparacionEnfoques> createState() => _ComparacionEnfoquesState();
}

class _ComparacionEnfoquesState extends State<ComparacionEnfoques> {
  late final Future<Map<String, dynamic>> datos = rootBundle
      .loadString('assets/data/comparacion_enfoques.json')
      .then((raw) => jsonDecode(raw) as Map<String, dynamic>);
  String seleccionado = 'central';

  Widget texto(String value) => Padding(
      padding: const EdgeInsets.only(bottom: 10), child: Text(value));

  Widget tarjeta(String titulo, Map<String, dynamic> c) => Card(
        child: Padding(padding: const EdgeInsets.all(16), child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(titulo, style: Theme.of(context).textTheme.titleMedium),
            const SizedBox(height: 12),
            texto('Aportación pública anual: ${c['aporte_publico']}'),
            texto('Aportación empresarial anual: ${c['aporte_empresas']}'),
            texto('Financiamiento disponible hipotético: ${c['financiamiento']}'),
            Text('Faltante por financiar: ${c['faltante']}',
                style: const TextStyle(fontWeight: FontWeight.bold)),
            const SizedBox(height: 12),
            texto('Excedente teórico: ${c['excedente']}'),
          ],
        )),
      );

  Widget documento(String label, String archivo) {
    final url = 'https://proyecto-cuidado-21dcb.web.app/entrega/$archivo';
    if (!kIsWeb) return texto('$label: $url');
    return OutlinedButton.icon(
        onPressed: () => abrirHerramienta(Uri.base.resolve('entrega/$archivo').toString()),
        icon: const Icon(Icons.download), label: Text(label));
  }

  @override
  Widget build(BuildContext context) => FutureBuilder<Map<String, dynamic>>(
    future: datos,
    builder: (context, snapshot) {
      if (snapshot.hasError) {
        return const Text('No se pudo cargar la comparación. Consulta la ficha de demostración en el informe.');
      }
      if (!snapshot.hasData) return const Text('Cargando comparación…');
      final d = snapshot.data!;
      final escenarios = (d['escenarios'] as List).cast<Map<String, dynamic>>();
      final s = escenarios.firstWhere((s) => s['id'] == seleccionado);
      final c = s['cifras'] as Map<String, dynamic>;
      final v = s['valores'] as Map<String, dynamic>;
      final supuestos = d['supuestos'] as Map<String, dynamic>;
      final busqueda = d['busqueda'] as Map<String, dynamic>;
      final montos = [double.parse(v['costo_anual']),
        double.parse(v['publico']['financiamiento']), double.parse(v['mixto']['financiamiento'])];
      final maximo = montos.reduce((a, b) => a > b ? a : b);
      return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(d['titulo'], style: Theme.of(context).textTheme.headlineSmall),
        const SizedBox(height: 12),
        texto(d['pregunta']),
        texto(d['alcance']),
        ExpansionTile(title: const Text('Datos documentados y supuestos de la comparación'),
          expandedCrossAxisAlignment: CrossAxisAlignment.start,
          children: [texto(d['fuente']), texto(d['url_fuente']),
            for (final k in ['justificacion', 'regla_costos', 'regla_financiamiento', 'precision']) texto(supuestos[k]),
            texto(d['operador'])]),
        const SizedBox(height: 12),
        DropdownButtonFormField<String>(
          initialValue: seleccionado,
          decoration: const InputDecoration(labelText: 'Escenario de demostración'),
          isExpanded: true,
          items: [for (final s in escenarios) DropdownMenuItem(value: s['id'] as String, child: Text(s['nombre']))],
          onChanged: (value) { if (value != null) setState(() => seleccionado = value); },
        ),
        const SizedBox(height: 16),
        texto(s['resumen']),
        texto('Operación anual del mismo servicio: ${c['costo_anual']}'),
        texto('Costo anual por lugar ocupado: ${c['costo_por_ocupado']}'),
        texto('La menor ocupación no reduce automáticamente el gasto anual: se mantiene el servicio y la plantilla teórica.'),
        LayoutBuilder(builder: (context, constraints) {
          final publico = tarjeta('Enfoque público', c['publico']);
          final mixto = tarjeta('Alianza público privada', c['mixto']);
          if (constraints.maxWidth < 650) return Column(children: [publico, mixto]);
          return Row(crossAxisAlignment: CrossAxisAlignment.start,
            children: [Expanded(child: publico), Expanded(child: mixto)]);
        }),
        texto('Aportación anual fija aproximada por empresa: ${c['aporte_por_empresa']}. No hay empresas inscritas ni aportaciones comprometidas.'),
        const SizedBox(height: 8),
        for (var i = 0; i < montos.length; i++) Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text('${['Costo común', 'Financiamiento público', 'Financiamiento de la alianza'][i]}: ${(montos[i]/1000000).toStringAsFixed(2)} millones MXN'),
            const SizedBox(height: 5),
            LinearProgressIndicator(value: montos[i]/maximo, minHeight: 10,
              semanticsLabel: ['Costo común', 'Financiamiento público', 'Financiamiento de la alianza'][i]),
          ])),
        texto(d['conclusion']),
        for (final decision in d['decisiones'] as List) texto(decision),
        ExpansionTile(title: const Text('Qué demuestra y qué falta medir'),
          expandedCrossAxisAlignment: CrossAxisAlignment.start,
          children: [
            for (final i in d['indicadores'] as List) ...[
              texto('${i['enfoque']} — demostrable: ${i['demostrado']}'),
              texto('Pendiente: ${i['pendiente']}')],
            texto(d['limites']),
          ]),
        ExpansionTile(title: const Text('Recorrido con solicitudes ficticias'),
          expandedCrossAxisAlignment: CrossAxisAlignment.start,
          children: [texto(busqueda['resumen']),
            for (final x in busqueda['ejemplos'] as List) texto('${x['solicitud']}: ${x['explicacion']}'),
            texto(busqueda['orden']), texto(busqueda['limite']),
            texto('Abre Probar búsqueda desde Inicio para ejecutar la herramienta.')]),
        const SizedBox(height: 12),
        Wrap(spacing: 12, runSpacing: 8, children: [
          documento('Ficha de los dos enfoques (PDF)', 'DEMOSTRACION_ENFOQUES.pdf'),
          documento('Escenarios y cálculos (CSV)', 'ESCENARIOS_ENFOQUES.csv'),
        ]),
      ]);
    },
  );
}
