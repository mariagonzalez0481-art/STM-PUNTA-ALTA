# STM Punta Alta — Sitio web

Sitio estático (HTML, CSS y JavaScript, sin frameworks) del Sindicato de Trabajadores Municipales
de Coronel Rosales. **Estado actual: prototipo de demostración**, no indexado en buscadores.

## Estructura del proyecto

```
stm-punta-alta/
├── sitio/                      ← LO QUE SE PUBLICA (y nada más)
│   ├── index.html, nosotros.html, servicios.html, noticias.html,
│   │   normativa.html, contacto.html, 404.html
│   ├── style.css, script.js
│   ├── robots.txt, sitemap.xml, favicon.png
│   └── img/                    ← escudo, ícono, imagen para redes y fotos
├── contenido/
│   └── publicaciones/          ← NOTICIAS Y ACTIVIDADES: una carpeta por publicación (texto + fotos)
│       └── _plantilla/         ← modelo para copiar
├── herramientas/
│   ├── generar_paginas.py      ← genera los .html con encabezado y pie comunes
│   ├── publicaciones.py        ← lee las publicaciones y optimiza sus fotos
│   ├── generar_imagen_redes.js ← regenera img/og-imagen.jpg
│   └── verificar.js            ← revisión automática (local o publicada)
├── render.yaml                 ← configuración de Render (carpeta publicada y cabeceras)
├── LEEME.md                    ← este archivo
├── PENDIENTES.md               ← datos y materiales que faltan
└── IMAGENES.md                 ← qué foto va en cada lugar y con qué medida
```

Los archivos fuera de `sitio/` son las fuentes y la documentación: **guardalos siempre**, aunque no se publiquen.

## Modo demostración

Mientras `DEMO = True` en `herramientas/generar_paginas.py`, el sitio:

- muestra un aviso superior: "Prototipo de demostración";
- marca cada dato pendiente con la etiqueta **A confirmar**;
- pide a los buscadores que no lo indexen, de tres formas: `<meta name="robots" content="noindex, nofollow">`
  en cada página, la cabecera HTTP `X-Robots-Tag: noindex` (definida en `render.yaml`) y `robots.txt` con `Disallow: /`;
- usa como dirección base `https://stm-punta-alta-demo.onrender.com` (variable `DOM_DEMO`).

---

## Publicar en Render (sitio estático gratuito, sin dominio propio)

Render publica los sitios estáticos desde un repositorio de GitHub y los actualiza solo
cada vez que se suben cambios. Los sitios estáticos de Render son gratuitos y no requieren tarjeta.
Esta publicación crea **un único servicio nuevo** (`stm-punta-alta-demo`) y no modifica ningún otro
servicio de la cuenta (por ejemplo, los de n8n).

**Repositorio:** `https://github.com/mariagonzalez0481-art/STM-PUNTA-ALTA` (rama `main`).

**Publicación automática:** activa. Render está conectado a GitHub mediante su app, con acceso solo a este
repositorio. Si alguna vez un cambio subido no aparece en la web, revisá en Render → servicio →
**Settings → Build & Deploy** que el repositorio siga conectado y que *Auto-Deploy* diga *On Commit*.

### Primera publicación (una sola vez)

1. Ingresá a Render: <https://dashboard.render.com>.
2. Abrí este enlace para crear el sitio desde la configuración del repositorio (Blueprint):
   <https://dashboard.render.com/blueprint/new?repo=https://github.com/mariagonzalez0481-art/stm-punta-alta>
   - Si Render pide acceso a GitHub, autorizalo **solo para el repositorio `stm-punta-alta`**.
3. En "Blueprint Name" escribí `stm-punta-alta`. Render muestra que va a crear **un** servicio:
   `stm-punta-alta-demo` (Static Site). Confirmá con **Deploy Blueprint**.
4. En uno o dos minutos el sitio queda en `https://stm-punta-alta-demo.onrender.com`.
   Si Render asigna otra dirección (por ejemplo con un sufijo), actualizá `DOM_DEMO` en
   `herramientas/generar_paginas.py`, regenerá y subí el cambio.

Alternativa sin Blueprint: **New + → Static Site**, elegir el repositorio, *Build Command*:
`echo ok`, *Publish Directory*: `sitio`, y luego en **Settings → Headers** agregar
`/*` · `X-Robots-Tag` · `noindex, nofollow`.

## Actualizar el sitio publicado

1. Hacé los cambios (ver "Cómo editar").
2. Verificá localmente: `node herramientas/verificar.js` (debe terminar en "Todo correcto").
3. Subí los cambios a GitHub:
   ```bash
   git add -A
   git commit -m "Descripción del cambio"
   git push
   ```
   Render detecta el cambio y vuelve a publicar solo (pestaña **Events** del servicio).
   También se puede editar un archivo directamente en GitHub: al guardarlo, Render publica igual.
