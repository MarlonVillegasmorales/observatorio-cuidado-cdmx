import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'comparacion_enfoques.dart';
import 'reparto_empresarial.dart';

import 'herramientas_nativas.dart'
    if (dart.library.js_interop) 'herramientas_web.dart';

const streamlitObservatorio =
    'https://observatorio-cuidado-cdmx-9tklh8utkwwfn6kgsjwtsf.streamlit.app/';

class HerramientaGratuita extends StatelessWidget {
  const HerramientaGratuita({super.key, required this.busqueda});

  final bool busqueda;

  @override
  Widget build(BuildContext context) {
    final url = Uri.parse(streamlitObservatorio).replace(queryParameters: {
      'seccion': busqueda ? 'busqueda' : 'simuladores',
    }).toString();
    return SingleChildScrollView(
      padding: const EdgeInsets.all(24),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(busqueda ? 'Búsqueda demostrativa de cuidado' : 'Simuladores B2B y B2G',
            style: Theme.of(context).textTheme.headlineSmall),
        const SizedBox(height: 16),
        if(busqueda) const EvaluacionBusqueda(),
        if(!busqueda) const ExpansionTile(title:Text('¿Cómo repartir el costo entre empresas y gobierno?'),children:[RepartoEmpresarialScreen()]),
        const Text('Estas herramientas se ejecutan en la aplicación gratuita del observatorio en Streamlit. Se abrirá otra pestaña; los filtros y cifras se introducen allí y no se envían en el enlace.'),
        const SizedBox(height: 12),
        const Text('La búsqueda usa oferta sintética y no genera reservas. Los simuladores trabajan con cifras hipotéticas o agregadas. El servicio gratuito puede tardar en despertar o quedar temporalmente pausado al alcanzar sus límites.'),
        const SizedBox(height: 20),
        if (kIsWeb)
          FilledButton.icon(
            onPressed: () => abrirHerramienta(url),
            icon: const Icon(Icons.open_in_new),
            label: Text(busqueda ? 'Abrir búsqueda gratuita' : 'Abrir simuladores gratuitos'),
          ),
        const SizedBox(height: 12),
        SelectableText(url),
      ]),
    );
  }
}
