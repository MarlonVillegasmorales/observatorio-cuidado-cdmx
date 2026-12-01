import 'dart:convert';
import 'dart:io';
import 'package:cliente_flutter/contexto_cuidados.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  for (final width in [360.0, 1440.0]) {
    testWidgets('Contexto agregado legible a ${width}px', (tester) async {
      rootBundle.evict('assets/data/contexto_cuidados.json');
      tester.binding.defaultBinaryMessenger.setMockMessageHandler('flutter/assets', (message) async {
        final key = utf8.decode(message!.buffer.asUint8List(message.offsetInBytes, message.lengthInBytes));
        final file = File('build/unit_test_assets/$key');
        return file.existsSync() ? ByteData.sublistView(file.readAsBytesSync()) : null;
      });
      addTearDown(() => tester.binding.defaultBinaryMessenger.setMockMessageHandler('flutter/assets', null));
      tester.view..physicalSize = Size(width, 800)..devicePixelRatio = 1;
      addTearDown(tester.view.resetPhysicalSize);
      addTearDown(tester.view.resetDevicePixelRatio);
      final semantics = tester.ensureSemantics();
      await tester.pumpWidget(const MaterialApp(home: Scaffold(body: SingleChildScrollView(child: ContextoCuidados()))));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Discapacidad y personas cuidadoras'));
      await tester.pumpAndSettle();
      expect(find.textContaining('296,203'), findsOneWidget);
      expect(find.textContaining('70.7%'), findsOneWidget);
      expect(find.textContaining('no cuenta personas con discapacidad'), findsOneWidget);
      expect(find.bySemanticsLabel(RegExp('296,203')), findsWidgets);
      expect(tester.takeException(), isNull);
      await tester.pumpWidget(const MaterialApp(home: Scaffold(body: SingleChildScrollView(child: ContextoCuidados(hallazgos: true)))));
      await tester.pumpAndSettle();
      expect(find.text('Hallazgos y decisiones'), findsOneWidget);
      expect(find.byType(ExpansionTile), findsNWidgets(3));
      semantics.dispose();
    });
  }
}
