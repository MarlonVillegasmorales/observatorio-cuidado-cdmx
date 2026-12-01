import 'package:web/web.dart' as web;

void abrirHerramienta(String url) {
  (web.HTMLAnchorElement()
        ..href = url
        ..target = '_blank'
        ..rel = 'noopener noreferrer')
      .click();
}
