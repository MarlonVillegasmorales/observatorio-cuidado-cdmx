import 'dart:convert';
import 'dart:io';

import 'package:cliente_flutter/calidad_informacion.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  for (final width in [360.0, 1440.0]) {
    testWidgets('Calidad documental separa historia y vacantes a ${width}px', (
      tester,
    ) async {
      rootBundle.evict('assets/data/calidad_directorio.json');
      tester.binding.defaultBinaryMessenger.setMockMessageHandler(
        'flutter/assets',
        (m) async {
          final key = utf8.decode(
            m!.buffer.asUint8List(m.offsetInBytes, m.lengthInBytes),
          );
          final file = File('build/unit_test_assets/$key');
          return file.existsSync()
              ? ByteData.sublistView(file.readAsBytesSync())
              : null;
        },
      );
      addTearDown(
        () => tester.binding.defaultBinaryMessenger.setMockMessageHandler(
          'flutter/assets',
          null,
        ),
      );
      tester.view
        ..physicalSize = Size(width, 850)
        ..devicePixelRatio = 1;
      addTearDown(tester.view.resetPhysicalSize);
      addTearDown(tester.view.resetDevicePixelRatio);
      await tester.pumpWidget(
        const MaterialApp(
          home: Scaffold(
            body: SingleChildScrollView(
              child: CalidadInformacion(territorio: 'Iztapalapa'),
            ),
          ),
        ),
      );
      await tester.tap(find.text('Calidad de la información'));
      await tester.pumpAndSettle();
      expect(find.textContaining('Horarios: 37 de 42'), findsOneWidget);
      expect(find.textContaining('no equivale a cero plazas'), findsOneWidget);
      expect(find.textContaining('datos históricos de 2020'), findsOneWidget);
      expect(find.textContaining('Apolocalco · 09:00'), findsOneWidget);
      expect(tester.takeException(), isNull);
    });
  }
}
