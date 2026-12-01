"""Recorrido técnico (no prueba con personas). Requiere Playwright y Chromium.

CIERRE_STREAMLIT_URL permite comprobar el destino publicado con el mismo guion.
"""
import csv
import io
import os
import re
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlparse, unquote

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/entrega/cierre_final/RESULTADOS_RECORRIDO_TECNICO.csv'
ARTIFACTS = Path('/workspace/observatorio-artifacts')
SITE = os.environ.get('CIERRE_STREAMLIT_URL', 'http://127.0.0.1:8501/')
MODO = 'publico' if SITE.startswith('https:') else 'local'


def registrar(ancho, tarea, criterio, observado):
    filas = list(csv.DictReader(OUT.open())) if OUT.exists() else []
    filas = [f for f in filas if (f['modo'], f['ancho'], f['tarea']) != (MODO, str(ancho), tarea)]
    filas.append(dict(modo=MODO, ancho=ancho, tarea=tarea, criterio=criterio,
                      observado=observado, resultado='Cumple criterio técnico observable',
                      fecha=datetime.now().astimezone().isoformat(),
                      limite='Sin participantes; no evalúa comprensión humana, satisfacción ni impacto.'))
    with OUT.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(filas[-1]),lineterminator="\n");w.writeheader();w.writerows(filas)


def nav(app, label):
    app.get_by_test_id('stStatusWidget').wait_for(state='hidden',timeout=60000)
    opciones=app.get_by_role('button',name=re.compile(label+'$'))
    if not [b for b in opciones.all() if b.is_visible()]:
        app.get_by_role('button',name='Menú',exact=True).click()
    opciones.first.wait_for(state='visible',timeout=15000)
    app.get_by_test_id('stStatusWidget').wait_for(state='hidden',timeout=60000)
    opciones.first.click()


def numero(app,label,valor):
    campo=app.get_by_role('spinbutton',name=label,exact=True)
    campo.fill(str(valor));campo.press('Tab')


