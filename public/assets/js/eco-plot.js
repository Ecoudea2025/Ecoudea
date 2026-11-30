/**
 * Ecoudea Interactive Plot Engine (<eco-plot>)
 * Motor SVG reactivo para modelos económicos y estadísticos multi-curva.
 * - Resolución exacta de equilibrios simultáneos (tangencias e intersecciones).
 * - Sistema anti-solapamiento dinámico para etiquetas con halo del tema activo.
 * - Animación interpolada suave para choques / escenarios (respeta reduced-motion).
 */
(function () {
  'use strict';

  const SVG_NS = 'http://www.w3.org/2000/svg';
  const REDUCE_MOTION = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function el(tag, attrs, text) {
    const node = document.createElementNS(SVG_NS, tag);
    if (attrs) {
      for (const [k, v] of Object.entries(attrs)) {
        node.setAttribute(k, String(v));
      }
    }
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function erf(x) {
    const sign = x >= 0 ? 1 : -1;
    const ax = Math.abs(x);
    const t = 1.0 / (1.0 + 0.3275911 * ax);
    const y = 1.0 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-ax * ax);
    return sign * y;
  }

  function normPdf(x, mu, sd) {
    return (1 / (sd * Math.sqrt(2 * Math.PI))) * Math.exp(-0.5 * ((x - mu) / sd) ** 2);
  }

  function normCdf(x, mu, sd) {
    return 0.5 * (1 + erf((x - mu) / (sd * Math.SQRT2)));
  }

  function normPpf(p) {
    const a = [-3.969683028665376e1, 2.209460984245205e2, -2.759285104469687e2, 1.38357751867269e2, -3.066479806614716e1, 2.506628277459239e0];
    const b = [-5.447609879822406e1, 1.615858368580409e2, -1.556989798598866e2, 6.680131188771972e1, -1.328068155288572e1];
    const c = [-7.784894002430293e-3, -3.223964580411365e-1, -2.400758277161838e0, -2.549732539343734e0, 4.374664141464968e0, 2.938163982698783e0];
    const d = [7.784695709041462e-3, 3.224671290700398e-1, 2.445134137142996e0, 3.754408661907416e0];
    const plow = 0.02425;
    if (p < plow) {
      const q = Math.sqrt(-2 * Math.log(p));
      return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1);
    }
    if (p > 1 - plow) {
      const q = Math.sqrt(-2 * Math.log(1 - p));
      return -(((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1);
    }
    const q = p - 0.5;
    const r = q * q;
    return ((((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * q) / (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1);
  }

  /**
   * Resuelve colisiones 2D entre cajas de etiquetas y mantiene todas dentro del área segura.
   */
  function resolveLabelCollisions(items, bounds) {
    const boxes = items.map((it) => {
      const w = Math.max(24, it.text.length * 7.2 + 8);
      const h = 16;
      let x = it.px;
      if (it.anchor === 'middle') x -= w / 2;
      else if (it.anchor === 'end') x -= w;
      return { it, x, y: it.py - h / 2, w, h };
    });

    for (let iter = 0; iter < 14; iter++) {
      for (let i = 0; i < boxes.length; i++) {
        for (let j = i + 1; j < boxes.length; j++) {
          const a = boxes[i];
          const b = boxes[j];
          const ox = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x);
          const oy = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y);
          if (ox > 0 && oy > 0) {
            if (oy <= ox) {
              const push = (oy + 3) / 2;
              if (a.y <= b.y) { a.y -= push; b.y += push; }
              else { a.y += push; b.y -= push; }
            } else {
              const push = (ox + 4) / 2;
              if (a.x <= b.x) { a.x -= push; b.x += push; }
              else { a.x += push; b.x -= push; }
            }
          }
        }
        // Clamp dentro del area visible
        const b = boxes[i];
        if (b.x < bounds.left + 4) b.x = bounds.left + 4;
        if (b.x + b.w > bounds.right - 4) b.x = bounds.right - b.w - 4;
        if (b.y < bounds.top + 4) b.y = bounds.top + 4;
        if (b.y + b.h > bounds.bottom - 4) b.y = bounds.bottom - b.h - 4;
      }
    }

    return boxes.map((b) => {
      let tx = b.x;
      if (b.it.anchor === 'middle') tx = b.x + b.w / 2;
      else if (b.it.anchor === 'end') tx = b.x + b.w;
      return { ...b.it, px: tx, py: b.y + b.h / 2 };
    });
  }

  /**
   * Registro de Modelos Macroeconómicos y Estadísticos
   */
  const MODELS = {
    'fisher-intertemporal': {
      title: 'Equilibrio Intertemporal de Fisher (Consumo y Ahorro)',
      caption: 'Mueve la tasa real r o la dotación (Y₁, Y₂) para observar cómo pivota la restricción y se reoptimiza la tangencia (RMS = 1+r).',
      domain: { xmin: 0, xmax: 14, ymin: 0, ymax: 14, xlabel: 'Consumo presente (C₁)', ylabel: 'Consumo futuro (C₂)' },
      defaults: { r: 0.15, y1: 6.0, y2: 4.5, beta: 0.90 },
      sliders: [
        { key: 'r', label: 'Tasa interés real (r)', min: -0.05, max: 0.50, step: 0.01, fmt: (v) => (v * 100).toFixed(0) + '%' },
        { key: 'y1', label: 'Ingreso presente (Y₁)', min: 2.0, max: 8.5, step: 0.1, fmt: (v) => v.toFixed(1) },
        { key: 'y2', label: 'Ingreso futuro (Y₂)', min: 2.0, max: 8.5, step: 0.1, fmt: (v) => v.toFixed(1) },
        { key: 'beta', label: 'Paciencia (β)', min: 0.55, max: 0.99, step: 0.01, fmt: (v) => v.toFixed(2) },
      ],
      scenarios: [
        { label: 'Equilibrio Base', params: { r: 0.15, y1: 6.0, y2: 4.5, beta: 0.90 } },
        { label: 'Alza de tasa (+r)', params: { r: 0.40, y1: 6.0, y2: 4.5, beta: 0.90 } },
        { label: 'Choque ingreso futuro', params: { r: 0.15, y1: 3.5, y2: 8.0, beta: 0.90 } },
      ],
      solve(p) {
        const R = 1 + p.r;
        const W0 = p.y1 + p.y2 / R;
        const c1 = W0 / (1 + p.beta);
        const c2 = p.beta * R * c1;
        const saving = p.y1 - c1;
        const uStar = Math.log(c1) + p.beta * Math.log(c2);
        return { R, W0, c1, c2, saving, uStar };
      },
      render(ctx, p, baseP) {
        const s = this.solve(p);
        const sb = this.solve(baseP);

        // Recta presupuestaria base (fantasma)
        ctx.curve((x) => sb.R * (sb.W0 - x), 0.05, sb.W0, { color: 'var(--color-text-muted)', dashed: true, width: 1.4, opacity: 0.45 });

        // Mapa de 3 curvas de indiferencia simultaneas: U* - d, U*, U* + d
        const levels = [
          { u: s.uStar - 0.35, width: 1.5, opacity: 0.45 },
          { u: s.uStar, width: 2.6, opacity: 1.0, lbl: 'U*' },
          { u: s.uStar + 0.35, width: 1.5, opacity: 0.45 },
        ];
        levels.forEach((lv) => {
          const fn = (x) => Math.exp((lv.u - Math.log(x)) / p.beta);
          ctx.curve(fn, 0.25, 13.8, { color: 'var(--area-macro)', width: lv.width, opacity: lv.opacity });
          if (lv.lbl) {
            const lx = Math.min(12.6, s.c1 * 1.65);
            const ly = fn(lx);
            if (ly > 0.6 && ly < 13.4) ctx.label(lx, ly, 'U*', 'var(--area-macro)', 'start');
          }
        });

        // Recta presupuestaria actual
        ctx.curve((x) => s.R * (s.W0 - x), 0, s.W0, { color: 'var(--area-estadistica)', width: 2.6 });
        ctx.label(Math.min(13.2, s.W0 * 0.85), Math.max(0.8, s.R * s.W0 * 0.15), 'RP', 'var(--area-estadistica)', 'start');

        // Proyecciones y puntos
        ctx.project(p.y1, p.y2, 'Y₁', 'Y₂', 'var(--area-micro)');
        ctx.project(s.c1, s.c2, 'C₁*', 'C₂*', 'var(--color-accent-ink)');

        ctx.point(p.y1, p.y2, 'var(--area-micro)', 5.5);
        ctx.label(p.y1 + 0.25, p.y2 + 0.35, 'W (Dotación)', 'var(--area-micro)', 'start');

        ctx.point(s.c1, s.c2, 'var(--color-accent-ink)', 6.5);
        ctx.label(s.c1 + 0.25, s.c2 + 0.45, 'E* (Óptimo)', 'var(--color-accent-ink)', 'start');

        const regimen = Math.abs(s.saving) < 0.08 ? 'Autarquía' : (s.saving > 0 ? 'Ahorrador' : 'Prestatario');
        return [
          { k: 'C₁* óptimo', v: s.c1.toFixed(2) },
          { k: 'C₂* óptimo', v: s.c2.toFixed(2) },
          { k: 'Ahorro (Y₁ - C₁*)', v: (s.saving >= 0 ? '+' : '') + s.saving.toFixed(2) },
          { k: 'Régimen', v: regimen },
        ];
      },
    },

    'is-lm': {
      title: 'Equilibrio Macroeconómico Simultáneo (IS - LM)',
      caption: 'Ambas curvas reaccionan simultáneamente ante política fiscal (G, T) o monetaria (M/P), mostrando el efecto desplazamiento (crowding-out).',
      domain: { xmin: 20, xmax: 160, ymin: 0, ymax: 18, xlabel: 'Producto / Ingreso (Y)', ylabel: 'Tasa de interés (r %)' },
      defaults: { G: 20, T: 15, MP: 40, b: 3.0 },
      sliders: [
        { key: 'G', label: 'Gasto público (G)', min: 10, max: 45, step: 0.5, fmt: (v) => v.toFixed(1) },
        { key: 'T', label: 'Impuestos (T)', min: 5, max: 35, step: 0.5, fmt: (v) => v.toFixed(1) },
        { key: 'MP', label: 'Oferta monetaria (M/P)', min: 20, max: 70, step: 0.5, fmt: (v) => v.toFixed(1) },
        { key: 'b', label: 'Sensibilidad inv. (b)', min: 1.5, max: 5.0, step: 0.1, fmt: (v) => v.toFixed(1) },
      ],
      scenarios: [
        { label: 'Equilibrio Base', params: { G: 20, T: 15, MP: 40, b: 3.0 } },
        { label: 'Expansión Fiscal (+G)', params: { G: 34, T: 15, MP: 40, b: 3.0 } },
        { label: 'Expansión Monetaria (+M/P)', params: { G: 20, T: 15, MP: 58, b: 3.0 } },
        { label: 'Mix Fiscal + Monetario', params: { G: 32, T: 15, MP: 56, b: 3.0 } },
      ],
      solve(p) {
        const c = 0.7, A0 = 20, k = 0.5, h = 2.5;
        const A = A0 + p.G - c * p.T;
        const denom = h * (1 - c) + p.b * k;
        const Y = (h * A + p.b * p.MP) / denom;
        const r = (k * A - (1 - c) * p.MP) / denom;
        const rIS = (y) => (A - (1 - c) * y) / p.b;
        const rLM = (y) => (k * y - p.MP) / h;
        return { Y, r, rIS, rLM, A };
      },
      render(ctx, p, baseP) {
        const s = this.solve(p);
        const sb = this.solve(baseP);

        // Curvas base fantasma
        ctx.curve(sb.rIS, 22, 158, { color: 'var(--area-micro)', dashed: true, width: 1.3, opacity: 0.35 });
        ctx.curve(sb.rLM, 22, 158, { color: 'var(--area-macro)', dashed: true, width: 1.3, opacity: 0.35 });
        ctx.point(sb.Y, sb.r, 'var(--color-text-muted)', 4.5);

        // Curvas actuales simultaneas
        ctx.curve(s.rIS, 22, 158, { color: 'var(--area-micro)', width: 2.7 });
        ctx.curve(s.rLM, 22, 158, { color: 'var(--area-macro)', width: 2.7 });

        const yIso = Math.min(152, Math.max(30, s.Y + 32));
        ctx.label(yIso, Math.max(1.2, Math.min(16.5, s.rIS(yIso))), 'IS', 'var(--area-micro)', 'start');
        ctx.label(yIso, Math.max(1.2, Math.min(16.5, s.rLM(yIso))), 'LM', 'var(--area-macro)', 'start');

        // Equilibrio actual con proyecciones
        ctx.project(s.Y, s.r, 'Y*', 'r*', 'var(--color-accent-ink)');
        ctx.point(s.Y, s.r, 'var(--color-accent-ink)', 6.5);
        ctx.label(s.Y, s.r + 1.1, 'E*', 'var(--color-accent-ink)', 'middle');

        const dY = s.Y - sb.Y;
        const dr = s.r - sb.r;
        const crowding = -p.b * dr;
        return [
          { k: 'Producto (Y*)', v: s.Y.toFixed(1) },
          { k: 'Tasa real (r*)', v: s.r.toFixed(2) + '%' },
          { k: 'Cambio ΔY', v: (dY >= 0 ? '+' : '') + dY.toFixed(1) },
          { k: 'Crowding-Out (ΔI)', v: (crowding >= 0 ? '+' : '') + crowding.toFixed(2) },
        ];
      },
    },

    'hipotesis-potencia': {
      title: 'Dinámica de Errores α, β y Potencia Estadística',
      caption: 'Explora la compensación entre Error Tipo I (α) y Error Tipo II (β), y observa cómo el tamaño muestral n estrecha ambas distribuciones.',
      domain: { xmin: -1.0, xmax: 1.8, ymin: 0, ymax: 3.4, xlabel: 'Estimador muestral', ylabel: 'Densidad' },
      defaults: { alpha: 0.05, n: 45, delta: 0.55 },
      sliders: [
        { key: 'alpha', label: 'Significancia (α)', min: 0.005, max: 0.20, step: 0.005, fmt: (v) => (v * 100).toFixed(1) + '%' },
        { key: 'n', label: 'Tamaño muestra (n)', min: 15, max: 160, step: 1, fmt: (v) => String(Math.round(v)) },
        { key: 'delta', label: 'Efecto real (δ)', min: 0.15, max: 1.0, step: 0.01, fmt: (v) => v.toFixed(2) },
      ],
      scenarios: [
        { label: 'Estándar (α=5%)', params: { alpha: 0.05, n: 45, delta: 0.55 } },
        { label: 'Estricto (α=1%)', params: { alpha: 0.01, n: 45, delta: 0.55 } },
        { label: 'Muestra grande (n=140)', params: { alpha: 0.01, n: 140, delta: 0.55 } },
      ],
      render(ctx, p) {
        const se = 1 / Math.sqrt(p.n);
        const kc = normPpf(1 - p.alpha) * se;
        const beta = normCdf(kc, p.delta, se);
        const power = 1 - beta;

        const y0 = (x) => normPdf(x, 0, se);
        const y1 = (x) => normPdf(x, p.delta, se);

        // Areas sombreadas dinamicas
        ctx.shade(y1, -0.95, kc, 'var(--area-micro)', 0.22);
        ctx.shade(y0, kc, 1.75, 'var(--area-matematicas)', 0.28);
        ctx.shade(y1, kc, 1.75, 'var(--area-estadistica)', 0.20);

        // Curvas H0 y H1
        ctx.curve(y0, -0.95, 1.75, { color: 'var(--area-macro)', width: 2.5 });
        ctx.curve(y1, -0.95, 1.75, { color: 'var(--area-estadistica)', width: 2.5 });

        // Umbral critico kc
        ctx.vline(kc, 0, Math.min(3.1, Math.max(y0(0), y1(p.delta)) * 0.9), 'var(--area-matematicas)');

        ctx.label(0, Math.min(3.15, y0(0) + 0.22), 'H₀', 'var(--area-macro)', 'middle');
        ctx.label(p.delta, Math.min(3.15, y1(p.delta) + 0.22), 'H₁', 'var(--area-estadistica)', 'middle');
        ctx.label(kc, 0.25, 'k_c', 'var(--area-matematicas)', 'middle');

        return [
          { k: 'Error Tipo I (α)', v: (p.alpha * 100).toFixed(1) + '%' },
          { k: 'Error Tipo II (β)', v: (beta * 100).toFixed(1) + '%' },
          { k: 'Potencia (1 - β)', v: (power * 100).toFixed(1) + '%' },
          { k: 'Punto Crítico k_c', v: kc.toFixed(3) },
        ];
      },
    },
  };

  class EcoPlotElement extends HTMLElement {
    connectedCallback() {
      if (this._initialized) return;
      this._initialized = true;

      const modelId = this.getAttribute('model') || 'fisher-intertemporal';
      const spec = MODELS[modelId];
      if (!spec) {
        this.innerHTML = `<p style="padding:1rem;color:var(--area-matematicas)">Modelo "${modelId}" no encontrado en EcoPlot.</p>`;
        return;
      }

      this.spec = spec;
      this.params = { ...spec.defaults };
      this.baseParams = { ...spec.defaults };
      this._animRaf = null;

      this.buildDOM();
      this.draw();
    }

    buildDOM() {
      const title = this.getAttribute('title') || this.spec.title;
      const caption = this.getAttribute('caption') || this.spec.caption;

      this.innerHTML = '';

      // Header
      const header = document.createElement('div');
      header.className = 'ep-header';
      const h = document.createElement('h4');
      h.className = 'ep-title';
      h.textContent = title;
      header.appendChild(h);

      if (this.spec.scenarios && this.spec.scenarios.length) {
        const scWrap = document.createElement('div');
        scWrap.className = 'ep-scenarios';
        this.spec.scenarios.forEach((sc, idx) => {
          const btn = document.createElement('button');
          btn.type = 'button';
          btn.className = 'ep-btn' + (idx === 0 ? ' is-active' : '');
          btn.textContent = sc.label;
          btn.addEventListener('click', () => {
            scWrap.querySelectorAll('.ep-btn').forEach((b) => b.classList.remove('is-active'));
            btn.classList.add('is-active');
            this.animateTo(sc.params);
          });
          scWrap.appendChild(btn);
        });
        header.appendChild(scWrap);
      }
      this.appendChild(header);

      // Body (SVG + Sliders)
      const body = document.createElement('div');
      body.className = 'ep-body';

      const canvasWrap = document.createElement('div');
      canvasWrap.className = 'ep-canvas-wrap';
      this.svg = el('svg', { class: 'ep-svg', viewBox: '0 0 680 410', role: 'img', 'aria-label': title });
      canvasWrap.appendChild(this.svg);
      body.appendChild(canvasWrap);

      const controls = document.createElement('div');
      controls.className = 'ep-controls';
      this._sliderInputs = {};
      this._sliderVals = {};

      this.spec.sliders.forEach((sl) => {
        const grp = document.createElement('div');
        grp.className = 'ep-slider-group';

        const top = document.createElement('div');
        top.className = 'ep-slider-top';
        const lbl = document.createElement('label');
        lbl.className = 'ep-slider-label';
        lbl.textContent = sl.label;
        const valEl = document.createElement('span');
        valEl.className = 'ep-slider-val';
        valEl.textContent = sl.fmt(this.params[sl.key]);
        top.appendChild(lbl);
        top.appendChild(valEl);

        const inp = document.createElement('input');
        inp.type = 'range';
        inp.className = 'ep-range';
        inp.min = String(sl.min);
        inp.max = String(sl.max);
        inp.step = String(sl.step);
        inp.value = String(this.params[sl.key]);
        inp.setAttribute('aria-label', sl.label);
        lbl.addEventListener('click', () => inp.focus());

        inp.addEventListener('input', () => {
          if (this._animRaf) cancelAnimationFrame(this._animRaf);
          this.params[sl.key] = parseFloat(inp.value);
          valEl.textContent = sl.fmt(this.params[sl.key]);
          this.querySelectorAll('.ep-btn').forEach((b) => b.classList.remove('is-active'));
          this.draw();
        });

        this._sliderInputs[sl.key] = inp;
        this._sliderVals[sl.key] = valEl;

        grp.appendChild(top);
        grp.appendChild(inp);
        controls.appendChild(grp);
      });

      body.appendChild(controls);
      this.appendChild(body);

      this.readoutsEl = document.createElement('div');
      this.readoutsEl.className = 'ep-readouts';
      this.appendChild(this.readoutsEl);

      if (caption) {
        const cap = document.createElement('div');
        cap.className = 'ep-caption';
        cap.textContent = caption;
        this.appendChild(cap);
      }
    }

    animateTo(targetParams) {
      if (this._animRaf) cancelAnimationFrame(this._animRaf);
      const start = { ...this.params };
      if (REDUCE_MOTION) {
        this.params = { ...targetParams };
        this.syncSliders();
        this.draw();
        return;
      }
      const dur = 420;
      const t0 = performance.now();
      const step = (now) => {
        const raw = Math.min(1, (now - t0) / dur);
        const ease = 1 - Math.pow(1 - raw, 3);
        for (const k of Object.keys(targetParams)) {
          this.params[k] = start[k] + (targetParams[k] - start[k]) * ease;
        }
        this.syncSliders();
        this.draw();
        if (raw < 1) this._animRaf = requestAnimationFrame(step);
      };
      this._animRaf = requestAnimationFrame(step);
    }

    syncSliders() {
      this.spec.sliders.forEach((sl) => {
        const v = this.params[sl.key];
        if (this._sliderInputs[sl.key]) this._sliderInputs[sl.key].value = String(v);
        if (this._sliderVals[sl.key]) this._sliderVals[sl.key].textContent = sl.fmt(v);
      });
    }

    draw() {
      const W = 680, H = 410;
      const pad = { left: 62, right: 24, top: 24, bottom: 48 };
      const pw = W - pad.left - pad.right;
      const ph = H - pad.top - pad.bottom;
      const dom = this.spec.domain;

      const toX = (x) => pad.left + ((x - dom.xmin) / (dom.xmax - dom.xmin)) * pw;
      const toY = (y) => pad.top + ph - ((y - dom.ymin) / (dom.ymax - dom.ymin)) * ph;

      this.svg.innerHTML = '';

      // Clip path para que ninguna curva salga del area de trazado
      const clipId = 'ep-clip-' + Math.random().toString(36).slice(2, 8);
      const defs = el('defs');
      const cp = el('clipPath', { id: clipId });
      cp.appendChild(el('rect', { x: pad.left, y: pad.top, width: pw, height: ph }));
      defs.appendChild(cp);
      this.svg.appendChild(defs);

      const gGrid = el('g');
      const gFills = el('g', { 'clip-path': `url(#${clipId})` });
      const gGuides = el('g', { 'clip-path': `url(#${clipId})` });
      const gCurves = el('g', { 'clip-path': `url(#${clipId})` });
      const gPoints = el('g');
      const gAxes = el('g');
      const gLabels = el('g');

      // Cuadricula sutil
      for (let i = 1; i <= 4; i++) {
        const gx = pad.left + (pw * i) / 5;
        const gy = pad.top + (ph * i) / 5;
        gGrid.appendChild(el('line', { x1: gx, y1: pad.top, x2: gx, y2: pad.top + ph, stroke: 'var(--color-border-subtle)', 'stroke-dasharray': '3 4', opacity: 0.55 }));
        gGrid.appendChild(el('line', { x1: pad.left, y1: gy, x2: pad.left + pw, y2: gy, stroke: 'var(--color-border-subtle)', 'stroke-dasharray': '3 4', opacity: 0.55 }));
      }

      // Ejes
      gAxes.appendChild(el('line', { x1: pad.left, y1: pad.top + ph, x2: pad.left + pw, y2: pad.top + ph, stroke: 'var(--color-text-muted)', 'stroke-width': 1.5 }));
      gAxes.appendChild(el('line', { x1: pad.left, y1: pad.top, x2: pad.left, y2: pad.top + ph, stroke: 'var(--color-text-muted)', 'stroke-width': 1.5 }));
      gAxes.appendChild(el('text', { x: pad.left + pw / 2, y: H - 10, 'text-anchor': 'middle', fill: 'var(--color-text)', 'font-size': 12.5, 'font-weight': 700 }, dom.xlabel));
      gAxes.appendChild(el('text', { x: 16, y: pad.top + ph / 2, 'text-anchor': 'middle', fill: 'var(--color-text)', 'font-size': 12.5, 'font-weight': 700, transform: `rotate(-90 16 ${pad.top + ph / 2})` }, dom.ylabel));

      const labelQueue = [];

      const ctx = {
        curve(fn, x0, x1, opts = {}) {
          const steps = opts.steps || 140;
          let d = '';
          let penUp = true;
          for (let i = 0; i <= steps; i++) {
            const x = x0 + ((x1 - x0) * i) / steps;
            const y = fn(x);
            if (!Number.isFinite(y) || y < dom.ymin - 2 || y > dom.ymax + 2) {
              penUp = true;
              continue;
            }
            const px = toX(x).toFixed(2);
            const py = toY(y).toFixed(2);
            d += (penUp ? 'M' : 'L') + px + ' ' + py + ' ';
            penUp = false;
          }
          if (!d) return;
          const pAttrs = {
            d,
            fill: 'none',
            stroke: opts.color || 'var(--area-macro)',
            'stroke-width': opts.width || 2.4,
            'stroke-linecap': 'round',
            opacity: opts.opacity ?? 1,
          };
          if (opts.dashed) pAttrs['stroke-dasharray'] = '5 4';
          gCurves.appendChild(el('path', pAttrs));
        },
        shade(fn, x0, x1, color, opacity = 0.2) {
          const steps = 90;
          const pts = [];
          for (let i = 0; i <= steps; i++) {
            const x = x0 + ((x1 - x0) * i) / steps;
            const y = Math.max(dom.ymin, Math.min(dom.ymax, fn(x)));
            pts.push(`${toX(x).toFixed(2)},${toY(y).toFixed(2)}`);
          }
          const d = `M${toX(x0).toFixed(2)},${toY(dom.ymin).toFixed(2)} L` + pts.join(' L') + ` L${toX(x1).toFixed(2)},${toY(dom.ymin).toFixed(2)} Z`;
          gFills.appendChild(el('path', { d, fill: color, opacity }));
        },
        vline(x, y0, y1, color) {
          gGuides.appendChild(el('line', {
            x1: toX(x), y1: toY(y0), x2: toX(x), y2: toY(y1),
            stroke: color, 'stroke-width': 1.8, 'stroke-dasharray': '5 4',
          }));
        },
        project(x, y, lx, ly, color) {
          const px = toX(x), py = toY(y);
          gGuides.appendChild(el('line', { x1: px, y1: py, x2: px, y2: pad.top + ph, stroke: color, 'stroke-width': 1.2, 'stroke-dasharray': '3 3', opacity: 0.75 }));
          gGuides.appendChild(el('line', { x1: pad.left, y1: py, x2: px, y2: py, stroke: color, 'stroke-width': 1.2, 'stroke-dasharray': '3 3', opacity: 0.75 }));
          if (lx) gAxes.appendChild(el('text', { x: px, y: pad.top + ph + 15, 'text-anchor': 'middle', fill: color, 'font-size': 11, 'font-weight': 700, class: 'ep-label-halo' }, lx));
          if (ly) gAxes.appendChild(el('text', { x: pad.left - 8, y: py + 4, 'text-anchor': 'end', fill: color, 'font-size': 11, 'font-weight': 700, class: 'ep-label-halo' }, ly));
        },
        point(x, y, color, r = 6) {
          gPoints.appendChild(el('circle', {
            cx: toX(x), cy: toY(y), r,
            fill: color, stroke: 'var(--color-surface)', 'stroke-width': 2,
          }));
        },
        label(x, y, text, color, anchor = 'start') {
          labelQueue.push({ px: toX(x), py: toY(y), text, color, anchor });
        },
      };

      const readouts = this.spec.render(ctx, this.params, this.baseParams) || [];

      const placed = resolveLabelCollisions(labelQueue, {
        left: pad.left,
        right: pad.left + pw,
        top: pad.top,
        bottom: pad.top + ph,
      });

      placed.forEach((lb) => {
        gLabels.appendChild(el('text', {
          x: lb.px.toFixed(1),
          y: lb.py.toFixed(1),
          'text-anchor': lb.anchor,
          'dominant-baseline': 'middle',
          fill: lb.color,
          'font-size': 12,
          'font-weight': 700,
          class: 'ep-label-halo',
        }, lb.text));
      });

      this.svg.appendChild(gGrid);
      this.svg.appendChild(gFills);
      this.svg.appendChild(gGuides);
      this.svg.appendChild(gCurves);
      this.svg.appendChild(gAxes);
      this.svg.appendChild(gPoints);
      this.svg.appendChild(gLabels);

      this.readoutsEl.innerHTML = '';
      readouts.forEach((ro) => {
        const box = document.createElement('div');
        box.className = 'ep-stat';
        const k = document.createElement('div');
        k.className = 'ep-stat-k';
        k.textContent = ro.k;
        const v = document.createElement('div');
        v.className = 'ep-stat-v';
        v.textContent = ro.v;
        box.appendChild(k);
        box.appendChild(v);
        this.readoutsEl.appendChild(box);
      });
    }
  }

  if (!customElements.get('eco-plot')) {
    customElements.define('eco-plot', EcoPlotElement);
  }
})();
