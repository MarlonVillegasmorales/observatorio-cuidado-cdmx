import 'dart:convert';
import 'dart:io';
import 'package:cliente_flutter/main.dart';
import 'package:cliente_flutter/reparto_empresarial.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

void main(){
  for(final width in [360.0,1440.0]){
    testWidgets('Proyecto breve y vínculo permanente con regreso a ${width}px',(tester)async{
      for(final key in ['assets/data/redisenio.json','assets/privacidad/aviso-v1.1.json']){rootBundle.evict(key);}
      tester.binding.defaultBinaryMessenger.setMockMessageHandler('flutter/assets',(message)async{
        final key=utf8.decode(message!.buffer.asUint8List(message.offsetInBytes,message.lengthInBytes));
        final f=File('build/unit_test_assets/$key');return f.existsSync()?ByteData.sublistView(f.readAsBytesSync()):null;
      });
      addTearDown(()=>tester.binding.defaultBinaryMessenger.setMockMessageHandler('flutter/assets',null));
      tester.view..physicalSize=Size(width,850)..devicePixelRatio=1;
      addTearDown(tester.view.resetPhysicalSize);addTearDown(tester.view.resetDevicePixelRatio);
      await tester.pumpWidget(const ObservatorioApp());await tester.pumpAndSettle();
      await tester.tap(width<900?find.byKey(const Key('nav_proyecto')):find.text('Proyecto'));
      await tester.pumpAndSettle();
      for(final titulo in ['Qué es','Qué permite hacer','Qué está demostrado','Qué falta comprobar']){expect(find.text(titulo),findsOneWidget);}
      expect(find.text('Escenario de demostración'),findsNothing);
      expect(find.textContaining('PDF)'),findsNothing);
      await tester.tap(find.text('Aviso de privacidad'));await tester.pumpAndSettle();
      expect(find.text('Privacidad al visitar esta app'),findsOneWidget);
      await tester.pageBack();await tester.pumpAndSettle();
      expect(find.text('Qué falta comprobar'),findsOneWidget);
      expect(tester.takeException(),isNull);
    });
  }
  testWidgets('Reparto conservado recalcula aportación por empresa',(tester)async{
    await tester.pumpWidget(const MaterialApp(home:Scaffold(body:RepartoEmpresarialScreen())));
    await tester.pumpAndSettle();
    expect(find.text(r'$91,402'),findsWidgets);
    final selector=find.byType(DropdownButtonFormField<int>).last;
    await tester.ensureVisible(selector);await tester.tap(selector);await tester.pumpAndSettle();
    await tester.tap(find.text('20 empresas').last);await tester.pumpAndSettle();
    expect(find.text(r'$182,804'),findsWidgets);
    expect(tester.takeException(),isNull);
  });
}
