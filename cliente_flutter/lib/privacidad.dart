import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import 'presentacion.dart';

void mostrarPrivacidad(BuildContext context) {
  Navigator.of(context).pushNamed('/privacidad');
}

class PrivacidadScreen extends StatefulWidget {
  const PrivacidadScreen({super.key});

  @override
  State<PrivacidadScreen> createState() => _PrivacidadState();
}

class _PrivacidadState extends State<PrivacidadScreen> {
  final contenido = rootBundle.loadString('assets/privacidad/aviso-v1.1.json');

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Aviso de privacidad')),
      body: FutureBuilder<String>(
        future: contenido,
        builder: (context, snapshot) {
          if (snapshot.hasError) {
            return const Center(
              child: Text('No se pudo cargar la información de privacidad.'),
            );
          }
          if (!snapshot.hasData) {
            return const Center(child: CircularProgressIndicator());
          }
          final aviso = jsonDecode(snapshot.data!) as Map<String, dynamic>;
          final visitas = aviso['visitas'] as Map<String, dynamic>;
          return ListView(
            padding: const EdgeInsets.all(18),
            children: [
              Text(
                'Privacidad al visitar esta app',
                style: Theme.of(context).textTheme.titleLarge,
              ),
              Text(visitas['comun']),
              ExpansionTile(
                title: const Text('Alojamiento y registros de navegación'),
                children: [
                  Text(
                    kIsWeb ? visitas['flutter'] : 'Las acciones conectadas envían los criterios a la API configurada; sus registros requieren revisión del operador.',
                  ),
                  Text(visitas['estado']),
                ],
              ),
              Text(
                'Versión ${aviso['version']} · ${aviso['fecha']} · ${aviso['estado']}',
              ),
              DatosPreparados(
                builder: (context, d) =>
                    LecturaIntegra(d['privacidad']['secciones']),
              ),
            ],
          );
        },
      ),
    );
  }
}
