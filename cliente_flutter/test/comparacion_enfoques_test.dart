import 'dart:convert';
import 'dart:io';
import 'package:cliente_flutter/comparacion_enfoques.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  for (final width in [360.0, 1440.0]) {
    testWidgets('Compara Central y Adverso sin desbordar a ${width}px', (tester) async {
      rootBundle.evict('assets/data/comparacion_enfoques.json');
      tester.binding.defaultBinaryMessenger.setMockMessageHandler('flutter/assets', (message) async {
        final key = utf8.decode(message!.buffer.asUint8List(message.offsetInBytes, message.lengthInBytes));
        final file = File('build/unit_test_assets/$key');
        return file.existsSync() ? ByteData.sublistView(file.readAsBytesSync()) : null;
      });
      addTearDown(() => tester.binding.defaultBinaryMessenger.setMockMessageHandler('flutter/assets', null));
      tester.view..physicalSize = Size(width, 850)..devicePixelRatio = 1;
      addTearDown(tester.view.resetPhysicalSize);
      addTearDown(tester.view.resetDevicePixelRatio);
      await tester.pumpWidget(const MaterialApp(home: Scaffold(body: SingleChildScrollView(child: ComparacionEnfoques()))));
      await tester.pumpAndSettle();
      expect(find.text('Demostración de los dos enfoques'), findsOneWidget);
      expect(find.text(r'Operación anual del mismo servicio: $14,624,331.31 MXN'), findsOneWidget);
      final selector = find.byType(DropdownButtonFormField<String>);
      await tester.ensureVisible(selector);
      await tester.tap(selector);
      await tester.pumpAndSettle();
      await tester.tap(find.text('Adverso').last);
      await tester.pumpAndSettle();
      expect(find.text(r'Operación anual del mismo servicio: $16,817,981.01 MXN'), findsOneWidget);
      expect(find.text(r'Faltante por financiar: $4,021,691.11 MXN'), findsOneWidget);
      expect(tester.takeException(), isNull);
    });
  }
}
