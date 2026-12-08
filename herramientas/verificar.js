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

const fs = require('fs');
const remoto = process.argv[2]?.replace(/\/$/, '');
// Carpeta local a revisar (por defecto sitio/; STM_SALIDA permite revisar una copia de prueba)
const carpeta = process.env.STM_SALIDA || path.resolve(__dirname, '../sitio');
// Todas las páginas .html generadas (incluye las de cada publicación)
const PAGINAS = fs.readdirSync(carpeta).filter((f) => f.endsWith('.html')).sort();
const base = remoto || 'file://' + carpeta;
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
        rotas: [...document.images].filter((i) => i.getAttribute('src') && i.complete && i.naturalWidth === 0).map((i) => i.getAttribute('src')),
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

  // Visor de fotos (en la primera publicación que tenga galería)
  const conGaleria = PAGINAS.filter((f) => f.startsWith('noticia-'))
    .find((f) => fs.readFileSync(path.join(carpeta, f), 'utf8').includes('galeria__item'));
  if (conGaleria) {
    const g = await navegador.newPage({ viewport: { width: 375, height: 800 } });
    await g.goto(url(conGaleria));
    const total = await g.locator('.galeria__item').count();
    await g.locator('.galeria__item').first().click();
    reportar(await g.locator('dialog.lightbox[open]').isVisible(), `${conGaleria}: el visor de fotos se abre`);
    const cargada = await g.waitForFunction(() => { const i = document.querySelector('.lightbox img'); return i && i.complete && i.naturalWidth > 0; }, null, { timeout: 5000 }).then(() => true).catch(() => false);
    reportar(cargada, `${conGaleria}: la foto ampliada carga`);
    await g.keyboard.press('ArrowRight');
    const cont = await g.textContent('.lightbox__contador');
    reportar(cont === `Foto 2 de ${total}`, `${conGaleria}: la flecha pasa a la foto siguiente (${cont})`);
    await g.keyboard.press('Escape');
    reportar(!(await g.locator('dialog.lightbox[open]').count()), `${conGaleria}: el visor se cierra con Escape`);
    reportar(await g.evaluate(() => document.activeElement.classList.contains('galeria__item')), `${conGaleria}: el foco vuelve a la foto`);
    await g.close();
  }

  // Filtros de noticias y actividades
  if (PAGINAS.includes('noticias.html')) {
    const f = await navegador.newPage({ viewport: { width: 375, height: 800 } });
    await f.goto(url('noticias.html'));
    reportar(await f.locator('.filtros').isVisible(), 'noticias.html: se muestran los filtros');
    const total = await f.locator('.pubs [data-tipo]').count();
    await f.click('[data-filtro="actividad"]');
    const act = await f.locator('.pubs [data-tipo="actividad"]:visible').count();
    const not = await f.locator('.pubs [data-tipo="noticia"]:visible').count();
    reportar(not === 0, `noticias.html: el filtro Actividades oculta las noticias (actividades visibles: ${act})`);
    await f.click('[data-filtro="todas"]');
    reportar((await f.locator('.pubs [data-tipo]:visible').count()) === total, 'noticias.html: el filtro Todas muestra todo');
    await f.close();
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
