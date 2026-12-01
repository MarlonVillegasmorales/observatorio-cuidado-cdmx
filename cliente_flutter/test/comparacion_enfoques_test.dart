import 'dart:convert';
import 'dart:io';

import 'package:cliente_flutter/comparacion_enfoques.dart';
import 'package:cliente_flutter/presentacion.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  for (final width in [360.0, 1440.0]) {
    testWidgets('Compara Central y Adverso sin desbordar a ${width}px', (
      tester,
    ) async {
      rootBundle.evict('assets/data/redisenio.json');
      rootBundle.evict('assets/data/comparacion_enfoques.json');
      tester.binding.defaultBinaryMessenger.setMockMessageHandler(
        'flutter/assets',
        (message) async {
          final key = utf8.decode(
            message!.buffer.asUint8List(
              message.offsetInBytes,
              message.lengthInBytes,
            ),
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
            body: SingleChildScrollView(child: ComparacionEnfoques()),
          ),
        ),
      );
      await tester.pumpAndSettle();
      expect(find.text('Simulación'), findsOneWidget);
      expect(
        find.text(
          'El financiamiento cubre el costo estimado bajo estos supuestos',
        ),
        findsOneWidget,
      );
      final selector = find.byType(DropdownButtonFormField<String>);
      await tester.ensureVisible(selector);
      await tester.tap(selector);
      await tester.pumpAndSettle();
      await tester.tap(find.text('Adverso').last);
      await tester.pumpAndSettle();
      expect(
        find.text(
          r'Faltan aproximadamente $4.02 millones al año bajo estos supuestos',
        ),
        findsOneWidget,
      );
      final barras = tester.widget<BarrasImportes>(find.byType(BarrasImportes));
      expect(barras.values[0], closeTo(16817981.01, .01));
      expect(find.byType(LinearProgressIndicator), findsNothing);
      expect(find.textContaining('ESCENARIO_ADVERSO.csv'), findsOneWidget);
      final explicacion=find.text('¿Qué provoca el faltante y cuántas empresas harían falta?');
      await tester.ensureVisible(explicacion);await tester.tap(explicacion);await tester.pumpAndSettle();
      expect(find.textContaining('al menos 64 empresas'),findsOneWidget);
      expect(find.textContaining('Faltan 44'),findsOneWidget);
      await tester.ensureVisible(selector);
      await tester.tap(selector);
      await tester.pumpAndSettle();
      await tester.tap(find.text('Favorable').last);
      await tester.pumpAndSettle();
      expect(
        find.text(
          r'Quedan aproximadamente $3.29 millones al año en este escenario',
        ),
        findsOneWidget,
      );
      expect(find.textContaining('ESCENARIO_FAVORABLE.csv'), findsOneWidget);
      expect(tester.takeException(), isNull);
    });
  }
}
