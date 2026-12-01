import 'package:flutter/material.dart';

import 'comparacion_enfoques.dart';
import 'reparto_empresarial.dart';

class AlianzaPublicoPrivadaScreen extends StatelessWidget {
  const AlianzaPublicoPrivadaScreen({super.key, this.onSimular});
  final VoidCallback? onSimular;
  @override
  Widget build(BuildContext context) => SingleChildScrollView(
    padding: const EdgeInsets.all(20),
    child: Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          '¿Cómo podrían participar las empresas?',
          style: Theme.of(context).textTheme.headlineSmall,
        ),
        const SizedBox(height: 12),
        const ComparacionEnfoques(),
        if (onSimular != null)
          FilledButton(
            onPressed: onSimular,
            child: const Text('Modificar supuestos en Simuladores'),
          ),
        const ExpansionTile(
          title: Text('Investigación empresarial y precedentes'),
          children: [RepartoEmpresarialScreen(soloEvidencia: true)],
        ),
      ],
    ),
  );
}
