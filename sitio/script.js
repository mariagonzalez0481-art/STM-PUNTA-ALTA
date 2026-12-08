'use strict';

/**
 * script.js — se carga en todas las páginas con `defer`.
 * Cada función comprueba que sus elementos existen antes de actuar.
 */
document.addEventListener('DOMContentLoaded', () => {
  initMenu();
  initFormulario();
  initAnio();
  initFiltros();
  initGaleria();
  initCompartir();
});

/* Menú móvil accesible --------------------- */
function initMenu() {
  const toggle = document.querySelector('.nav-toggle');
  const menu = document.getElementById('menu-principal');
  if (!toggle || !menu) return;

  const etiqueta = toggle.querySelector('.sr-only');

  const setAbierto = (abierto) => {
    toggle.setAttribute('aria-expanded', String(abierto));
    menu.classList.toggle('is-open', abierto);
    if (etiqueta) etiqueta.textContent = abierto ? 'Cerrar menú' : 'Abrir menú';
  };

  toggle.addEventListener('click', () => {
    setAbierto(toggle.getAttribute('aria-expanded') !== 'true');
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && menu.classList.contains('is-open')) {
      setAbierto(false);
      toggle.focus();
    }
  });

  // Cierra el menú si se pasa a escritorio con él abierto
  window.matchMedia('(min-width: 64em)').addEventListener('change', (e) => {
    if (e.matches) setAbierto(false);
  });
}

/* Validación del formulario ---------------- */
function initFormulario() {
  const form = document.querySelector('.form');
  if (!form) return;

  const estado = form.querySelector('.form__estado');

  const mensajeError = (campo) => {
    if (campo.validity.valueMissing) {
      return campo.type === 'checkbox' ? 'Debes aceptar para continuar.' : 'Este campo es obligatorio.';
    }
    if (campo.validity.typeMismatch && campo.type === 'email') return 'Escribe un email válido, por ejemplo nombre@correo.com.';
    return '';
  };

  const validarCampo = (campo) => {
    const error = mensajeError(campo);
    const idError = `${campo.id}-error`;
    let nodo = document.getElementById(idError);

    if (error) {
      if (!nodo) {
        nodo = document.createElement('p');
        nodo.className = 'form__error';
        nodo.id = idError;
        campo.closest('.form__campo')?.append(nodo);
      }
      nodo.textContent = error;
      campo.setAttribute('aria-invalid', 'true');
      campo.setAttribute('aria-describedby', idError);
    } else {
      campo.removeAttribute('aria-invalid');
      if (nodo) nodo.textContent = '';
    }
    return !error;
  };

  const campos = [...form.querySelectorAll('input[required], textarea[required]')];
  campos.forEach((campo) => {
    campo.addEventListener('blur', () => validarCampo(campo));
    // El error se borra mientras se escribe (no al salir del campo),
    // para que el formulario no "salte" justo cuando la persona hace clic en otro control.
    const alCorregir = () => { if (campo.getAttribute('aria-invalid') === 'true') validarCampo(campo); };
    campo.addEventListener('input', alCorregir);
    campo.addEventListener('change', alCorregir);
  });

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const invalidos = campos.filter((campo) => !validarCampo(campo));
    if (invalidos.length) {
      invalidos[0].focus();
      return;
    }

    // Mientras no se configure un servicio de envío, se ofrecen otras vías de contacto.
    if (form.hasAttribute('data-pendiente') || !form.getAttribute('action')) {
      if (estado) {
        estado.textContent = 'El envío en línea estará disponible próximamente. Mientras tanto, escribinos a stmpuntaalta@gmail.com o por WhatsApp al 2932-516266.';
      }
      return;
    }

    if (estado) estado.textContent = 'Enviando…';
    try {
      const respuesta = await fetch(form.action, {
        method: form.method,
        body: new FormData(form),
        headers: { Accept: 'application/json' },
      });
      if (!respuesta.ok) throw new Error(respuesta.statusText);
      form.reset();
      if (estado) estado.textContent = 'Gracias, hemos recibido tu mensaje. Te responderemos pronto.';
    } catch {
      if (estado) estado.textContent = 'No se pudo enviar el mensaje. Inténtalo de nuevo o escríbenos por email.';
    }
  });
}

/* Año actual en el footer ------------------ */
function initAnio() {
  const el = document.querySelector('[data-anio]');
  if (el) el.textContent = String(new Date().getFullYear());
}

