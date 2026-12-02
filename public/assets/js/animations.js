// ── Animaciones profesionales (inspiradas en GSAPify) ────────────────
// Implementadas con APIs nativas (IntersectionObserver, rAF) — sin librerías pesadas.
(function () {
  'use strict';

  // Movimiento responsable: si el usuario pide reducir movimiento,
  // se muestra el contenido final sin animar (contadores, typewriter,
  // tilt y parallax quedan desactivados; el reveal muestra todo).
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ── 1. Barra de progreso de scroll (GPU scaleX, singleton) ─────────
  function initScrollProgress() {
    var bar = document.getElementById('scroll-progress-bar');
    if (!bar) {
      bar = document.createElement('div');
      bar.id = 'scroll-progress-bar';
      bar.className = 'scroll-progress';
      bar.setAttribute('aria-hidden', 'true');
      document.body.appendChild(bar);
      var ticking = false;
      var update = function () {
        var h = document.documentElement;
        var max = h.scrollHeight - h.clientHeight;
        var ratio = max > 0 ? Math.min(1, Math.max(0, h.scrollTop / max)) : 0;
        bar.style.transform = 'scaleX(' + ratio.toFixed(4) + ')';
        ticking = false;
      };
      window.__ecoudeaScrollUpdate = update;
      window.addEventListener('scroll', function () {
        if (!ticking) { ticking = true; requestAnimationFrame(update); }
      }, { passive: true });
    }
    if (window.__ecoudeaScrollUpdate) window.__ecoudeaScrollUpdate();
  }

  // ── 2. Scroll reveal + stagger (ScrollTrigger + stagger) ───────────
  function initReveals() {
    var items = document.querySelectorAll('.reveal');
    if (!items.length || !('IntersectionObserver' in window) || reduceMotion) {
      items.forEach(function (el) { el.classList.add('is-visible'); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    items.forEach(function (el) { io.observe(el); });
  }

  // ── 3. Contadores animados (stats del hero) ────────────────────────
  function animateCount(el) {
    var target = parseInt(el.dataset.count, 10) || 0;
    var duration = 1200;
    var start = null;
    function step(ts) {
      if (!start) start = ts;
      var progress = Math.min((ts - start) / duration, 1);
      var eased = 1 - Math.pow(1 - progress, 4); // easeOutQuart
      el.textContent = Math.round(target * eased);
      if (progress < 1) requestAnimationFrame(step);
      else el.textContent = target;
    }
    requestAnimationFrame(step);
  }
  function initCounters() {
    var counters = document.querySelectorAll('[data-count]');
    if (!counters.length) return;
    if (!('IntersectionObserver' in window) || reduceMotion) {
      counters.forEach(function (el) { el.textContent = el.dataset.count; });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          animateCount(entry.target);
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.5 });
    counters.forEach(function (el) { io.observe(el); });
  }

  // ── 4. Typewriter en el hero (SplitText/TextPlugin simplificado) ───
  // Con reduced-motion (o sin el atributo) el texto queda intacto en el HTML.
  function initTypewriter(el) {
    if (!el || reduceMotion) return;
    var text = el.textContent;
    el.textContent = '';
    el.classList.add('typewriter');
    var i = 0;
    var speed = 38;
    function type() {
      if (i < text.length) {
        el.textContent = text.substring(0, i + 1);
        i++;
        setTimeout(type, speed);
      } else {
        el.classList.remove('typewriter');
      }
    }
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) { type(); io.unobserve(entry.target); }
        });
      }, { threshold: 0.4 });
      io.observe(el);
    } else { type(); }
  }

  // ── 5. 3D Tilt en tarjetas (solo desktop hover) ──────────────────
  function initTilt() {
    if (reduceMotion || !window.matchMedia('(hover: hover)').matches) return;
    var cards = document.querySelectorAll('.tilt-card');
    cards.forEach(function (card) {
      if (card.dataset.tiltReady) return;
      card.dataset.tiltReady = '1';
      var inner = card.querySelector('.tilt-inner') || card;
      var raf = null;
      function onMove(e) {
        if (raf) return;
        raf = requestAnimationFrame(function () {
          var r = card.getBoundingClientRect();
          var x = (e.clientX - r.left) / r.width - 0.5;
          var y = (e.clientY - r.top) / r.height - 0.5;
          inner.style.transform =
            'perspective(800px) rotateY(' + (x * 8).toFixed(2) + 'deg) rotateX(' + (-y * 8).toFixed(2) + 'deg) translateY(-3px)';
          raf = null;
        });
      }
      function onLeave() {
        inner.style.transform = '';
      }
      card.addEventListener('mousemove', onMove);
      card.addEventListener('mouseleave', onLeave);
    });
  }

  // ── 6. Parallax sutil en elementos decorativos del hero ────────────
  function initParallax() {
    if (reduceMotion) return;
    var els = document.querySelectorAll('[data-parallax]');
    if (!els.length) return;
    var ticking = false;
    function update() {
      var y = window.scrollY;
      els.forEach(function (el) {
        var speed = parseFloat(el.dataset.parallax) || 0.1;
        el.style.transform = 'translateY(' + (y * speed).toFixed(1) + 'px)';
      });
      ticking = false;
    }
    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; requestAnimationFrame(update); }
    }, { passive: true });
    update();
  }

  // ── 7. Transición direccional entre clases (Anterior / Siguiente) ──
  function initDirectionalNav() {
    if (window.__ecoudeaDirBound) return;
    window.__ecoudeaDirBound = true;
    document.addEventListener('click', function (e) {
      var a = e.target && e.target.closest ? e.target.closest('a[data-nav-dir]') : null;
      if (a) {
        document.documentElement.dataset.navDir = a.dataset.navDir;
      } else if (e.target && e.target.closest && e.target.closest('a')) {
        delete document.documentElement.dataset.navDir;
      }
    });
    document.addEventListener('astro:page-load', function () {
      setTimeout(function () { delete document.documentElement.dataset.navDir; }, 350);
    });
  }

  // ── 8. Toast global liviano (ecoudea:toast) ────────────────────────
  function initToast() {
    if (window.__ecoudeaToastBound) return;
    window.__ecoudeaToastBound = true;
    var timer = null;
    window.addEventListener('ecoudea:toast', function (e) {
      var msg = e && e.detail && e.detail.message;
      if (!msg) return;
      var el = document.getElementById('ecoudea-toast');
      if (!el) {
        el = document.createElement('div');
        el.id = 'ecoudea-toast';
        el.className = 'ecoudea-toast';
        el.setAttribute('role', 'status');
        el.setAttribute('aria-live', 'polite');
        document.body.appendChild(el);
      }
      el.textContent = msg;
      el.classList.add('is-visible');
      clearTimeout(timer);
      timer = setTimeout(function () {
        el.classList.remove('is-visible');
      }, 2400);
    });
  }

  // ── Init ────────────────────────────────────────────────────────────
  function runAll() {
    initScrollProgress();
    initReveals();
    initCounters();
    initTypewriter(document.querySelector('[data-typewriter]'));
    initTilt();
    initParallax();
    initDirectionalNav();
    initToast();
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', runAll);
  } else {
    runAll();
  }
  document.addEventListener('astro:page-load', runAll);
})();
