# STM Punta Alta: pendientes antes de publicar

## Datos a confirmar
- [ ] Teléfonos **2932-516266** (sede y WhatsApp) y **2932-576433** (turnos de salud): verificar prefijo y vigencia.
- [ ] Enlace de WhatsApp: se armó como `https://wa.me/5492932516266` (formato de celular argentino). Probarlo desde un teléfono.
- [ ] Salud: especialidades, días y horarios de los consultorios (hoy la página pide confirmarlos al sacar turno).
- [ ] Camping Pehuen Co: temporada, tarifas, servicios y condiciones (hoy dice "consultá en la sede").
- [ ] Convenios: listado de comercios, requisitos y descuentos.
- [ ] Ortografía de los nombres de las autoridades según la certificación oficial.
- [ ] Período de mandato de las autoridades electas el 15/05/2025 (hoy la web solo indica la fecha de elección).
- [ ] Número registral de personería gremial (no es el número de resolución 1289/2008).
- [ ] Fecha de fundación del sindicato (no figura en la web).
- [ ] Textos de las noticias: están redactados solo con los datos del relevamiento, porque no se pudieron leer las notas originales. Revisarlos contra cada fuente.

## Materiales a conseguir
- [x] Escudo oficial incorporado (`img/logo-stm.png`).
- [ ] Versión del escudo en mayor resolución (SVG, o PNG de 600 px de alto o más): la recibida mide 178 × 200 px.
- [ ] Fotos propias o autorizadas: sede, consultorios, camping y obra del SUM (ver `IMAGENES.md`).
- [ ] Fotos para las noticias y actividades (con autorización de quienes aparecen) y nuevas publicaciones
      (ver "Cargar una noticia o actividad" en LEEME.md).
- [ ] Estatuto vigente (para la página Normativa).

## Técnico
- [ ] Formulario de contacto: elegir servicio de envío (por ejemplo Formspree), y en `contacto.html`
      reemplazar `data-pendiente` por `action="URL-DEL-SERVICIO"`. Mientras tanto, el formulario
      indica el correo y el WhatsApp como alternativa.
- [x] Prototipo publicado en Render: https://stm-punta-alta-demo.onrender.com (no indexado).
- [ ] Más adelante: registrar el dominio `stmpuntaalta.com` y pasar a `DEMO = False` (ver LEEME.md).
- [ ] Dar de alta el sitio y `sitemap.xml` en Google Search Console.
- [ ] Al publicar noticias nuevas, actualizar la fecha `lastmod` de `noticias.html` en `sitemap.xml`.