/* Filtros de noticias y actividades -------- */
function initFiltros() {
  const grupo = document.querySelector('.filtros');
  const lista = document.querySelector('#publicaciones .pubs');
  if (!grupo || !lista) return;

  const botones = [...grupo.querySelectorAll('.filtro')];
  const items = [...lista.querySelectorAll('[data-tipo]')];
  const vacio = document.querySelector('.pubs__vacio');
  const estado = document.querySelector('.filtros__estado');
  grupo.hidden = false; // sin JS no se muestran los filtros y se ven todas

  const aplicar = (filtro) => {
    let visibles = 0;
    items.forEach((item) => {
      const ver = filtro === 'todas' || item.dataset.tipo === filtro;
      item.hidden = !ver;
      if (ver) visibles++;
    });
    botones.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.filtro === filtro)));
    if (vacio) vacio.hidden = visibles > 0;
    if (estado) estado.textContent = `${visibles} publicaci${visibles === 1 ? 'ón' : 'ones'}`;
  };

  botones.forEach((b) => b.addEventListener('click', () => {
    aplicar(b.dataset.filtro);
    history.replaceState(null, '', b.dataset.filtro === 'todas' ? location.pathname : `#${b.dataset.filtro}`);
  }));

  const inicial = location.hash.slice(1);
  if (botones.some((b) => b.dataset.filtro === inicial)) aplicar(inicial);
}

/* Visor de fotos de la galería -------------- */
function initGaleria() {
  const enlaces = [...document.querySelectorAll('.galeria__item')];
  if (!enlaces.length || typeof HTMLDialogElement === 'undefined') return;

  const fotos = enlaces.map((a) => {
    const img = a.querySelector('img');
    return { src: a.getAttribute('href'), alt: img ? img.alt : '', w: a.dataset.ancho, h: a.dataset.alto };
  });

  const dialogo = document.createElement('dialog');
  dialogo.className = 'lightbox';
  dialogo.setAttribute('aria-label', 'Visor de fotos');
  dialogo.innerHTML = `
    <div class="lightbox__marco">
      <div class="lightbox__barra">
        <span class="lightbox__contador" aria-live="polite"></span>
        <button type="button" class="lightbox__cerrar">Cerrar ✕</button>
      </div>
      <figure class="lightbox__figura">
        <img alt="">
        <figcaption class="lightbox__epigrafe"></figcaption>
      </figure>
      <div class="lightbox__nav">
        <button type="button" class="lightbox__ant" aria-label="Foto anterior">← Anterior</button>
        <button type="button" class="lightbox__sig" aria-label="Foto siguiente">Siguiente →</button>
      </div>
    </div>`;
  document.body.append(dialogo);

  const imagen = dialogo.querySelector('img');
  const epigrafe = dialogo.querySelector('.lightbox__epigrafe');
  const contador = dialogo.querySelector('.lightbox__contador');
  let actual = 0;
  let origen = null;

  const mostrar = (i) => {
    actual = (i + fotos.length) % fotos.length;
    const f = fotos[actual];
    imagen.src = f.src;
    imagen.alt = f.alt;
    if (f.w && f.h) { imagen.width = f.w; imagen.height = f.h; }
    epigrafe.textContent = f.alt;
    contador.textContent = `Foto ${actual + 1} de ${fotos.length}`;
    // Precarga la siguiente para que el paso sea inmediato
    const sig = new Image();
    sig.src = fotos[(actual + 1) % fotos.length].src;
  };

  enlaces.forEach((a, i) => a.addEventListener('click', (e) => {
    e.preventDefault();
    origen = a;
    mostrar(i);
    dialogo.showModal();
  }));

  dialogo.querySelector('.lightbox__cerrar').addEventListener('click', () => dialogo.close());
  dialogo.querySelector('.lightbox__ant').addEventListener('click', () => mostrar(actual - 1));
  dialogo.querySelector('.lightbox__sig').addEventListener('click', () => mostrar(actual + 1));
  dialogo.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') mostrar(actual - 1);
    if (e.key === 'ArrowRight') mostrar(actual + 1);
  });
  // Cerrar tocando el fondo oscuro
  dialogo.addEventListener('click', (e) => {
    if (e.target === dialogo || e.target.classList.contains('lightbox__figura')) dialogo.close();
  });
  // Deslizar con el dedo en el celular
  let x0 = null;
  dialogo.addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; }, { passive: true });
  dialogo.addEventListener('touchend', (e) => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 50) mostrar(actual + (dx < 0 ? 1 : -1));
    x0 = null;
  });
  dialogo.addEventListener('close', () => {
    imagen.removeAttribute('src');
    if (origen) origen.focus();
  });
}

/* Compartir una publicación ------------------ */
function initCompartir() {
  const boton = document.querySelector('.compartir');
  if (!boton) return;
  const estado = document.querySelector('.compartir__estado');
  if (!navigator.share && !navigator.clipboard) return;
  boton.hidden = false;
  if (!navigator.share) boton.textContent = 'Copiar enlace';

  boton.addEventListener('click', async () => {
    const datos = { title: boton.dataset.titulo || document.title, url: location.href };
    try {
      if (navigator.share) {
        await navigator.share(datos);
      } else {
        await navigator.clipboard.writeText(location.href);
        if (estado) estado.textContent = 'Enlace copiado. Ya podés pegarlo en WhatsApp o donde quieras.';
      }
    } catch (err) {
      if (err && err.name !== 'AbortError' && estado) estado.textContent = 'No se pudo compartir. Copiá la dirección desde el navegador.';
    }
  });
}