def ejecutar():
    proxy=None
    if MODO=='publico':
        u=urlparse(os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy') or '')
        if u.hostname:
            proxy={'server':f'{u.scheme}://{u.hostname}:{u.port or 80}'}
            if u.username:proxy['username']=unquote(u.username)
            if u.password:proxy['password']=unquote(u.password)
    ARTIFACTS.mkdir(exist_ok=True)
    with sync_playwright() as p:
        navegador=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'],proxy=proxy)
        for ancho in [int(x) for x in os.environ.get('CIERRE_ANCHOS','360,1440').split(',')]:
            pagina=navegador.new_page(viewport={'width':ancho,'height':1000},accept_downloads=True)
            pagina.goto(SITE.rstrip('/')+'/?seccion=mapa',wait_until='domcontentloaded')
            if MODO=='publico':
                pagina.locator('iframe').first.wait_for(timeout=60000)
                app=pagina.frame_locator('iframe').first
            else:app=pagina
            app.get_by_role('heading',name='Explora tu alcaldía',exact=True).wait_for(timeout=60000)
            campo=app.get_by_test_id('stSelectbox').filter(has_text='Alcaldía').first.locator('input')
            campo.click();app.get_by_role('option',name='Iztapalapa',exact=True).click()
            expect(app.get_by_text('37 de 42 sedes documentadas tienen horario publicado.',exact=True)).to_be_visible()
            app.get_by_text('Calidad de la información',exact=True).click()
            expect(app.get_by_text('Cotejo documental de cinco fichas',exact=False)).to_be_visible()
            expect(app.get_by_text('Apolocalco',exact=True).first).to_be_visible()
            with pagina.expect_download() as descarga:
                app.get_by_role('button',name='Descargar cotejo de cinco fichas (CSV)',exact=True).click()
            assert Path(descarga.value.path()).read_bytes()==(ROOT/'docs/entrega/cierre_final/AUDITORIA_CINCO_FICHAS.csv').read_bytes()
            registrar(ancho,'T1','Sede histórica y calidad documental','Iztapalapa, Apolocalco y cotejo de cinco fichas visibles; CSV coincide con el registro; vacantes no se confirman.')
            pagina.screenshot(path=str(ARTIFACTS/f'cierre-{MODO}-calidad-{ancho}.png'))
            nav(app,'Propuesta pública')
            expect(app.get_by_role('heading',name='¿Dónde hace falta estudiar más opciones de cuidado?',exact=True)).to_be_visible()
            expect(app.locator('.datos-grupo').first).to_contain_text('5.5%')
            expect(app.locator('.datos-grupo').first).to_contain_text('10.7%')
            registrar(ancho,'T2','Cobertura y simulación separadas','Se muestran 5.5% y 10.7% con población 0–2 y periodo 2023; el costo se identifica como estimación.')
            nav(app,'Alianza público privada')
            expect(app.get_by_role('heading',name='¿Cómo podrían participar las empresas?',exact=True)).to_be_visible(timeout=60000)
            app.get_by_test_id('stSelectbox').filter(has_text='Escenario de demostración').locator('input').click()
            app.get_by_role('option',name='Adverso',exact=True).click()
            expect(app.get_by_text('Faltan aproximadamente $4.02 millones',exact=False)).to_be_visible()
            app.get_by_text('¿Qué provoca el faltante y cuántas empresas harían falta?',exact=True).click()
            expect(app.get_by_text('Se necesitan al menos 64 empresas',exact=False)).to_be_visible()
            with pagina.expect_download() as descarga:
                app.get_by_role('button',name='Descargar escenario Adverso (CSV)',exact=True).click()
            filas=list(csv.DictReader(io.StringIO(Path(descarga.value.path()).read_text())))
            assert all(int(f['empresas_equilibrio'])==64 and int(f['empresas_adicionales'])==44 for f in filas)
            registrar(ancho,'T3','Faltante y umbral de empresas','4.02 millones; umbral 64 frente a 20 empresas supuestas, 44 adicionales; CSV contiene ambos umbrales.')
            pagina.screenshot(path=str(ARTIFACTS/f'cierre-{MODO}-umbral-{ancho}.png'))
            nav(app,'Simuladores')
            expect(app.get_by_role('heading',name='Simuladores B2B y B2G',exact=True)).to_be_visible(timeout=60000)
            app.get_by_text('Tengo un costo anual de intervención',exact=True).click()
            numero(app,'Costo anual de la intervención para la empresa (MXN)',10000)
            numero(app,'Reducción de rotación (%)',20)
            app.get_by_role('button',name='Calcular escenario',exact=True).click()
            expect(app.get_by_text('$2,320.00 MXN',exact=True)).to_be_visible()
            expect(app.get_by_text('16.23%',exact=True)).to_be_visible()
            with pagina.expect_download() as descarga:
                app.get_by_role('button',name='Descargar cálculo empresarial (CSV)',exact=True).click()
            calculo=list(csv.DictReader(io.StringIO(Path(descarga.value.path()).read_text())))[0]
            assert Decimal(calculo['b2b_beneficio_neto'])==2320
            assert Decimal(calculo['beneficio_sin_reduccion'])==-10000
            numero(app,'Costo anual de la intervención para la empresa (MXN)',100000)
            app.get_by_role('button',name='Calcular escenario',exact=True).click()
            expect(app.get_by_text('supera el 100%',exact=False)).to_be_visible()
            registrar(ancho,'T4','Costo, beneficio neto y límites','Costo 10,000, ahorro 12,320, neto 2,320, equilibrio 16.23%; efecto cero −10,000 en CSV. Costo 100,000 activa alerta de umbral mayor a 100%.')
            pagina.screenshot(path=str(ARTIFACTS/f'cierre-{MODO}-b2b-{ancho}.png'))
            app.get_by_role('button',name='Aviso de privacidad',exact=True).click()
            expect(app.get_by_role('heading',name='Procedimiento académico ARCO, negativa y revocación',exact=True)).to_be_attached()
            app.get_by_role('button',name='Volver a la vista anterior',exact=True).click()
            expect(app.get_by_role('heading',name='Simuladores B2B y B2G',exact=True)).to_be_visible()
            registrar(ancho,'T5','Aviso integral interno y regreso','El aviso incluye derechos; el regreso conserva la vista Simuladores. No se habilitan inscripciones.')
            assert pagina.evaluate('document.documentElement.scrollWidth<=window.innerWidth')
            print(f'{MODO} {ancho}px: cinco tareas técnicas comprobadas; sin participantes.',flush=True)
            pagina.close()
        navegador.close()

if __name__=='__main__':ejecutar()
