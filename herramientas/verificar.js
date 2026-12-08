// Verificación automática del sitio (local o publicado).
// Uso:
//   node herramientas/verificar.js                 -> revisa la carpeta sitio/
//   node herramientas/verificar.js https://...     -> revisa el sitio publicado
// Requiere Node y Playwright. Revisa en celular (375 px) y computadora (1280 px):
// desplazamiento horizontal, un solo <h1>, enlaces internos y anclas, imágenes cargadas,
// textos alternativos, errores de consola, etiqueta noindex, menú móvil y formulario.
'use strict';
const { chromium } = require('playwright');
const path = require('path');

const PAGINAS = ['index.html', 'nosotros.html', 'servicios.html', 'noticias.html', 'normativa.html', 'contacto.html', '404.html'];
const remoto = process.argv[2]?.replace(/\/$/, '');
const base = remoto || 'file://' + path.resolve(__dirname, '../sitio');
const url = (p) => (remoto && p === 'index.html' ? base + '/' : `${base}/${p}`);

(async () => {
  const navegador = await chromium.launch();
  let fallas = 0;
  const reportar = (ok, msg) => { if (!ok) fallas++; console.log(`${ok ? 'OK   ' : 'FALLA'} ${msg}`); };

  for (const pagina of PAGINAS) {
    for (const ancho of [375, 1280]) {
      const p = await navegador.newPage({ viewport: { width: ancho, height: 900 } });
      const errores = [];
      p.on('pageerror', (e) => errores.push(e.message));
      p.on('console', (m) => { if (m.type() === 'error' && !/google|maps|ERR_/i.test(m.text())) errores.push(m.text()); });
      const resp = await p.goto(url(pagina), { waitUntil: 'load' });
      if (remoto) {
        const esperado = pagina === '404.html' ? [200, 404] : [200];
        reportar(esperado.includes(resp.status()), `${pagina} responde HTTP ${resp.status()}`);
        if (ancho === 375) reportar(/noindex/.test(resp.headers()['x-robots-tag'] || ''), `${pagina} cabecera X-Robots-Tag noindex`);
      }
      const info = await p.evaluate(() => ({
        desborde: document.documentElement.scrollWidth > innerWidth,
        h1: document.querySelectorAll('h1').length,
        noindex: !!document.querySelector('meta[name="robots"][content*="noindex"]'),
        sinAlt: document.querySelectorAll('img:not([alt])').length,
        rotas: [...document.images].filter((i) => i.complete && i.naturalWidth === 0).map((i) => i.getAttribute('src')),
        enlaces: [...document.querySelectorAll('a[href]')].map((a) => a.getAttribute('href')).filter((h) => !/^(https?:|mailto:|tel:)/.test(h)),
      }));
      const etiqueta = `${pagina} @${ancho}px`;
      reportar(!info.desborde, `${etiqueta} sin desplazamiento horizontal`);
      reportar(info.h1 === 1, `${etiqueta} un solo h1 (${info.h1})`);
      reportar(info.sinAlt === 0 && info.rotas.length === 0, `${etiqueta} imágenes cargadas y con alt ${info.rotas.join(' ')}`);
      reportar(errores.length === 0, `${etiqueta} sin errores de consola ${errores.join(' | ')}`);
      if (ancho === 375) {
        reportar(info.noindex, `${pagina} meta robots noindex`);
        // Enlaces internos y anclas
        for (const enlace of new Set(info.enlaces)) {
          const [archivo, ancla] = enlace.split('#');
          const q = await navegador.newPage();
          const r = await q.goto(url(archivo || pagina)).catch(() => null);
          const existe = remoto ? r && r.status() === 200 : !!r;
          const anclaOk = !ancla || (await q.locator(`[id="${ancla}"]`).count()) > 0;
          if (!existe || !anclaOk) reportar(false, `${pagina}: enlace roto ${enlace}`);
          await q.close();
        }
      }
      await p.close();
    }
  }

  // Menú móvil y formulario
  const p = await navegador.newPage({ viewport: { width: 375, height: 800 } });
  await p.goto(url('contacto.html'));
  await p.click('.nav-toggle');
  reportar(await p.isVisible('#menu-principal'), 'menú móvil se abre');
  await p.keyboard.press('Escape');
  reportar(!(await p.isVisible('#menu-principal')), 'menú móvil se cierra con Escape');
  await p.click('button[type=submit]');
  reportar((await p.locator('[aria-invalid=true]').count()) > 0, 'formulario marca campos obligatorios vacíos');
  await p.fill('#nombre', 'Prueba'); await p.fill('#email', 'prueba@ejemplo.com'); await p.fill('#mensaje', 'Mensaje de prueba');
  await p.locator('#consentimiento').check();
  await p.click('button[type=submit]');
  reportar(((await p.textContent('.form__estado')) || '').length > 0, 'formulario muestra mensaje de estado al enviar');

  await navegador.close();
  console.log(fallas ? `\n${fallas} falla(s).` : '\nTodo correcto.');
  process.exit(fallas ? 1 : 0);
})();
