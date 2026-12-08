'use strict';

/**
 * script.js — se carga en todas las páginas con `defer`.
 * Cada función comprueba que sus elementos existen antes de actuar.
 */
document.addEventListener('DOMContentLoaded', () => {
  initMenu();
  initFormulario();
  initAnio();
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
