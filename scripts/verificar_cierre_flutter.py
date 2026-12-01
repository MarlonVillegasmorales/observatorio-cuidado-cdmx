"""Recorrido de la compilación Flutter; sin participantes ni datos personales."""
from pathlib import Path
from urllib.parse import urlparse,unquote
import os,re
from playwright.sync_api import sync_playwright,expect
site=os.environ.get('OBS_REDISENIO_URL','http://127.0.0.1:3001/')
proxy=None
if site.startswith('https:'):
 u=urlparse(os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy') or '')
 if u.hostname:
  proxy={'server':f'{u.scheme}://{u.hostname}:{u.port or 80}'}
  if u.username:proxy['username']=unquote(u.username)
  if u.password:proxy['password']=unquote(u.password)
out=Path('/workspace/observatorio-artifacts')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'],proxy=proxy)
 for width in [360,1440]:
  context=b.new_context(viewport={'width':width,'height':900},accept_downloads=True)
  page=context.new_page();page.goto(site,wait_until='networkidle')
  ph=page.locator('flt-semantics-placeholder');ph.wait_for(state='attached',timeout=30000);ph.evaluate('(e)=>e.click()')
  page.wait_for_timeout(500)
  Path('/tmp/redisenio-shell-aria.txt').write_text(page.locator('body').aria_snapshot())
  page.get_by_role('tab',name=re.compile('^Proyecto')).click() if width<900 else page.get_by_role('button',name=re.compile('^Proyecto Tab')).click()
  page.wait_for_timeout(300)
  aria=page.locator('body').aria_snapshot()
  for label in ['Qué es','Qué permite hacer','Qué está demostrado','Qué falta comprobar']:assert label in aria,aria
  assert 'Escenario de demostración' not in aria and '(PDF)' not in aria
  page.screenshot(path=str(out/f'redisenio-flutter-proyecto-{width}.png'))
  page.get_by_role('button',name='Aviso de privacidad',exact=True).click()
  page.wait_for_timeout(500)
  assert 'Privacidad al visitar esta app' in page.locator('body').aria_snapshot()
  page.screenshot(path=str(out/f'redisenio-flutter-privacidad-{width}.png'))
  Path(f'/tmp/redisenio-privacidad-{width}.txt').write_text(page.locator('body').aria_snapshot())
  back=page.get_by_role('button',name=re.compile('Back|Atrás|Volver')).first;back.click()
  (page.get_by_role('tab',name=re.compile('^Alianza')) if width<900 else page.get_by_role('button',name=re.compile('^Alianza.*Tab'))).click()
  page.wait_for_timeout(500)
  for name,frase,key in [('Adverso','4.02 millones','ADVERSO'),('Favorable','3.29 millones','FAVORABLE'),('Central','cubre el costo','CENTRAL')]:
   combo=page.get_by_role('button',name=re.compile('^Escenario de demostración')).first
   combo.click();page.get_by_role('menuitem',name=name,exact=True).click()
   page.wait_for_timeout(400)
   aria=page.locator('body').aria_snapshot();assert frase in aria,aria
   with context.expect_event('request',predicate=lambda r,key=key:f'ESCENARIO_{key}.csv' in r.url,timeout=15000):
    page.get_by_role('button',name=f'Descargar escenario {name} (CSV)',exact=True).click()
  combo=page.get_by_role('button',name=re.compile('^Escenario de demostración')).first
  combo.click();page.get_by_role('menuitem',name='Adverso',exact=True).click();page.wait_for_timeout(300)
  page.get_by_role('button',name='¿Qué provoca el faltante y cuántas empresas harían falta?',exact=True).click()
  page.wait_for_timeout(300)
  assert '64 empresas' in page.locator('body').aria_snapshot()
  page.screenshot(path=str(out/f'redisenio-flutter-alianza-{width}.png'))
  (page.get_by_role('tab',name=re.compile('^Propuesta pública')) if width<900 else page.get_by_role('button',name=re.compile('^Propuesta pública Tab'))).click();page.wait_for_timeout(300)
  aria=page.locator('body').aria_snapshot();assert '5.5%' in aria and '10.7%' in aria
  page.screenshot(path=str(out/f'redisenio-flutter-publico-{width}.png'))
  (page.get_by_role('tab',name=re.compile('^Comparar')) if width<900 else page.get_by_role('button',name=re.compile('^Comparar Tab'))).click();page.wait_for_timeout(300)
  aria=page.locator('body').aria_snapshot();assert 'Iztapalapa' in aria and 'Cuauhtémoc' in aria
  (page.get_by_role('tab',name=re.compile('^Mapa')) if width<900 else page.get_by_role('button',name=re.compile('^Mapa Tab'))).click();page.wait_for_timeout(500)
  page.get_by_role('button',name=re.compile('^Alcaldía')).first.click()
  page.get_by_role('menuitem',name='Iztapalapa',exact=True).click()
  page.wait_for_timeout(500)
  page.get_by_role('button',name='Calidad de la información',exact=True).click()
  page.wait_for_timeout(500)
  page.mouse.move(width*.7,650);page.mouse.wheel(0,450);page.wait_for_timeout(500)
  page.screenshot(path=str(out/f'cierre-flutter-calidad-debug-{width}.png'))
  Path(f'/tmp/cierre-calidad-aria-{width}.txt').write_text(page.locator('body').aria_snapshot())
  assert 'Horarios: 37 de 42' in page.locator('body').aria_snapshot()
  page.screenshot(path=str(out/f'cierre-flutter-calidad-{width}.png'))
  Path(f'/tmp/redisenio-mapa-{width}.txt').write_text(page.locator('body').aria_snapshot())
  assert page.evaluate('document.documentElement.scrollWidth<=window.innerWidth')
  print(f'Flutter {site} {width}px: Proyecto, privacidad y regreso, tres escenarios y CSV, coberturas, comparación y mapa verificados.',flush=True)
  context.close()
 b.close()
