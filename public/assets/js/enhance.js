(function () {
  'use strict';

  // ── REPARAR RUTAS DE IMÁGENES (fallback; el build ya antepone el base) ──
  function fixImagePaths(scope) {
    var base = document.querySelector('meta[name="astro-base"]')?.content
      || window.location.pathname.match(/^(\/[^/]+)\/?/)?.[1]
      || '';
    if (!base || base === '/assets') return;
    var imgs = (scope || document).querySelectorAll('img[src^="/assets/"]');
    imgs.forEach(function (img) {
      img.src = base + img.src.replace(/^\/+/, '/');
    });
  }

  // ── OPTIMIZAR IMÁGENES DEL CONTENIDO (lazy + async) ───────────────
  function optimizeImages(scope) {
    var imgs = (scope || document).querySelectorAll('.prose-class img:not([loading])');
    imgs.forEach(function (img) {
      img.loading = 'lazy';
      img.decoding = 'async';
    });
  }

  function enhanceContent(scope) {
    fixImagePaths(scope);
    optimizeImages(scope);
    accessibleMath(scope);
    copyableMath(scope);
    linkTerms(scope);
    enhanceClassLinks(scope);
    enhanceMarginNotes(scope);
    enhanceVideos(scope);
  }
  window.EcoudeaEnhance = enhanceContent;

  // ── TÉRMINOS DEL GLOSARIO (<Term id> → enlace) ────────────────────
  // Sin JS el término se lee igual (estilo punteado por CSS); con JS enlaza.
  function linkTerms(scope) {
    var base = document.querySelector('meta[name="astro-base"]')?.content || '';
    var terms = (scope || document).querySelectorAll('term[id]:not([data-linked])');
    terms.forEach(function (t) {
      t.setAttribute('data-linked', '1');
      var a = document.createElement('a');
      a.href = base + '/glosario#term-' + t.getAttribute('id');
      a.className = 'term-ref';
      while (t.firstChild) a.appendChild(t.firstChild);
      t.appendChild(a);
    });
  }

  // ── LINKS ENTRE CLASES + VENTANA EMERGENTE ("RECORDERIS") ─────────
  var classLinksPromise = null;
  function loadClassLinks() {
    if (!classLinksPromise) {
      var base = (document.querySelector('meta[name="astro-base"]')?.content || '').replace(/\/$/, '');
      classLinksPromise = fetch(base + '/assets/data/class-links.json')
        .then(function (r) { return r.ok ? r.json() : {}; })
        .catch(function () { return {}; });
    }
    return classLinksPromise;
  }

  function getPopover() {
    var pop = document.getElementById('eco-class-popover');
    if (pop) return pop;
    pop = document.createElement('div');
    pop.id = 'eco-class-popover';
    pop.className = 'eco-class-popover';
    pop.setAttribute('role', 'tooltip');
    pop.hidden = true;
    pop.innerHTML =
      '<div class="eco-pop-meta"></div>' +
      '<div class="eco-pop-title"></div>' +
      '<div class="eco-pop-body"></div>' +
      '<a class="eco-pop-go" href="#">Abrir clase →</a>';
    document.body.appendChild(pop);
    return pop;
  }

  function enhanceClassLinks(scope) {
    var root = (scope || document).querySelector('.prose-class') || (scope || document);
    var links = root.querySelectorAll('a[href*="/cursos/"]:not([data-class-ref]):not(.eq-ref):not(.term-ref)');
    if (!links.length) return;

    var pop = getPopover();
    var hideTimer = null;
    var activeAnchor = null;

    function hidePop() {
      clearTimeout(hideTimer);
      pop.hidden = true;
      activeAnchor = null;
    }

    function scheduleHide() {
      clearTimeout(hideTimer);
      hideTimer = setTimeout(hidePop, 140);
    }

    if (!pop.dataset.bound) {
      pop.dataset.bound = '1';
      pop.addEventListener('mouseenter', function () { clearTimeout(hideTimer); });
      pop.addEventListener('mouseleave', scheduleHide);
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && !pop.hidden) hidePop();
      });
      document.addEventListener('click', function (e) {
        if (!pop.hidden && !pop.contains(e.target) && activeAnchor && !activeAnchor.contains(e.target)) {
          hidePop();
        }
      });
    }

    links.forEach(function (a) {
      var href = a.getAttribute('href') || '';
      var m = href.match(/\/cursos\/([^/?#]+)\/([^/?#]+)/);
      if (!m) return;
      var classId = m[2];
      a.setAttribute('data-class-ref', classId);
      a.classList.add('class-ref');

      var customTip = a.getAttribute('title');
      if (customTip) {
        a.dataset.recorderis = customTip;
        a.removeAttribute('title');
      }

      async function showPop() {
        clearTimeout(hideTimer);
        activeAnchor = a;
        var data = await loadClassLinks();
        var info = data[classId] || {};
        var meta = info.unit || 'Clase relacionada';
        var title = info.title || a.textContent.trim();
        var body = a.dataset.recorderis || info.summary || 'Haz clic para repasar este concepto en su clase original.';

        pop.querySelector('.eco-pop-meta').textContent = 'Recorderis · ' + meta;
        pop.querySelector('.eco-pop-title').textContent = title;
        pop.querySelector('.eco-pop-body').textContent = body;
        var goEl = pop.querySelector('.eco-pop-go');
        goEl.style.display = '';
        goEl.setAttribute('href', a.href);

        pop.hidden = false;
        var rect = a.getBoundingClientRect();
        var pw = pop.offsetWidth || 300;
        var ph = pop.offsetHeight || 120;
        var left = Math.min(Math.max(12, rect.left), window.innerWidth - pw - 12);
        var top = rect.bottom + 8 + ph > window.innerHeight && rect.top - ph - 8 > 12
          ? rect.top - ph - 8
          : rect.bottom + 8;
        pop.style.left = left + 'px';
        pop.style.top = top + 'px';
      }

      a.addEventListener('mouseenter', showPop);
      a.addEventListener('focus', showPop);
      a.addEventListener('mouseleave', scheduleHide);
      a.addEventListener('blur', scheduleHide);
      a.addEventListener('click', function (e) {
        var isTouch = window.matchMedia && window.matchMedia('(hover: none)').matches;
        if (isTouch && activeAnchor !== a) {
          e.preventDefault();
          showPop();
        }
      });
    });
  }

  // ── NOTAS / VOCABULARIO DESPLEGABLE AL MARGEN (<Def title text>) ──
  function enhanceMarginNotes(scope) {
    var root = (scope || document).querySelector('.prose-class') || (scope || document);
    var defs = root.querySelectorAll('def[text]');
    var aside = document.getElementById('class-glosa');
    if (!defs.length) {
      if (aside) {
        aside.classList.add('hidden');
        aside.classList.remove('xl:block');
      }
      return;
    }

    var items = [];
    var seen = {};
    defs.forEach(function (el) {
      var term = (el.getAttribute('title') || el.textContent || '').trim();
      var text = (el.getAttribute('text') || '').trim();
      if (!term || !text) return;
      var key = term.toLowerCase();
      if (!seen[key]) {
        seen[key] = { key: key, term: term, text: text };
        items.push(seen[key]);
      }
      el.classList.add('glosa-ref');
      el.setAttribute('tabindex', '0');
      el.setAttribute('role', 'button');
      el.setAttribute('aria-label', 'Definición de ' + term);
      el.dataset.glosaKey = key;
    });

    if (!items.length) return;

    var listEl = aside ? aside.querySelector('.eco-glosa-list') : null;
    if (aside && listEl) {
      listEl.innerHTML = '';
      items.forEach(function (it) {
        var det = document.createElement('details');
        det.className = 'eco-glosa-item';
        det.dataset.glosaKey = it.key;
        var sum = document.createElement('summary');
        sum.textContent = it.term;
        var p = document.createElement('p');
        p.textContent = it.text;
        det.appendChild(sum);
        det.appendChild(p);
        det.addEventListener('toggle', function () {
          if (det.open) {
            listEl.querySelectorAll('details.eco-glosa-item').forEach(function (other) {
              if (other !== det) other.open = false;
            });
          }
        });
        listEl.appendChild(det);
      });
      aside.classList.remove('hidden');
      aside.classList.add('xl:block');
    }

    var pop = getPopover();
    defs.forEach(function (el) {
      if (el.dataset.glosaBound) return;
      el.dataset.glosaBound = '1';
      function openDef(e) {
        if (e.type === 'keydown' && e.key !== 'Enter' && e.key !== ' ') return;
        if (e.type === 'keydown') e.preventDefault();
        var key = el.dataset.glosaKey;
        var item = seen[key];
        if (!item) return;

        if (aside && window.innerWidth >= 1280) {
          var target = aside.querySelector('details[data-glosa-key="' + CSS.escape(key) + '"]');
          if (target) {
            target.open = true;
            target.classList.remove('is-flash');
            void target.offsetWidth;
            target.classList.add('is-flash');
            return;
          }
        }

        pop.querySelector('.eco-pop-meta').textContent = 'Vocabulario';
        pop.querySelector('.eco-pop-title').textContent = item.term;
        pop.querySelector('.eco-pop-body').textContent = item.text;
        pop.querySelector('.eco-pop-go').style.display = 'none';
        pop.hidden = false;
        var rect = el.getBoundingClientRect();
        var pw = pop.offsetWidth || 300;
        var ph = pop.offsetHeight || 110;
        var left = Math.min(Math.max(12, rect.left), window.innerWidth - pw - 12);
        var top = rect.bottom + 8 + ph > window.innerHeight && rect.top - ph - 8 > 12
          ? rect.top - ph - 8
          : rect.bottom + 8;
        pop.style.left = left + 'px';
        pop.style.top = top + 'px';
      }
      el.addEventListener('click', openDef);
      el.addEventListener('keydown', openDef);
    });
  }

  // ── VIDEOS MANIM / YOUTUBE (<eco-video youtube-id="..." title="...">) ─
  function enhanceVideos(scope) {
    var nodes = (scope || document).querySelectorAll('eco-video:not([data-video-ready])');
    nodes.forEach(function (el) {
      el.setAttribute('data-video-ready', '1');
      var id = (el.getAttribute('youtube-id') || '').trim();
      if (!/^[A-Za-z0-9_-]{11}$/.test(id)) return;
      var title = (el.getAttribute('title') || 'Video explicativo').trim();
      var poster = (el.getAttribute('poster') || '').trim();
      var transcript = (el.getAttribute('transcript-href') || '').trim();

      var wrap = document.createElement('div');
      wrap.className = 'eco-video relative w-full rounded-2xl overflow-hidden border border-border-subtle bg-black aspect-video my-6';

      if (poster) {
        var img = document.createElement('img');
        img.src = poster;
        img.alt = '';
        img.setAttribute('aria-hidden', 'true');
        img.className = 'absolute inset-0 w-full h-full object-cover opacity-60';
        img.loading = 'lazy';
        img.decoding = 'async';
        wrap.appendChild(img);
      }

      var grad = document.createElement('div');
      grad.className = 'absolute inset-0 bg-gradient-to-t from-black/80 via-black/30 to-black/40';
      wrap.appendChild(grad);

      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'absolute inset-0 w-full h-full flex flex-col items-center justify-center gap-3 cursor-pointer border-0 bg-transparent group';
      btn.setAttribute('aria-label', 'Reproducir video: ' + title);

      var circle = document.createElement('span');
      circle.className = 'w-16 h-16 sm:w-20 sm:h-20 rounded-full bg-accent/90 group-hover:bg-accent flex items-center justify-center transition-all duration-300 group-hover:scale-110 shadow-xl shadow-accent/30';
      circle.innerHTML = '<svg class="w-7 h-7 sm:w-8 sm:h-8 text-white ml-1" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" /></svg>';

      var lbl = document.createElement('span');
      lbl.className = 'text-sm font-medium text-white/90 px-4 text-center';
      lbl.textContent = title;

      btn.appendChild(circle);
      btn.appendChild(lbl);
      wrap.appendChild(btn);

      if (transcript) {
        var tr = document.createElement('a');
        tr.href = transcript;
        tr.className = 'absolute bottom-3 right-3 z-10 text-[11px] px-2 py-1 rounded-md bg-black/60 text-white/90 hover:text-white no-underline';
        tr.textContent = 'Transcripción';
        wrap.appendChild(tr);
      }

      btn.addEventListener('click', function () {
        if (!navigator.onLine) {
          lbl.textContent = 'Conéctate a internet para reproducir este video';
          return;
        }
        var iframe = document.createElement('iframe');
        iframe.src = 'https://www.youtube-nocookie.com/embed/' + id + '?rel=0&autoplay=1';
        iframe.title = title;
        iframe.className = 'absolute inset-0 w-full h-full border-0';
        iframe.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
        iframe.allowFullscreen = true;
        iframe.loading = 'lazy';
        wrap.replaceChildren(iframe);
      }, { once: true });

      el.replaceChildren(wrap);
    });
  }

  // ── FÓRMULAS DISPLAY ACCESIBLES CON TECLADO ─────────────────────
  // El scroll horizontal funciona sin JS; esto añade rol + etiqueta.
  function accessibleMath(scope) {
    var displays = (scope || document).querySelectorAll('.katex-display:not([data-a11y])');
    displays.forEach(function (d) {
      d.setAttribute('data-a11y', '1');
      d.setAttribute('tabindex', '0');
      d.setAttribute('role', 'region');
      d.setAttribute('aria-label', 'Fórmula matemática (desplaza horizontalmente si se desborda)');
    });
  }

  // ── BOTÓN COPIAR TEX (icono ▢ al final de cada fórmula display) ──
  // Lee el <annotation encoding="application/x-tex"> que emite KaTeX.
  // Icono discreto (fantasma, sin caja) debajo del bloque (CSS: .copy-tex-btn).
  // Copia robusta: Clipboard API + fallback textarea/execCommand.
  var COPY_SVG = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>';
  var CHECK_SVG = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="20 6 9 17 4 12"/></svg>';
  function fallbackCopy(text, done, fail) {
    try {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.cssText = 'position:fixed;top:0;left:0;opacity:0;';
      document.body.appendChild(ta);
      ta.select();
      ta.setSelectionRange(0, ta.value.length);
      var ok = document.execCommand('copy');
      document.body.removeChild(ta);
      if (ok) done(); else if (fail) fail();
    } catch (e) { if (fail) fail(); }
  }
  function copyText(text, done, fail) {
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(done, function () { fallbackCopy(text, done, fail); });
    } else {
      fallbackCopy(text, done, fail);
    }
  }
  function copyableMath(scope) {
    var displays = (scope || document).querySelectorAll('.katex-display:not([data-copy])');
    displays.forEach(function (d) {
      d.setAttribute('data-copy', '1');
      var ann = d.querySelector('annotation[encoding="application/x-tex"]') || d.querySelector('annotation');
      if (!ann || !ann.textContent) return;
      var tex = ann.textContent;
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'copy-tex-btn';
      btn.innerHTML = COPY_SVG;
      btn.setAttribute('aria-label', 'Copiar TeX de la fórmula');
      btn.setAttribute('title', 'Copiar TeX');
      btn.addEventListener('click', function (ev) {
        ev.preventDefault();
        ev.stopPropagation();
        copyText(tex, function () {
          btn.innerHTML = CHECK_SVG;
          btn.setAttribute('data-ok', '1');
          btn.setAttribute('aria-label', 'TeX copiado');
          setTimeout(function () {
            btn.innerHTML = COPY_SVG;
            btn.removeAttribute('data-ok');
            btn.setAttribute('aria-label', 'Copiar TeX de la fórmula');
          }, 1300);
        });
      });
      // Lugar fijo: DEBAJO del bloque, en flujo normal (nunca tapa el math
      // ni los tags, no depende del scroll). Hermano adyacente para el hover.
      if (d.parentNode) d.parentNode.insertBefore(btn, d.nextSibling);
      else d.appendChild(btn);
    });
  }

  function initEnhance() {
    var article = document.querySelector('.prose-class');
    if (article && !article.dataset.enhanced) {
      article.dataset.enhanced = '1';
      enhanceContent(article);
    }
    if (!article || article.dataset.controlsEnhanced) return;
    article.dataset.controlsEnhanced = '1';

    // ── Modernizar botones Show/Hide ────────────────────────────────
    var buttons = document.querySelectorAll('button[id^="Show"]');
    buttons.forEach(function (btn) {
      var num = btn.id.replace('Show', '');
      var content = document.getElementById('botoncito' + num);
      var hideBtn = document.getElementById('Hide' + num);
      if (!content) return;

      var wrapper = document.createElement('div');
      wrapper.className = 'overflow-hidden transition-all duration-500 ease-in-out my-3 rounded-xl border border-accent/20 bg-elevated/30';
      wrapper.style.maxHeight = '0';
      wrapper.style.opacity = '0';
      content.parentNode.insertBefore(wrapper, content);
      wrapper.appendChild(content);
      content.style.display = 'block';
      content.style.border = 'none';
      content.style.margin = '0';
      content.style.padding = '1.25rem';

      btn.className = 'inline-flex items-center gap-2 px-4 py-2.5 rounded-xl bg-accent text-white text-sm font-medium cursor-pointer hover:bg-accent-hover transition-all duration-200 border-0 shadow-sm hover:shadow-md mb-1';

      if (hideBtn) {
        hideBtn.className = 'inline-flex items-center gap-2 px-4 py-2.5 rounded-xl bg-secondary text-white text-sm font-medium cursor-pointer hover:bg-secondary-hover transition-all duration-200 border-0 shadow-sm hover:shadow-md mb-1';
        hideBtn.style.display = 'none';
      }

      btn.addEventListener('click', function () {
        wrapper.style.maxHeight = wrapper.scrollHeight + 'px';
        wrapper.style.opacity = '1';
        btn.style.display = 'none';
        if (hideBtn) hideBtn.style.display = 'inline-flex';
        enhanceContent(wrapper);
      });

      if (hideBtn) {
        hideBtn.addEventListener('click', function () {
          wrapper.style.maxHeight = '0';
          wrapper.style.opacity = '0';
          btn.style.display = 'inline-flex';
          hideBtn.style.display = 'none';
        });
      }
    });

    // ── Envolver tablas anchas para scroll horizontal en móvil ────────
    var articleEl = document.querySelector('.prose-class');
    if (articleEl) {
      articleEl.querySelectorAll('table').forEach(function (tbl) {
        if (tbl.parentElement && tbl.parentElement.classList.contains('table-scroll-wrap')) return;
        var wrap = document.createElement('div');
        wrap.className = 'table-scroll-wrap';
        tbl.parentNode.insertBefore(wrap, tbl);
        wrap.appendChild(tbl);
      });
    }

    // ── Table of Contents (TOC jerárquico + scrollspy, escritorio y móvil) ──
    var tocNavs = Array.prototype.slice.call(document.querySelectorAll('#class-toc nav, #class-toc-mobile nav, #class-toc-sheet nav'));
    var article = articleEl;
    if (article && tocNavs.length) {
      var headings = Array.prototype.slice.call(article.querySelectorAll('h2, h3'));
      if (headings.length === 0) {
        var mobileToc = document.getElementById('class-toc-mobile');
        if (mobileToc) mobileToc.classList.add('hidden');
        document.querySelectorAll('[data-toc-trigger]').forEach(function (el) { el.classList.add('hidden'); });
      }
      if (headings.length > 0) {
        var list = document.createElement('ul');
        list.className = 'space-y-1 toc-root';
        var groups = [];
        var currentGroup = null;
        var linkById = {};
        headings.forEach(function (h, i) {
          if (!h.id) h.id = 'toc-' + i;
          var a = document.createElement('a');
          a.href = '#' + h.id;
          a.setAttribute('data-toc-id', h.id);
          if (h.tagName === 'H2') {
            var li = document.createElement('li');
            li.className = 'toc-group';
            a.className = 'toc-h2 block text-xs font-semibold py-1.5 px-2 rounded-lg text-text-muted hover:text-accent hover:bg-accent-soft transition-colors no-underline';
            a.innerHTML = h.innerHTML;
            li.appendChild(a);
            var sub = document.createElement('ul');
            sub.className = 'toc-sub space-y-0.5 mt-0.5';
            li.appendChild(sub);
            list.appendChild(li);
            currentGroup = { h2: a, sub: sub, ids: [h.id] };
            groups.push(currentGroup);
            linkById[h.id] = a;
          } else {
            var sli = document.createElement('li');
            a.className = 'toc-h3 block text-[11px] py-1 px-2 pl-4 rounded-lg text-text-muted/80 hover:text-accent hover:bg-accent-soft transition-colors no-underline border-l border-transparent';
            a.innerHTML = h.innerHTML;
            sli.appendChild(a);
            if (currentGroup) {
              currentGroup.sub.appendChild(sli);
              currentGroup.ids.push(h.id);
            } else {
              var topLi = document.createElement('li');
              topLi.appendChild(a);
              list.appendChild(topLi);
            }
            linkById[h.id] = a;
          }
        });
        tocNavs.forEach(function (tocNav) {
          tocNav.appendChild(list.cloneNode(true));
        });

        var OFFSET = 140;
        var ticking = false;
        function headingTop(el) {
          var r = el.getBoundingClientRect();
          return r.top + window.scrollY;
        }
        function updateSpy() {
          var y = window.scrollY + OFFSET;
          var activeId = headings.length ? headings[0].id : null;
          headings.forEach(function (h) {
            if (headingTop(h) <= y) activeId = h.id;
          });
          // Aplica a todos los navs (escritorio + móvil); los grupos se
          // resuelven por estructura DOM, no por referencias únicas.
          tocNavs.forEach(function (tocNav) {
            tocNav.querySelectorAll('a[data-toc-id]').forEach(function (a) {
              a.classList.toggle('toc-active', a.getAttribute('data-toc-id') === activeId);
            });
            tocNav.querySelectorAll('.toc-group').forEach(function (li) {
              var ids = Array.prototype.map.call(
                li.querySelectorAll('a[data-toc-id]'),
                function (a) { return a.getAttribute('data-toc-id'); }
              );
              var sub = li.querySelector('.toc-sub');
              var h2 = li.querySelector('.toc-h2');
              var open = !!activeId && ids.indexOf(activeId) !== -1;
              if (sub) sub.classList.toggle('open', open);
              if (h2) h2.classList.toggle('toc-parent-active', open && ids[0] !== activeId);
            });
          });
          ticking = false;
        }
        window.addEventListener('scroll', function () {
          if (!ticking) { ticking = true; requestAnimationFrame(updateSpy); }
        }, { passive: true });
        updateSpy();
        setTimeout(updateSpy, 500);
      }
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initEnhance);
  else initEnhance();
  document.addEventListener('astro:page-load', initEnhance);
})();
