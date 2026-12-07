/**
 * Ecoudea Eco-Lab (<eco-lab>)
 * Laboratorio gráfico multi-panel sincronizado para Macroeconomía y Estadística.
 * - Layouts: '3' (3 en fila), 'L' (ejes acoplados Williamson), 'overview' (2x3 todos los óptimos).
 * - Sliders superiores en rejilla + presets + botón Reiniciar + fantasma inicial.
 * - Modal Pro (<dialog>) con pantalla completa, zoom/paneo por panel, alto contraste y exportar SVG.
 */
(function () {
  'use strict';

  const SVG_NS = 'http://www.w3.org/2000/svg';
  const VB_W = 540;
  const VB_H = 380;
  const PAD = { left: 56, right: 24, top: 26, bottom: 44 };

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

  function h(tag, cls, text) {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function niceTicks(min, max, count = 5) {
    const span = max - min;
    if (span <= 0) return [min];
    const rough = span / count;
    const pow = Math.pow(10, Math.floor(Math.log10(rough)));
    const frac = rough / pow;
    const step = frac < 1.5 ? pow : frac < 3.5 ? 2 * pow : frac < 7.5 ? 5 * pow : 10 * pow;
    const start = Math.ceil(min / step) * step;
    const ticks = [];
    for (let v = start; v <= max + step * 1e-6; v += step) {
      ticks.push(Number(v.toFixed(6)));
    }
    return ticks;
  }

  function renderPanelSVG(panel, opts = {}) {
    const { domain, curves = [], guides = [], points = [], labels = [] } = panel;
    const { xmin, xmax, ymin, ymax, xlabel, ylabel, xfmt, yfmt } = domain;

    const plotW = VB_W - PAD.left - PAD.right;
    const plotH = VB_H - PAD.top - PAD.bottom;
    const px = (x) => PAD.left + ((x - xmin) / (xmax - xmin)) * plotW;
    const py = (y) => PAD.top + plotH - ((y - ymin) / (ymax - ymin)) * plotH;

    const svg = el('svg', {
      class: 'ep-svg',
      viewBox: `0 0 ${VB_W} ${VB_H}`,
      role: 'img',
      'aria-label': panel.title || xlabel || 'Gráfica interactiva',
    });

    const gGrid = el('g', { class: 'ep-grid' });
    const gAxes = el('g', { class: 'ep-axes' });
    const gCurves = el('g', { class: 'ep-curves' });
    const gGuides = el('g', { class: 'ep-guides' });
    const gPoints = el('g', { class: 'ep-points' });
    const gLabels = el('g', { class: 'ep-labels' });

    // Ticks & Grid
    const xticks = niceTicks(xmin, xmax, 5);
    const yticks = niceTicks(ymin, ymax, 5);
    for (const xv of xticks) {
      const X = px(xv);
      gGrid.appendChild(el('line', {
        x1: X, y1: PAD.top, x2: X, y2: VB_H - PAD.bottom,
        stroke: 'var(--color-border-subtle)', 'stroke-width': 1, 'stroke-dasharray': '3 3', opacity: 0.7,
      }));
      const txt = xfmt ? xfmt(xv) : (Math.abs(xv) < 1e-6 ? '0' : Number(xv.toFixed(2)));
      gAxes.appendChild(el('text', {
        x: X, y: VB_H - PAD.bottom + 16, 'text-anchor': 'middle',
        fill: 'var(--color-text-muted)', 'font-size': 11, 'font-weight': 500,
      }, String(txt)));
    }
    for (const yv of yticks) {
      const Y = py(yv);
      gGrid.appendChild(el('line', {
        x1: PAD.left, y1: Y, x2: VB_W - PAD.right, y2: Y,
        stroke: 'var(--color-border-subtle)', 'stroke-width': 1, 'stroke-dasharray': '3 3', opacity: 0.7,
      }));
      const txt = yfmt ? yfmt(yv) : (Math.abs(yv) < 1e-6 ? '0' : Number(yv.toFixed(2)));
      gAxes.appendChild(el('text', {
        x: PAD.left - 8, y: Y + 4, 'text-anchor': 'end',
        fill: 'var(--color-text-muted)', 'font-size': 11, 'font-weight': 500,
      }, String(txt)));
    }

    // Ejes principales con alto contraste
    gAxes.appendChild(el('line', {
      x1: PAD.left, y1: PAD.top, x2: PAD.left, y2: VB_H - PAD.bottom,
      stroke: 'var(--color-text-muted)', 'stroke-width': 1.7,
    }));
    gAxes.appendChild(el('line', {
      x1: PAD.left, y1: VB_H - PAD.bottom, x2: VB_W - PAD.right, y2: VB_H - PAD.bottom,
      stroke: 'var(--color-text-muted)', 'stroke-width': 1.7,
    }));
    if (xlabel) {
      gAxes.appendChild(el('text', {
        x: PAD.left + plotW / 2, y: VB_H - 6, 'text-anchor': 'middle',
        fill: 'var(--color-text)', 'font-size': 12.5, 'font-weight': 700,
      }, xlabel));
    }
    if (ylabel) {
      gAxes.appendChild(el('text', {
        x: 16, y: PAD.top + plotH / 2, 'text-anchor': 'middle',
        fill: 'var(--color-text)', 'font-size': 12.5, 'font-weight': 700,
        transform: `rotate(-90 16 ${PAD.top + plotH / 2})`,
      }, ylabel));
    }

    // ClipPath del área de dibujo para recortar curvas limpiamente sin truncar
    const clipId = 'ep-clip-' + Math.random().toString(36).slice(2, 8);
    const defs = el('defs');
    const cp = el('clipPath', { id: clipId });
    cp.appendChild(el('rect', { x: PAD.left, y: PAD.top, width: plotW, height: plotH }));
    defs.appendChild(cp);
    svg.appendChild(defs);
    gCurves.setAttribute('clip-path', `url(#${clipId})`);
    gGuides.setAttribute('clip-path', `url(#${clipId})`);

    // Obstáculos para el colisionador
    const polyObstacles = [];
    const pointObstacles = [];
    const labelQueue = [];

    // Guías proyectadas
    for (const g of guides) {
      const attrs = {
        x1: px(g.x1), y1: py(g.y1), x2: px(g.x2), y2: py(g.y2),
        stroke: g.color, 'stroke-width': 1.6, 'stroke-dasharray': '5 4', opacity: 0.85,
      };
      if (g.linkVar) attrs['data-link-var'] = g.linkVar;
      gGuides.appendChild(el('line', attrs));
    }

    // Curvas
    for (const c of curves) {
      if (!c.pts || c.pts.length < 2) continue;
      const mapped = c.pts
        .filter(([x, y]) => Number.isFinite(x) && Number.isFinite(y))
        .map(([x, y]) => ({
          px: px(x),
          py: py(y),
          inBox: x >= xmin && x <= xmax && y >= ymin && y <= ymax,
        }));
      if (mapped.length < 2) continue;

      const d = mapped.map((p, i) => `${i === 0 ? 'M' : 'L'}${p.px.toFixed(1)},${p.py.toFixed(1)}`).join(' ') + (c.closed ? ' Z' : '');
      const pathAttrs = {
        d, fill: c.fill || 'none', 'fill-opacity': c.fillOpacity ?? 0.18, stroke: c.color,
        'stroke-width': c.width ?? 2.6,
        'stroke-linecap': 'round', 'stroke-linejoin': 'round',
        opacity: c.ghost ? 0.45 : 1,
      };
      if (c.dashed) pathAttrs['stroke-dasharray'] = '6 5';
      if (c.linkVar) pathAttrs['data-link-var'] = c.linkVar;
      gCurves.appendChild(el('path', pathAttrs));

      const visiblePts = mapped.filter((p) => p.inBox);
      if (!c.ghost && visiblePts.length >= 2) polyObstacles.push(visiblePts);

      if (c.label && visiblePts.length >= 1) {
        const idx = Math.max(0, Math.min(visiblePts.length - 1, Math.floor(visiblePts.length * 0.86)));
        const tip = visiblePts[idx];
        labelQueue.push({
          px: tip.px + 6, py: tip.py - 12,
          anchorX: tip.px, anchorY: tip.py,
          text: c.label, color: c.color, anchor: 'middle',
          fontSize: 12, priority: 5, leader: false,
        });
      }
    }

    // Puntos
    for (const pt of points) {
      const cx = px(pt.x);
      const cy = py(pt.y);
      if (cx < PAD.left - 4 || cx > VB_W - PAD.right + 4 || cy < PAD.top - 4 || cy > VB_H - PAD.bottom + 4) continue;
      const r = pt.r || 6;
      gPoints.appendChild(el('circle', {
        cx, cy, r, fill: pt.color,
        stroke: 'var(--color-surface)', 'stroke-width': 2.2,
        opacity: pt.ghost ? 0.55 : 1,
      }));
      pointObstacles.push({ px: cx, py: cy, r });
      if (pt.label) {
        labelQueue.push({
          px: cx + 12, py: cy - 14,
          anchorX: cx, anchorY: cy,
          text: pt.label, color: pt.ghost ? 'var(--color-text-muted)' : pt.color,
          anchor: 'start', fontSize: 12.5, priority: pt.priority || 8,
        });
      }
    }

    // Etiquetas explícitas del modelo
    for (const lb of labels) {
      const lx = px(lb.x);
      const ly = py(lb.y);
      labelQueue.push({
        px: lx, py: ly, anchorX: lx, anchorY: ly,
        text: lb.text, color: lb.color, anchor: lb.anchor || 'middle',
        fontSize: 11.5, priority: lb.priority || 7, allowCurveTouch: lb.allowCurveTouch,
      });
    }

    const bounds = {
      left: PAD.left + 4,
      right: VB_W - PAD.right - 4,
      top: PAD.top + 4,
      bottom: VB_H - PAD.bottom - 4,
    };

    const resolver = window.EcoLabLabels && window.EcoLabLabels.resolveLabelCollisions;
    const placed = resolver
      ? resolver(labelQueue, bounds, { points: pointObstacles, polylines: polyObstacles })
      : labelQueue;

    for (const lb of placed) {
      if (lb.hasLeader) {
        gLabels.appendChild(el('line', {
          x1: lb.anchorX, y1: lb.anchorY, x2: lb.px, y2: lb.py,
          stroke: lb.color, 'stroke-width': 1, 'stroke-dasharray': '2 2', opacity: 0.7,
        }));
      }
      gLabels.appendChild(el('text', {
        x: lb.px, y: lb.py + 4,
        'text-anchor': lb.anchor || 'middle',
        fill: lb.color,
        'font-size': lb.fontSize || 12,
        'font-weight': 700,
        class: 'ep-label-halo',
      }, lb.text));
    }

    svg.append(gGrid, gAxes, gGuides, gCurves, gPoints, gLabels);

    // Zoom/Pan en modal si opts.zoomState
    if (opts.zoom && opts.zoom !== 1) {
      const cx = VB_W / 2 + (opts.panX || 0);
      const cy = VB_H / 2 + (opts.panY || 0);
      const nw = VB_W / opts.zoom;
      const nh = VB_H / opts.zoom;
      svg.setAttribute('viewBox', `${cx - nw / 2} ${cy - nh / 2} ${nw} ${nh}`);
    }

    return svg;
  }

  class EcoLabElement extends HTMLElement {
    connectedCallback() {
      if (this._mounted) return;
      const modelId = this.getAttribute('model');
      if (!window.EcoLabModels) {
        this._waitForModels(modelId);
        return;
      }
      this._mountModel(modelId);
    }

    disconnectedCallback() {
      this._clearWait();
    }

    _clearWait() {
      if (this._waitTimer) {
        clearTimeout(this._waitTimer);
        this._waitTimer = null;
      }
      if (this._onModelsReady) {
        window.removeEventListener('eco-lab:models-ready', this._onModelsReady);
        this._onModelsReady = null;
      }
    }

    _waitForModels(modelId) {
      if (this._waiting) return;
      this._waiting = true;
      this.innerHTML = '<div class="p-4 rounded-xl border border-border-subtle bg-elevated/50 text-sm text-text-muted">Cargando modelo interactivo…</div>';

      const tryMount = () => {
        if (!this.isConnected || this._mounted) return true;
        if (!window.EcoLabModels) return false;
        this._waiting = false;
        this._clearWait();
        this._mountModel(modelId);
        return true;
      };

      this._onModelsReady = () => { tryMount(); };
      window.addEventListener('eco-lab:models-ready', this._onModelsReady);

      let attempts = 0;
      const poll = () => {
        if (tryMount()) return;
        attempts += 1;
        if (attempts < 40) {
          this._waitTimer = setTimeout(poll, 125);
        } else {
          this._waiting = false;
          this._clearWait();
          this.innerHTML =
            '<div class="p-4 rounded-xl border border-rose-500/40 bg-elevated/60 text-sm flex flex-wrap items-center justify-between gap-3">' +
              '<span>No se pudieron cargar los modelos del laboratorio (verifica tu conexión o descarga el sitio offline).</span>' +
              '<button type="button" data-eco-retry class="px-3 py-1.5 rounded-lg border border-border-subtle bg-surface text-xs font-medium hover:border-accent">Reintentar</button>' +
            '</div>';
          const retryBtn = this.querySelector('[data-eco-retry]');
          if (retryBtn) {
            retryBtn.addEventListener('click', () => {
              if (window.EcoLabModels) {
                this._mountModel(modelId);
              } else {
                const baseMeta = document.querySelector('meta[name="astro-base"]');
                const base = baseMeta ? baseMeta.content.replace(/\/$/, '') : '';
                const s = document.createElement('script');
                s.src = base + '/assets/js/eco-lab/models.js';
                s.onload = () => this._mountModel(modelId);
                document.head.appendChild(s);
              }
            });
          }
        }
      };
      this._waitTimer = setTimeout(poll, 50);
    }

    _mountModel(modelId) {
      if (this._mounted) return;
      this._clearWait();
      this._mounted = true;

      const models = window.EcoLabModels || {};
      const spec = models[modelId];
      if (!spec) {
        if (!this._retriedFreshModels && navigator.onLine) {
          this._retriedFreshModels = true;
          this._mounted = false;
          this.innerHTML = '<div class="p-4 rounded-xl border border-border-subtle bg-elevated/50 text-sm text-text-muted">Actualizando catálogo de modelos…</div>';
          const baseMeta = document.querySelector('meta[name="astro-base"]');
          const base = baseMeta ? baseMeta.content.replace(/\/$/, '') : '';
          const s = document.createElement('script');
          s.src = base + '/assets/js/eco-lab/models.js?v=' + Date.now();
          s.onload = () => { if (this.isConnected) this._mountModel(modelId); };
          s.onerror = () => {
            if (this.isConnected) {
              this._mounted = true;
              this.innerHTML = `<div class="p-4 rounded-xl border border-rose-500/40 text-sm">Modelo no encontrado: <code>${modelId}</code></div>`;
            }
          };
          document.head.appendChild(s);
          return;
        }
        this.innerHTML = `<div class="p-4 rounded-xl border border-rose-500/40 text-sm">Modelo no encontrado: <code>${modelId}</code></div>`;
        return;
      }

      this.spec = spec;
      this.params = { ...spec.defaults };
      this.baseState = spec.solve(spec.defaults);
      this.layout = this.getAttribute('layout') || spec.defaultLayout || '3';
      this.studioMode = this.getAttribute('studio') === 'true';
      this.highContrast = false;
      this.panelZoom = {};
      this._animRaf = null;

      this.renderShell();
      this.update();
    }

    cancelAnim() {
      if (this._animRaf) {
        cancelAnimationFrame(this._animRaf);
        this._animRaf = null;
      }
    }

    animateTo(targetParams, duration = 720) {
      this.cancelAnim();
      const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      if (reduce || duration <= 0) {
        this.params = { ...targetParams };
        this.syncSliders();
        this.update();
        return;
      }
      const startParams = { ...this.params };
      const keys = Object.keys(targetParams);
      const t0 = performance.now();
      const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);

      const step = (now) => {
        const raw = Math.min(1, (now - t0) / duration);
        const k = ease(raw);
        for (const key of keys) {
          const a = startParams[key];
          const b = targetParams[key];
          if (typeof a === 'number' && typeof b === 'number') {
            this.params[key] = a + (b - a) * k;
          } else {
            this.params[key] = b;
          }
        }
        this.syncSliders();
        this.update();
        if (raw < 1) {
          this._animRaf = requestAnimationFrame(step);
        } else {
          this._animRaf = null;
        }
      };
      this._animRaf = requestAnimationFrame(step);
    }

    renderShell() {
      this.className = this.studioMode
        ? 'eco-lab-root eco-lab-studio not-prose flex flex-col w-full h-full bg-surface overflow-hidden'
        : 'eco-lab-root not-prose block my-8 rounded-2xl border border-border-subtle bg-elevated/60 overflow-hidden shadow-sm';
      this.innerHTML = '';

      // Header
      const header = h('div', 'ep-header flex flex-wrap items-center justify-between gap-3 px-4 py-2.5 border-b border-border-subtle bg-card/70');
      const titleWrap = h('div', 'min-w-0');
      if (!this.studioMode) {
        titleWrap.appendChild(h('div', 'text-xs font-bold uppercase tracking-wider text-accent', 'Laboratorio Interactivo'));
      }
      titleWrap.appendChild(h('h4', 'text-sm sm:text-base font-bold text-text m-0 truncate', this.spec.title));
      header.appendChild(titleWrap);

      const actions = h('div', 'flex flex-wrap items-center gap-1.5');

      // Selector de vista si soporta overview
      if (this.spec.supportedLayouts && this.spec.supportedLayouts.includes('overview')) {
        const btnL = h('button', 'ep-btn', '3 Ejes (L)');
        const btnOv = h('button', 'ep-btn', 'Vista General (6 Óptimos)');
        btnL.type = 'button';
        btnOv.type = 'button';
        const syncLayoutBtns = () => {
          btnL.classList.toggle('is-active', this.layout === 'L' || this.layout === '3');
          btnOv.classList.toggle('is-active', this.layout === 'overview');
        };
        btnL.onclick = () => { this.layout = 'L'; syncLayoutBtns(); this.update(); };
        btnOv.onclick = () => { this.layout = 'overview'; syncLayoutBtns(); this.update(); };
        syncLayoutBtns();
        this._syncLayoutBtns = syncLayoutBtns;
        actions.append(btnL, btnOv);
      }

      // Presets con animación fluida estilo Manim
      if (this.spec.presets) {
        for (const pr of this.spec.presets) {
          const b = h('button', 'ep-btn', pr.label);
          b.type = 'button';
          b.onclick = () => this.animateTo(pr.params, 750);
          actions.appendChild(b);
        }
      }

      const btnPlay = h('button', 'ep-btn font-semibold', '▶ Animar');
      btnPlay.type = 'button';
      btnPlay.title = 'Animar transición desde el equilibrio base';
      btnPlay.onclick = () => {
        const target = { ...this.params };
        const sameAsDefault = Object.keys(this.spec.defaults).every((k) => Math.abs(target[k] - this.spec.defaults[k]) < 1e-4);
        const dest = sameAsDefault && this.spec.presets && this.spec.presets[1] ? this.spec.presets[1].params : target;
        this.cancelAnim();
        this.params = { ...this.spec.defaults };
        this.syncSliders();
        this.update();
        setTimeout(() => this.animateTo(dest, 900), 40);
      };

      const btnReset = h('button', 'ep-btn', 'Reiniciar');
      btnReset.type = 'button';
      btnReset.onclick = () => this.animateTo(this.spec.defaults, 650);

      actions.append(btnPlay, btnReset);

      if (this.studioMode) {
        const btnToggleSliders = h('button', 'ep-btn', 'Ocultar controles');
        btnToggleSliders.type = 'button';
        btnToggleSliders.onclick = () => {
          const hidden = this.controlsBar.classList.toggle('hidden');
          btnToggleSliders.textContent = hidden ? 'Mostrar controles' : 'Ocultar controles';
          btnToggleSliders.classList.toggle('is-active', hidden);
        };
        actions.append(btnToggleSliders);
      } else {
        const btnExpand = h('button', 'ep-btn font-semibold', '⛶ Lienzo Dedicado');
        btnExpand.type = 'button';
        btnExpand.onclick = () => this.openModal();
        actions.append(btnExpand);
      }

      header.appendChild(actions);
      this.appendChild(header);

      // Sliders superiores (barra horizontal compacta)
      this.controlsBar = h('div', 'eco-lab-sliders grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-x-5 gap-y-2 px-4 py-2.5 border-b border-border-subtle bg-elevated');
      this.sliderInputs = {};
      this.sliderVals = {};

      for (const s of this.spec.sliders) {
        const grp = h('div', 'ep-slider-group');
        const top = h('div', 'ep-slider-top');
        top.appendChild(h('span', 'ep-slider-label', s.label));
        const valEl = h('span', 'ep-slider-val', s.fmt(this.params[s.key]));
        top.appendChild(valEl);

        const input = h('input', 'ep-range');
        input.type = 'range';
        input.min = s.min;
        input.max = s.max;
        input.step = s.step;
        input.value = this.params[s.key];
        input.setAttribute('aria-label', s.label);
        input.addEventListener('input', () => {
          this.cancelAnim();
          this.params[s.key] = parseFloat(input.value);
          valEl.textContent = s.fmt(this.params[s.key]);
          this.update();
        });

        grp.append(top, input);
        this.controlsBar.appendChild(grp);
        this.sliderInputs[s.key] = input;
        this.sliderVals[s.key] = valEl;
      }
      this.appendChild(this.controlsBar);

      // Grid de paneles
      this.gridEl = h('div', 'eco-lab-grid p-3 sm:p-4 bg-surface flex-1 min-h-0 overflow-auto');
      this.appendChild(this.gridEl);

      // Readouts en vivo
      this.readoutsEl = h('div', 'ep-readouts');
      this.appendChild(this.readoutsEl);

      // Caption (solo fuera de studioMode)
      if (this.spec.caption && !this.studioMode) {
        this.appendChild(h('div', 'ep-caption', this.spec.caption));
      }
    }

    syncSliders() {
      for (const s of this.spec.sliders) {
        if (this.sliderInputs[s.key]) {
          this.sliderInputs[s.key].value = this.params[s.key];
          this.sliderVals[s.key].textContent = s.fmt(this.params[s.key]);
        }
        if (this._modalSliders && this._modalSliders[s.key]) {
          this._modalSliders[s.key].inp.value = this.params[s.key];
          this._modalSliders[s.key].vEl.textContent = s.fmt(this.params[s.key]);
        }
      }
    }

    renderIntoGrid(container, inModal = false) {
      const state = this.spec.solve(this.params);
      const panels = this.spec.buildPanels(state, this.baseState, this.layout);

      container.className = `eco-lab-grid p-3 sm:p-4 bg-surface layout-${this.layout}` + (this.highContrast ? ' eco-high-contrast' : '');
      container.innerHTML = '';

      for (const p of panels) {
        const card = h('div', 'eco-panel rounded-xl border border-border-subtle bg-surface overflow-hidden flex flex-col');
        const pHead = h('div', 'flex items-center justify-between gap-2 px-3 py-1.5 border-b border-border-subtle bg-card/50');
        pHead.appendChild(h('span', 'text-xs font-bold text-text truncate', p.title));

        const pTools = h('div', 'flex items-center gap-1 shrink-0');
        if (inModal) {
          const z = this.panelZoom[p.id] || { zoom: 1, panX: 0, panY: 0 };
          const bIn = h('button', 'ep-btn px-1.5 py-0.5 text-xs', '+');
          const bOut = h('button', 'ep-btn px-1.5 py-0.5 text-xs', '−');
          const bFit = h('button', 'ep-btn px-1.5 py-0.5 text-xs', '1:1');
          bIn.onclick = () => { this.panelZoom[p.id] = { ...z, zoom: Math.min(3, z.zoom * 1.25) }; this.renderIntoGrid(container, true); };
          bOut.onclick = () => { this.panelZoom[p.id] = { ...z, zoom: Math.max(1, z.zoom / 1.25) }; this.renderIntoGrid(container, true); };
          bFit.onclick = () => { this.panelZoom[p.id] = { zoom: 1, panX: 0, panY: 0 }; this.renderIntoGrid(container, true); };
          pTools.append(bIn, bOut, bFit);
        }
        pHead.appendChild(pTools);
        card.appendChild(pHead);

        const svgWrap = h('div', 'p-1.5 flex-1 flex items-center justify-center');
        const svg = renderPanelSVG(p, this.panelZoom[p.id] || {});
        // Resaltado enlazado entre paneles
        svg.querySelectorAll('[data-link-var]').forEach((node) => {
          node.addEventListener('mouseenter', () => {
            const lv = node.getAttribute('data-link-var');
            container.querySelectorAll(`[data-link-var="${lv}"]`).forEach((m) => m.classList.add('eco-linked-highlight'));
          });
          node.addEventListener('mouseleave', () => {
            container.querySelectorAll('.eco-linked-highlight').forEach((m) => m.classList.remove('eco-linked-highlight'));
          });
        });

        svgWrap.appendChild(svg);
        card.appendChild(svgWrap);
        container.appendChild(card);
      }

      // En layout L de Williamson, el 4º cuadrante es la guía de transmisión
      if (this.layout === 'L' && panels.length === 3) {
        const info = h('div', 'eco-panel eco-transmission rounded-xl border border-border-subtle bg-elevated/70 p-4 flex flex-col justify-center gap-2.5');
        info.appendChild(h('div', 'text-xs font-bold uppercase tracking-wider text-accent', 'Cadena de Transmisión (Equilibrio General)'));
        const dr = (state.rStar - this.baseState.rStar) * 100;
        const dN = state.NStar - this.baseState.NStar;
        const dW = state.WStar - this.baseState.WStar;
        const dY = state.YStar - this.baseState.YStar;
        const arrow = (d, tol = 0.01) => (d > tol ? '↑ sube' : d < -tol ? '↓ baja' : '≈ estable');
        const rows = [
          ['1. Mercado de Bienes', `r* ${arrow(dr, 0.05)} (${(state.rStar * 100).toFixed(1)}%)`],
          ['2. Sustitución del Ocio', `Ns responde a r* → N* ${arrow(dN)} (${state.NStar.toFixed(2)})`],
          ['3. Salario Real', `W* ${arrow(dW)} (${state.WStar.toFixed(2)})`],
          ['4. Producto Agregado', `Y* = z₁F(K₁,N*) ${arrow(dY)} (${state.YStar.toFixed(2)})`],
        ];
        for (const [k, v] of rows) {
          const row = h('div', 'text-xs border-l-2 border-accent/50 pl-2.5 py-0.5');
          row.appendChild(h('div', 'font-bold text-text', k));
          row.appendChild(h('div', 'text-text-muted font-mono', v));
          info.appendChild(row);
        }
        container.appendChild(info);
      }

      return state;
    }

    update() {
      const state = this.renderIntoGrid(this.gridEl, false);
      if (this._modalGrid && this._dialog && this._dialog.open) {
        this.renderIntoGrid(this._modalGrid, true);
      }
      if (this._syncLayoutBtns) this._syncLayoutBtns();

      // Tabla en vivo
      const stats = this.spec.stats ? this.spec.stats(state, this.baseState) : [];
      this.readoutsEl.innerHTML = '';
      for (const st of stats) {
        const box = h('div', 'ep-stat');
        box.appendChild(h('div', 'ep-stat-k', st.k));
        const valRow = h('div', 'flex items-baseline justify-between gap-2');
        valRow.appendChild(h('span', 'ep-stat-v', st.val));
        if (st.delta) {
          valRow.appendChild(h('span', 'text-[11px] font-mono text-text-muted', st.delta));
        }
        box.appendChild(valRow);
        this.readoutsEl.appendChild(box);
      }
    }

    openModal() {
      if (this._dialog) this._dialog.remove();
      const dlg = h('dialog', 'eco-modal eco-studio');
      const shell = h('div', 'eco-modal-shell');

      const top = h('div', 'flex flex-wrap items-center justify-between gap-2 px-4 py-2 border-b border-border-subtle bg-card/95 shrink-0');
      top.appendChild(h('h3', 'text-sm sm:text-base font-bold text-text m-0 truncate', this.spec.title));

      const tools = h('div', 'flex flex-wrap items-center gap-1.5');
      if (this.spec.supportedLayouts && this.spec.supportedLayouts.includes('overview')) {
        const bL = h('button', 'ep-btn', '3 Ejes (L)');
        const bOv = h('button', 'ep-btn', 'Vista General (6 Óptimos)');
        bL.onclick = () => { this.layout = 'L'; this.update(); };
        bOv.onclick = () => { this.layout = 'overview'; this.update(); };
        tools.append(bL, bOv);
      }

      if (this.spec.presets) {
        for (const pr of this.spec.presets) {
          const b = h('button', 'ep-btn', pr.label);
          b.type = 'button';
          b.onclick = () => this.animateTo(pr.params, 750);
          tools.appendChild(b);
        }
      }

      const bPlay = h('button', 'ep-btn font-semibold', '▶ Animar');
      bPlay.onclick = () => {
        const target = { ...this.params };
        const sameAsDefault = Object.keys(this.spec.defaults).every((k) => Math.abs(target[k] - this.spec.defaults[k]) < 1e-4);
        const dest = sameAsDefault && this.spec.presets && this.spec.presets[1] ? this.spec.presets[1].params : target;
        this.cancelAnim();
        this.params = { ...this.spec.defaults };
        this.syncSliders();
        this.update();
        setTimeout(() => this.animateTo(dest, 900), 40);
      };

      const bReset = h('button', 'ep-btn', 'Reiniciar');
      bReset.onclick = () => this.animateTo(this.spec.defaults, 650);

      const bContrast = h('button', 'ep-btn', 'Alto contraste');
      bContrast.onclick = () => {
        this.highContrast = !this.highContrast;
        bContrast.classList.toggle('is-active', this.highContrast);
        this.update();
      };

      const mSliders = h('div', 'grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-3 px-4 py-2 border-b border-border-subtle bg-elevated shrink-0');
      const bToggle = h('button', 'ep-btn', 'Ocultar controles');
      bToggle.onclick = () => {
        const hidden = mSliders.classList.toggle('hidden');
        bToggle.textContent = hidden ? 'Mostrar controles' : 'Ocultar controles';
        bToggle.classList.toggle('is-active', hidden);
      };

      const bClose = h('button', 'ep-btn font-bold', '✕ Cerrar (Esc)');
      bClose.onclick = () => dlg.close();
      tools.append(bPlay, bReset, bContrast, bToggle, bClose);
      top.appendChild(tools);
      shell.appendChild(top);

      this._modalSliders = {};
      for (const s of this.spec.sliders) {
        const grp = h('div', 'ep-slider-group');
        const st = h('div', 'ep-slider-top');
        st.appendChild(h('span', 'ep-slider-label text-xs', s.label));
        const vEl = h('span', 'ep-slider-val text-xs', s.fmt(this.params[s.key]));
        st.appendChild(vEl);
        const inp = h('input', 'ep-range');
        inp.type = 'range';
        inp.min = s.min; inp.max = s.max; inp.step = s.step;
        inp.value = this.params[s.key];
        inp.addEventListener('input', () => {
          this.cancelAnim();
          this.params[s.key] = parseFloat(inp.value);
          vEl.textContent = s.fmt(this.params[s.key]);
          this.syncSliders();
          this.update();
        });
        grp.append(st, inp);
        mSliders.appendChild(grp);
        this._modalSliders[s.key] = { inp, vEl };
      }
      shell.appendChild(mSliders);

      this._modalGrid = h('div', 'eco-lab-grid p-3 bg-surface flex-1 min-h-0 overflow-auto');
      shell.appendChild(this._modalGrid);

      dlg.appendChild(shell);
      dlg.addEventListener('close', () => {
        this._modalSliders = null;
        dlg.remove();
      });
      document.body.appendChild(dlg);
      this._dialog = dlg;
      dlg.showModal();
      this.renderIntoGrid(this._modalGrid, true);
    }
  }

  if (!customElements.get('eco-lab')) {
    customElements.define('eco-lab', EcoLabElement);
  }
})();