4. Revisá el sitio publicado: `node herramientas/verificar.js https://stm-punta-alta-demo.onrender.com`
5. Si algo salió mal, en Render → servicio → **Events** podés volver a una publicación anterior (**Rollback**).

## Cargar una noticia o actividad (con fotos)

Las publicaciones se leen completas en la web, con texto y galería de fotos, sin necesidad
de Facebook ni de ninguna cuenta. Cada una tiene su propia página (`noticia-....html`).

1. Copiá la carpeta `contenido/publicaciones/_plantilla/` y renombrala con la fecha y un título corto,
   sin acentos ni espacios: por ejemplo `2026-12-20-entrega-de-cajas-navidenas`.
2. Poné las fotos dentro de esa carpeta (JPG, PNG o WebP, tal como salen del celular).
3. Editá `publicacion.md`:
   - completá `titulo`, `fecha` (AAAA-MM-DD), `tipo` (`Noticia` o `Actividad`), `categoria` y `resumen`;
   - agregá una línea `foto: archivo.jpg | descripción` por cada foto, en el orden en que se van a ver
     (la primera es la portada). **La descripción es obligatoria**: la leen las personas ciegas y se
     muestra como epígrafe;
   - escribí el texto debajo de la segunda línea `---` (párrafos separados por una línea en blanco).
4. Regenerá y verificá: `python3 herramientas/generar_paginas.py` y `node herramientas/verificar.js`.
5. Subí los cambios (`git add -A`, `git commit`, `git push`). Render publica solo.

Qué hace el generador con las fotos: corrige la orientación de las fotos de celular, las reduce a
dos tamaños WebP (800 px para miniaturas y 1600 px para ampliar), y **elimina los metadatos**
(ubicación GPS, fecha y modelo de cámara). Las fotos originales quedan solo en `contenido/`.
Si una foto no tiene descripción o un dato obligatorio falta, el generador se detiene y dice qué corregir.

Para borrar una publicación, eliminá su carpeta y regenerá: se borran su página y sus fotos.

**Antes de publicar fotos con personas**, confirmá que tenés su autorización, en especial si aparecen menores.

## Cómo editar

- **Textos, datos de contacto, autoridades:** editá `herramientas/generar_paginas.py`
  (los datos de contacto están al principio, en variables como `TEL_SEDE` o `EMAIL`). Las noticias y actividades
  se cargan en `contenido/publicaciones/` (ver la sección anterior)
  y regenerá:
  ```bash
  python3 herramientas/generar_paginas.py
  ```
  Esto **sobrescribe** los `.html`, `robots.txt` y `sitemap.xml` de `sitio/`. Si editaste un `.html` a mano,
  pasá el cambio también al generador o se perderá la próxima vez.
- **Estilos:** `sitio/style.css` (no lo toca el generador). Los colores están en las variables de `:root`.
- **Fotos:** ver `IMAGENES.md`.
- **Quitar una etiqueta "A confirmar":** en el generador, borrá la llamada `{pend(...)}` junto al dato ya confirmado.

## Pasar del prototipo al sitio definitivo

1. Confirmar todos los datos de `PENDIENTES.md`.
2. En `herramientas/generar_paginas.py` poner `DEMO = False` y regenerar. Esto quita el aviso y las etiquetas,
   habilita la indexación en `robots.txt`, agrega las URL canónicas y usa `DOM_FINAL` (`https://www.stmpuntaalta.com`).
3. En `render.yaml`, borrar la cabecera `X-Robots-Tag` (y en Render, si se cargó a mano, en **Settings → Headers**).
4. Registrar el dominio y conectarlo en Render: servicio → **Settings → Custom Domains**.
5. Publicar y dar de alta el sitio y `sitemap.xml` en Google Search Console.

## Historial

- 08/12/2026 — Prototipo de demostración (modo DEMO, noindex, datos pendientes marcados).
- 08/12/2026 — Alojamiento cambiado de Netlify a Render (sitio estático gratuito).
- 08/12/2026 — Publicado en Render como Blueprint `stm-punta-alta`, servicio `stm-punta-alta-demo`
  (Static Site, gratuito): <https://stm-punta-alta-demo.onrender.com>. Verificación completa en celular y
  computadora sin fallas; cabecera `X-Robots-Tag: noindex` activa y `robots.txt` bloqueando buscadores.
- 08/12/2026 — Enlace de Facebook reemplazado por la dirección directa de la página oficial.
- 08/12/2026 — Sección "Noticias y actividades" con página propia por publicación, galería de fotos con visor,
  filtros y botón Compartir; las publicaciones se cargan como carpetas en `contenido/publicaciones/`.
- 08/12/2026 — Render conectado a GitHub (acceso limitado al repositorio STM-PUNTA-ALTA): publicación automática en cada `git push` a `main`, verificada.
