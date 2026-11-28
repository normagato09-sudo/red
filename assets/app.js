/* [NOMBRE DE LA RED] · Interacciones de la web.
   Sin inteligencia artificial y sin llamadas a ningún servidor: todo funciona en el navegador.
   Los datos (idioma, ideas, votos, puntos) se guardan de momento en este navegador (localStorage). */
(function () {
  'use strict';

  var TEXTOS = window.TEXTOS || {};
  var guardado = {
    leer: function (clave, porDefecto) {
      try { var v = localStorage.getItem('red:' + clave); return v === null ? porDefecto : JSON.parse(v); } catch (e) { return porDefecto; }
    },
    escribir: function (clave, valor) {
      try { localStorage.setItem('red:' + clave, JSON.stringify(valor)); } catch (e) { /* sin almacenamiento: seguimos igual */ }
    }
  };

  var idioma = guardado.leer('idioma', 'es') === 'ca' ? 'ca' : 'es';

  function t(clave, datos) {
    var entrada = TEXTOS[clave];
    var texto = entrada ? (entrada[idioma] || entrada.es) : clave;
    if (datos) Object.keys(datos).forEach(function (k) { texto = texto.split('{' + k + '}').join(datos[k]); });
    return texto;
  }

  function $(sel, raiz) { return (raiz || document).querySelector(sel); }
  function $$(sel, raiz) { return Array.prototype.slice.call((raiz || document).querySelectorAll(sel)); }
  function crear(tag, clase, texto) {
    var el = document.createElement(tag);
    if (clase) el.className = clase;
    if (texto !== undefined) el.textContent = texto;
    return el;
  }

  /* ---------- Idioma ---------- */
  function aplicarIdioma() {
    document.documentElement.lang = idioma;
    $$('[data-t]').forEach(function (el) { el.textContent = t(el.getAttribute('data-t')); });
    $$('[data-t-ph]').forEach(function (el) { el.placeholder = t(el.getAttribute('data-t-ph')); });
    $$('[data-t-aria]').forEach(function (el) {
      var actual = el.getAttribute('aria-label') || '';
      var resto = actual.indexOf('[') > -1 ? ' ' + actual.slice(actual.indexOf('[')) : '';
      el.setAttribute('aria-label', t(el.getAttribute('data-t-aria')) + resto);
    });
    var titulo = $('title[data-t-title]');
    if (titulo) document.title = t(titulo.getAttribute('data-t-title')) + ' · ' + t('red');
    $$('[data-idioma]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-idioma') === idioma)); });
    document.dispatchEvent(new CustomEvent('red:idioma'));
  }

  $$('[data-idioma]').forEach(function (b) {
    b.addEventListener('click', function () {
      idioma = b.getAttribute('data-idioma');
      guardado.escribir('idioma', idioma);
      aplicarIdioma();
    });
  });

  /* ---------- Menú ---------- */
  var botonMenu = $('.boton-menu');
  var menu = $('#menu');
  function cerrarMenu(devolverFoco) {
    if (!menu || menu.hidden) return;
    menu.hidden = true;
    botonMenu.setAttribute('aria-expanded', 'false');
    if (devolverFoco) botonMenu.focus();
  }
  if (botonMenu && menu) {
    botonMenu.addEventListener('click', function () {
      var abrir = menu.hidden;
      menu.hidden = !abrir;
      botonMenu.setAttribute('aria-expanded', String(abrir));
      if (abrir) { var primero = $('a', menu); if (primero) primero.focus(); }
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') cerrarMenu(true); });
  }

  /* ---------- Utilidades de formularios ---------- */
  function mostrar(el, si) { if (el) el.hidden = !si; }
  function marcarError(campo, si) { if (campo) campo.setAttribute('aria-invalid', si ? 'true' : 'false'); }
  function vacio(campo) { return !campo || !campo.value.trim(); }

  // Botones "Pedir otra llamada", "Escribir otro mensaje"
  $$('[data-reiniciar]').forEach(function (b) {
    b.addEventListener('click', function () {
      var form = document.getElementById(b.getAttribute('data-reiniciar'));
      form.reset();
      mostrar(form, true);
      mostrar(b.closest('.hecho'), false);
      var primero = $('input', form); if (primero) primero.focus();
    });
  });

  /* ---------- Inicio: pedir un viaje ---------- */
  var paraOtra = $('#para-otra');
  if (paraOtra) {
    paraOtra.addEventListener('change', function () {
      mostrar($('#otra-persona'), paraOtra.checked);
      paraOtra.setAttribute('aria-expanded', String(paraOtra.checked));
    });
  }
  var formViaje = $('#form-viaje');
  if (formViaje) {
    formViaje.addEventListener('submit', function (e) {
      e.preventDefault();
      mostrar($('#buscando'), true);
    });
  }

  /* ---------- Plataformas: avísame ---------- */
  var avisar = $('#avisar');
  if (avisar) {
    var avisado = guardado.leer('avisoHerramientas', false);
    var pintarAviso = function () {
      avisar.setAttribute('aria-pressed', String(avisado));
      avisar.setAttribute('data-t', avisado ? 'p_avisado' : 'p_avisar');
      avisar.textContent = t(avisado ? 'p_avisado' : 'p_avisar');
      avisar.classList.toggle('boton--hecho', avisado);
      avisar.classList.toggle('boton--linea', !avisado);
    };
    avisar.addEventListener('click', function () { avisado = !avisado; guardado.escribir('avisoHerramientas', avisado); pintarAviso(); });
    pintarAviso();
  }

  /* ---------- Ayuda: pedir una llamada y vídeos ---------- */
  var formLlamada = $('#form-llamada');
  if (formLlamada) {
    formLlamada.addEventListener('submit', function (e) {
      e.preventDefault();
      var tel = formLlamada.elements.telefono;
      var falta = vacio(tel);
      marcarError(tel, falta);
      mostrar($('#error-llamada'), falta);
      if (falta) { tel.focus(); return; }
      mostrar(formLlamada, false);
      var hecho = $('#hecho-llamada');
      mostrar(hecho, true);
      $('button', hecho).focus();
    });
  }
  $$('.video').forEach(function (b) {
    b.addEventListener('click', function () { mostrar($('#video-pronto'), true); });
  });

  /* ---------- Contacto ---------- */
  var formContacto = $('#form-contacto');
  if (formContacto) {
    formContacto.addEventListener('submit', function (e) {
      e.preventDefault();
      var c = formContacto.elements.contacto, m = formContacto.elements.mensaje;
      var faltaC = vacio(c), faltaM = vacio(m);
      marcarError(c, faltaC); marcarError(m, faltaM);
      mostrar($('#error-contacto'), faltaC || faltaM);
      if (faltaC) { c.focus(); return; }
      if (faltaM) { m.focus(); return; }
      mostrar(formContacto, false);
      var hecho = $('#hecho-contacto');
      mostrar(hecho, true);
      $('button', hecho).focus();
    });
  }

  /* ---------- Ideas: proponer, votar y ordenar ---------- */
  var formIdea = $('#form-idea');
  if (formIdea) {
    var ideas = guardado.leer('ideas', []);
    var votos = guardado.leer('votos', {});
    var orden = 'votos';
    var lista = $('#ideas-lista');

    var pintarIdeas = function () {
      mostrar($('#ideas-vacio'), ideas.length === 0);
      var max = ideas.reduce(function (m, i) { return Math.max(m, i.votos); }, 0);
      var ordenadas = ideas.slice().sort(function (a, b) {
        return orden === 'votos' ? (b.votos - a.votos) || (b.id - a.id) : b.id - a.id;
      });
      lista.textContent = '';
      ordenadas.forEach(function (idea) {
        var votada = !!votos[idea.id];
        var top = max > 0 && idea.votos === max;
        var li = crear('li', 'tarjeta idea' + (top ? ' idea--top' : ''));
        var boton = crear('button', 'voto');
        boton.type = 'button';
        boton.setAttribute('aria-pressed', String(votada));
        boton.setAttribute('aria-label', (votada ? t('d_quitar') : t('d_votar')) + ': ' + idea.titulo);
        boton.innerHTML = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 15l6-6 6 6"></path></svg>';
        boton.appendChild(crear('span', '', String(idea.votos)));
        boton.addEventListener('click', function () {
          votos[idea.id] = !votada;
          idea.votos += votada ? -1 : 1;
          guardado.escribir('votos', votos);
          guardado.escribir('ideas', ideas);
          pintarIdeas();
          var mismo = lista.querySelector('[data-id="' + idea.id + '"] .voto');
          if (mismo) mismo.focus();
        });
        li.setAttribute('data-id', idea.id);
        li.appendChild(boton);

        var cuerpo = crear('div');
        cuerpo.style.cssText = 'flex:1;min-width:0;display:flex;flex-direction:column;gap:6px';
        var etiquetas = crear('div');
        etiquetas.style.cssText = 'display:flex;flex-wrap:wrap;gap:8px';
        etiquetas.appendChild(crear('span', 'etiqueta etiqueta--piedra', t('d_k_' + idea.tipo)));
        if (top) etiquetas.appendChild(crear('span', 'etiqueta etiqueta--olivo-fuerte', t('d_haremos')));
        cuerpo.appendChild(etiquetas);
        var h3 = crear('h3', '', idea.titulo);
        h3.style.cssText = 'font-size:21px;overflow-wrap:anywhere';
        cuerpo.appendChild(h3);
        if (idea.texto) {
          var p = crear('p', 'suave', idea.texto);
          p.style.cssText = 'font-size:17px;overflow-wrap:anywhere';
          cuerpo.appendChild(p);
        }
        cuerpo.appendChild(crear('span', 'nota', idea.pueblo || t('d_sinPueblo')));
        li.appendChild(cuerpo);
        lista.appendChild(li);
      });
    };

    $$('[data-orden]').forEach(function (b) {
      b.addEventListener('click', function () {
        orden = b.getAttribute('data-orden');
        $$('[data-orden]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        pintarIdeas();
      });
    });

    formIdea.addEventListener('submit', function (e) {
      e.preventDefault();
      var titulo = formIdea.elements.titulo;
      var falta = vacio(titulo);
      marcarError(titulo, falta);
      mostrar($('#error-idea'), falta);
      mostrar($('#gracias-idea'), false);
      if (falta) { titulo.focus(); return; }
      var id = ideas.reduce(function (m, i) { return Math.max(m, i.id); }, 0) + 1;
      ideas.push({
        id: id,
        tipo: formIdea.elements.tipo.value || 'new',
        titulo: titulo.value.trim(),
        texto: formIdea.elements.texto.value.trim(),
        pueblo: formIdea.elements.pueblo.value.trim(),
        votos: 0
      });
      guardado.escribir('ideas', ideas);
      formIdea.reset();
      orden = 'nuevas';
      $$('[data-orden]').forEach(function (x) { x.setAttribute('aria-pressed', String(x.getAttribute('data-orden') === 'nuevas')); });
      pintarIdeas();
      mostrar($('#gracias-idea'), true);
    });

    document.addEventListener('red:idioma', pintarIdeas);
    pintarIdeas();
  }

  /* ---------- Perfil: puntos, regalos y personas que ayudo ---------- */
  var saldoEl = $('#saldo');
  if (saldoEl) {
    var puntos = guardado.leer('puntos', 120);
    var regalos = guardado.leer('regalos', []);
    var personas = guardado.leer('personas', []);
    var formRegalo = $('#regalar');
    var abrirRegalo = $('#abrir-regalo');
    var errorRegalo = $('#error-regalo');
    var hechoRegalo = $('#hecho-regalo');
    var historial = $('#historial-lista');
    var ultimoRegalo = null;

    var pintarSaldo = function () { saldoEl.textContent = String(puntos); };
    var pintarRegalos = function () {
      $$('[data-regalo]', historial).forEach(function (li) { li.remove(); });
      regalos.slice().reverse().forEach(function (r) {
        var li = crear('li');
        li.setAttribute('data-regalo', '');
        li.appendChild(crear('span', '', t('f_logRegalo', { who: r.quien })));
        li.appendChild(crear('strong', 'menos', '−' + r.n));
        historial.insertBefore(li, historial.firstChild);
      });
      if (ultimoRegalo) hechoRegalo.textContent = t('f_hecho', ultimoRegalo);
    };
    var pintarPersonas = function () {
      var ul = $('#ayudo-lista');
      ul.textContent = '';
      mostrar($('#ayudo-vacio'), personas.length === 0);
      personas.forEach(function (p) {
        var li = crear('li');
        li.style.cssText = 'display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:16px;background:#fff;animation:sube .4s ease both';
        var inicial = crear('span', '', (p.nombre.charAt(0) || '?').toUpperCase());
        inicial.setAttribute('aria-hidden', 'true');
        inicial.style.cssText = 'flex-shrink:0;width:48px;height:48px;border-radius:50%;background:var(--piedra);display:flex;align-items:center;justify-content:center;font-weight:700;font-size:19px;color:var(--teja-oscuro)';
        var datos = crear('span');
        datos.style.cssText = 'display:flex;flex-direction:column';
        var nombre = crear('strong', '', p.nombre); nombre.style.fontSize = '18px';
        datos.appendChild(nombre);
        if (p.relacion) { var rel = crear('span', 'nota', p.relacion); rel.style.fontSize = '15px'; datos.appendChild(rel); }
        li.appendChild(inicial); li.appendChild(datos);
        ul.appendChild(li);
      });
    };

    var alternarRegalo = function (abrir) {
      mostrar(formRegalo, abrir);
      abrirRegalo.setAttribute('aria-expanded', String(abrir));
      mostrar(errorRegalo, false);
      if (abrir) { mostrar(hechoRegalo, false); formRegalo.elements.quien.focus(); }
    };
    abrirRegalo.addEventListener('click', function () { alternarRegalo(formRegalo.hidden); });
    if (location.hash === '#regalar') alternarRegalo(true);

    formRegalo.addEventListener('submit', function (e) {
      e.preventDefault();
      var quien = formRegalo.elements.quien.value.trim();
      var n = parseInt(formRegalo.elements.cuantos.value, 10);
      var error = '';
      if (!quien) error = t('f_errQuien');
      else if (!n || n < 1) error = t('f_errNum');
      else if (n > puntos) error = t('f_errMax', { n: puntos });
      if (error) { errorRegalo.textContent = error; mostrar(errorRegalo, true); return; }
      puntos -= n;
      regalos.push({ quien: quien, n: n });
      guardado.escribir('puntos', puntos);
      guardado.escribir('regalos', regalos);
      ultimoRegalo = { n: n, who: quien };
      formRegalo.reset();
      alternarRegalo(false);
      pintarSaldo();
      pintarRegalos();
      mostrar(hechoRegalo, true);
      abrirRegalo.focus();
    });

    var formPersona = $('#form-persona');
    var abrirPersona = $('#abrir-persona');
    var alternarPersona = function (abrir) {
      mostrar(formPersona, abrir);
      abrirPersona.setAttribute('aria-expanded', String(abrir));
      abrirPersona.setAttribute('data-t', abrir ? 'f_cancelar' : 'f_anadir');
      abrirPersona.textContent = t(abrir ? 'f_cancelar' : 'f_anadir');
      if (abrir) formPersona.elements.nombre.focus();
    };
    abrirPersona.addEventListener('click', function () { alternarPersona(formPersona.hidden); });
    formPersona.addEventListener('submit', function (e) {
      e.preventDefault();
      var nombre = formPersona.elements.nombre;
      if (vacio(nombre)) { marcarError(nombre, true); nombre.focus(); return; }
      marcarError(nombre, false);
      personas.push({ nombre: nombre.value.trim(), relacion: formPersona.elements.relacion.value.trim() });
      guardado.escribir('personas', personas);
      formPersona.reset();
      alternarPersona(false);
      pintarPersonas();
    });

    document.addEventListener('red:idioma', pintarRegalos);
    pintarSaldo();
    pintarRegalos();
    pintarPersonas();
  }

  aplicarIdioma();
})();
