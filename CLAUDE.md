# Instrucciones de trabajo — sitio web STM Punta Alta

Estas reglas las fijó la responsable del proyecto y rigen todo el desarrollo y mantenimiento del sitio.

## Autonomía
- Ejecutar directamente todas las tareas al alcance, con las herramientas y permisos disponibles.
- Resolver los inconvenientes técnicos de forma autónoma. Ante una restricción técnica, buscar primero
  alternativas permitidas.
- Pedir intervención **solo** para confirmar decisiones, autorizar permisos o autenticar identidad.
- No delegar tareas manuales que se puedan hacer directamente.

## Límites
- No contratar servicios pagos. El sitio usa el plan gratuito de sitios estáticos de Render.
- No modificar otros proyectos: ni otros repositorios de GitHub ni otros servicios de Render
  (en particular, el servicio `n8n:latest`).
- No inventar información institucional. Lo no confirmado se marca con `pend()` ("A confirmar")
  y se anota en `PENDIENTES.md`.

## Flujo de cada cambio
1. Editar `herramientas/generar_paginas.py` (contenido), `contenido/publicaciones/` (noticias y actividades,
   ver LEEME.md) o `sitio/style.css` / `sitio/script.js`.
2. Regenerar: `python3 herramientas/generar_paginas.py`.
3. Verificar localmente: `node herramientas/verificar.js` → debe decir "Todo correcto".
4. Commit y `git push origin main`: Render publica solo (servicio `stm-punta-alta-demo`, autodeploy).
5. Verificar el sitio publicado: `node herramientas/verificar.js https://stm-punta-alta-demo.onrender.com`.
6. Actualizar `PENDIENTES.md` y el historial de `LEEME.md` cuando corresponda.

## Condiciones vigentes del prototipo
- Modo `DEMO = True`: aviso de prototipo, etiquetas "A confirmar", sin indexación
  (meta robots, cabecera `X-Robots-Tag` en `render.yaml` y `robots.txt` con `Disallow: /`).
- Enlaces externos (Facebook, WhatsApp, fuentes) con `target="_blank" rel="noopener"` y aviso para lectores de pantalla.
- Noticias y actividades: legibles completas en el sitio (texto + fotos), sin depender de redes sociales.
  Las fotos se publican solo si son propias o autorizadas, con descripción obligatoria y sin metadatos.
- Requisitos locales para generar: Python 3 con Pillow; Node con Playwright para verificar.
