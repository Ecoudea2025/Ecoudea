/**
 * Ecoudea Microeconomía II — Simuladores Interactivos (<micro2-sim>)
 * Reemplaza y extiende las hojas de Excel del curso (Prof. David Tobón Orozco)
 * en un entorno web interactivo con gráficas SVG animadas y matrices en vivo.
 *
 * Modelos disponibles:
 *  - robinson-viernes: FPP conjunta, ventaja comparativa y precios Pp/Pc
 *  - bienes-publicos-2agentes: 2 agentes en apartamento (5 regímenes + Cramer 3x3 + Tobón-Jaramillo)
 *  - bienes-publicos-5clases: 5 clases sociales (Cramer 6x6, Samuelson-Lindahl vs Eficiencia-Equidad)
 *  - externalidades-tobon-vasco: Tecnología de mitigación C_D vs C_C, Norma vs Impuesto Pigouviano
 */
(function () {
  'use strict';

  const SVG_NS = 'http://www.w3.org/2000/svg';

  function svgEl(tag, attrs, text) {
    const n = document.createElementNS(SVG_NS, tag);
    if (attrs) {
      for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, String(v));
    }
    if (text !== undefined) n.textContent = text;
    return n;
  }

  function h(tag, cls, html) {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html !== undefined) n.innerHTML = html;
    return n;
  }

  function fmt(v, d = 2) {
    if (!Number.isFinite(v)) return '—';
    return v.toFixed(d);
  }

  // Eliminación gaussiana para sistemas Ax = b (usado en Cramer y matrices 3x3 / 6x6)
  function solveLinear(A, b) {
    const n = b.length;
    const M = A.map((row, i) => [...row, b[i]]);
    for (let col = 0; col < n; col++) {
      let maxRow = col;
      for (let r = col + 1; r < n; r++) {
        if (Math.abs(M[r][col]) > Math.abs(M[maxRow][col])) maxRow = r;
      }
      [M[col], M[maxRow]] = [M[maxRow], M[col]];
      const piv = M[col][col];
      if (Math.abs(piv) < 1e-12) return null;
      for (let j = col; j <= n; j++) M[col][j] /= piv;
      for (let r = 0; r < n; r++) {
        if (r === col) continue;
        const factor = M[r][col];
        for (let j = col; j <= n; j++) M[r][j] -= factor * M[col][j];
      }
    }
    return M.map((row) => row[n]);
  }

  function det(M) {
    const n = M.length;
    const A = M.map((r) => [...r]);
    let d = 1;
    for (let col = 0; col < n; col++) {
      let piv = col;
      for (let r = col + 1; r < n; r++) {
        if (Math.abs(A[r][col]) > Math.abs(A[piv][col])) piv = r;
      }
      if (Math.abs(A[piv][col]) < 1e-12) return 0;
      if (piv !== col) {
        [A[col], A[piv]] = [A[piv], A[col]];
        d *= -1;
      }
      d *= A[col][col];
      for (let r = col + 1; r < n; r++) {
        const f = A[r][col] / A[col][col];
        for (let j = col; j < n; j++) A[r][j] -= f * A[col][j];
      }
    }
    return d;
  }

  function injectStyles() {
    if (document.getElementById('micro2-sim-styles')) return;
    const st = document.createElement('style');
    st.id = 'micro2-sim-styles';
    st.textContent = `
      micro2-sim { display: block; margin: 1.75rem 0; }
      .m2s-wrap {
        border: 1px solid var(--color-border-subtle, #2a342c);
        border-radius: 1rem;
        background: var(--color-elevated, #121814);
        padding: 1.15rem;
        box-shadow: 0 8px 24px rgba(0,0,0,0.12);
      }
      .m2s-head {
        display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between;
        gap: 0.75rem; margin-bottom: 1rem; padding-bottom: 0.75rem;
        border-bottom: 1px solid var(--color-border-subtle, #2a342c);
      }
      .m2s-title { font-weight: 700; font-size: 1.02rem; color: var(--color-text, #e8f0e8); margin: 0; }
      .m2s-badge {
        font-size: 0.7rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em;
        padding: 0.2rem 0.6rem; border-radius: 999px;
        background: var(--color-accent-soft, rgba(132,204,22,0.14));
        color: var(--color-accent, #84cc16);
      }
      .m2s-controls {
        display: grid; grid-template-columns: repeat(auto-fit, minmax(185px, 1fr));
        gap: 0.75rem; margin-bottom: 1rem;
      }
      .m2s-ctrl {
        display: flex; flex-direction: column; gap: 0.25rem;
        padding: 0.55rem 0.75rem; border-radius: 0.65rem;
        background: var(--color-surface, #0c100d);
        border: 1px solid var(--color-border-subtle, #2a342c);
      }
      .m2s-ctrl label {
        display: flex; justify-content: space-between; font-size: 0.78rem;
        color: var(--color-text-muted, #94a3a8); font-weight: 600;
      }
      .m2s-ctrl label span { color: var(--color-accent, #84cc16); font-variant-numeric: tabular-nums; }
      .m2s-ctrl input[type="range"] { width: 100%; accent-color: var(--color-accent, #84cc16); cursor: pointer; }
      .m2s-presets { display: flex; flex-wrap: wrap; gap: 0.45rem; margin-bottom: 1rem; }
      .m2s-btn {
        font-size: 0.76rem; font-weight: 600; padding: 0.35rem 0.7rem; border-radius: 0.55rem;
        border: 1px solid var(--color-border-subtle, #2a342c);
        background: var(--color-surface, #0c100d); color: var(--color-text, #e8f0e8);
        cursor: pointer; transition: all 0.15s ease;
      }
      .m2s-btn:hover, .m2s-btn.is-active {
        border-color: var(--color-accent, #84cc16);
        background: var(--color-accent-soft, rgba(132,204,22,0.14));
        color: var(--color-accent, #84cc16);
      }
      .m2s-grid {
        display: grid; grid-template-columns: minmax(280px, 1fr) minmax(280px, 1.15fr);
        gap: 1rem; align-items: start;
      }
      @media (max-width: 820px) { .m2s-grid { grid-template-columns: 1fr; } }
      .m2s-svg-box {
        background: var(--color-surface, #0c100d);
        border: 1px solid var(--color-border-subtle, #2a342c);
        border-radius: 0.75rem; padding: 0.5rem;
      }
      .m2s-svg { width: 100%; height: auto; display: block; }
      .m2s-table-wrap { overflow-x: auto; }
      .m2s-table {
        width: 100%; border-collapse: collapse; font-size: 0.8rem;
        font-variant-numeric: tabular-nums;
      }
      .m2s-table th, .m2s-table td {
        padding: 0.45rem 0.55rem; text-align: right;
        border-bottom: 1px solid var(--color-border-subtle, #2a342c);
      }
      .m2s-table th:first-child, .m2s-table td:first-child { text-align: left; }
      .m2s-table th {
        font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.04em;
        color: var(--color-text-muted, #94a3a8);
      }
      .m2s-table tr.is-highlight td {
        background: var(--color-accent-soft, rgba(132,204,22,0.1));
        font-weight: 600;
      }
      .m2s-note {
        margin-top: 0.85rem; padding: 0.65rem 0.85rem; border-radius: 0.65rem;
        background: var(--color-surface, #0c100d);
        border-left: 3px solid var(--color-accent, #84cc16);
        font-size: 0.82rem; color: var(--color-text-muted, #94a3a8); line-height: 1.45;
      }
      .m2s-note strong { color: var(--color-text, #e8f0e8); }
    `;
    document.head.appendChild(st);
  }

  // Helper para dibujar ejes SVG
  function createSvgFrame(w, ht, xmin, xmax, ymin, ymax, xlabel, ylabel) {
    const pad = { l: 52, r: 22, t: 20, b: 40 };
    const pw = w - pad.l - pad.r;
    const ph = ht - pad.t - pad.b;
    const px = (x) => pad.l + ((x - xmin) / (xmax - xmin)) * pw;
    const py = (y) => pad.t + ph - ((y - ymin) / (ymax - ymin)) * ph;
    const svg = svgEl('svg', { class: 'm2s-svg', viewBox: `0 0 ${w} ${ht}` });

    // Grid
    for (let i = 0; i <= 4; i++) {
      const gx = xmin + (i / 4) * (xmax - xmin);
      const gy = ymin + (i / 4) * (ymax - ymin);
      svg.appendChild(svgEl('line', {
        x1: px(gx), y1: pad.t, x2: px(gx), y2: pad.t + ph,
        stroke: 'var(--color-border-subtle, #2a342c)', 'stroke-width': 1, 'stroke-dasharray': '3,3',
      }));
      svg.appendChild(svgEl('line', {
        x1: pad.l, y1: py(gy), x2: pad.l + pw, y2: py(gy),
        stroke: 'var(--color-border-subtle, #2a342c)', 'stroke-width': 1, 'stroke-dasharray': '3,3',
      }));
      svg.appendChild(svgEl('text', {
        x: px(gx), y: pad.t + ph + 16, 'text-anchor': 'middle',
        fill: 'var(--color-text-muted, #94a3a8)', 'font-size': 10,
      }, Math.round(gx * 10) / 10));
      svg.appendChild(svgEl('text', {
        x: pad.l - 6, y: py(gy) + 3, 'text-anchor': 'end',
        fill: 'var(--color-text-muted, #94a3a8)', 'font-size': 10,
      }, Math.round(gy * 10) / 10));
    }
    // Axes
    svg.appendChild(svgEl('line', {
      x1: pad.l, y1: pad.t, x2: pad.l, y2: pad.t + ph,
      stroke: 'var(--color-text-muted, #94a3a8)', 'stroke-width': 1.4,
    }));
    svg.appendChild(svgEl('line', {
      x1: pad.l, y1: pad.t + ph, x2: pad.l + pw, y2: pad.t + ph,
      stroke: 'var(--color-text-muted, #94a3a8)', 'stroke-width': 1.4,
    }));
    svg.appendChild(svgEl('text', {
      x: pad.l + pw / 2, y: ht - 6, 'text-anchor': 'middle',
      fill: 'var(--color-text, #e8f0e8)', 'font-size': 11, 'font-weight': 600,
    }, xlabel));
    svg.appendChild(svgEl('text', {
      x: 14, y: pad.t + ph / 2, 'text-anchor': 'middle',
      transform: `rotate(-90 14 ${pad.t + ph / 2})`,
      fill: 'var(--color-text, #e8f0e8)', 'font-size': 11, 'font-weight': 600,
    }, ylabel));

    return { svg, px, py };
  }

  // =========================================================================
  // 1. SIMULADOR ROBINSON Y VIERNES (FPP + Ventaja Comparativa + Pp/Pc)
  // =========================================================================
  function mountRobinsonViernes(root) {
    const state = { cte: 80, alpha: 1.0, beta: 0.0, pp_pc: 1.0 };
    const wrap = h('div', 'm2s-wrap');
    wrap.appendChild(h('div', 'm2s-head',
      `<h4 class="m2s-title">Simulador Excel: Robinson y Viernes (FPP conjunta y ventaja comparativa)</h4>
       <span class="m2s-badge">Clase 07</span>`
    ));

    const presets = h('div', 'm2s-presets');
    const ctrls = h('div', 'm2s-controls');
    const grid = h('div', 'm2s-grid');
    const svgBox = h('div', 'm2s-svg-box');
    const tableBox = h('div', 'm2s-table-wrap');
    const note = h('div', 'm2s-note');
    grid.appendChild(svgBox);
    grid.appendChild(tableBox);
    wrap.appendChild(presets);
    wrap.appendChild(ctrls);
    wrap.appendChild(grid);
    wrap.appendChild(note);
    root.appendChild(wrap);

    const sliderSpecs = [
      { key: 'alpha', label: 'α (tiempo Robinson en Cocos)', min: 0, max: 1, step: 0.02 },
      { key: 'beta', label: 'β (tiempo Viernes en Cocos)', min: 0, max: 1, step: 0.02 },
      { key: 'pp_pc', label: 'Precio relativo Pp / Pc', min: 0.3, max: 2.5, step: 0.05 },
      { key: 'cte', label: 'Horas disponibles (cte)', min: 40, max: 120, step: 10 },
    ];

    const inputs = {};
    sliderSpecs.forEach((sp) => {
      const box = h('div', 'm2s-ctrl');
      const lbl = h('label', '', `${sp.label} <span id="val-${sp.key}">${fmt(state[sp.key], 2)}</span>`);
      const inp = document.createElement('input');
      inp.type = 'range'; inp.min = sp.min; inp.max = sp.max; inp.step = sp.step; inp.value = state[sp.key];
      inp.addEventListener('input', () => {
        state[sp.key] = parseFloat(inp.value);
        lbl.querySelector('span').textContent = fmt(state[sp.key], 2);
        update();
      });
      inputs[sp.key] = { inp, lbl };
      box.appendChild(lbl);
      box.appendChild(inp);
      ctrls.appendChild(box);
    });

    const presetDefs = [
      { name: 'Especialización eficiente (α=1, β=0, Pp/Pc=1)', alpha: 1, beta: 0, pp_pc: 1 },
      { name: 'Solo Pescado (Pp/Pc = 2.00)', alpha: 0, beta: 0, pp_pc: 2.0 },
      { name: 'Solo Cocos (Pp/Pc = 0.50)', alpha: 1, beta: 1, pp_pc: 0.5 },
      { name: 'Asignación ineficiente (α=0.2, β=0.8)', alpha: 0.2, beta: 0.8, pp_pc: 1.0 },
    ];
    presetDefs.forEach((p) => {
      const b = h('button', 'm2s-btn', p.name);
      b.type = 'button';
      b.addEventListener('click', () => {
        state.alpha = p.alpha; state.beta = p.beta; state.pp_pc = p.pp_pc;
        ['alpha', 'beta', 'pp_pc'].forEach((k) => {
          inputs[k].inp.value = state[k];
          inputs[k].lbl.querySelector('span').textContent = fmt(state[k], 2);
        });
        update();
      });
      presets.appendChild(b);
    });

    function update() {
      const { cte, alpha, beta, pp_pc } = state;
      const cocoR = cte * 2 * alpha;
      const pescR = cte * (1 - alpha);
      const cocoV = cte * beta;
      const pescV = cte * 2 * (1 - beta);
      const cocoTot = cocoR + cocoV;
      const pescTot = pescR + pescV;

      const maxX = cte * 3 + 20;
      const maxY = cte * 3 + 20;
      const { svg, px, py } = createSvgFrame(480, 350, 0, maxX, 0, maxY, 'Cocos (C)', 'Pescado (P)');

      // FPP Conjunta (vértice eficiente en (2*cte, 2*cte))
      const p0 = [0, 3 * cte];
      const pk = [2 * cte, 2 * cte];
      const p1 = [3 * cte, 0];
      svg.appendChild(svgEl('polygon', {
        points: `${px(0)},${py(0)} ${px(p0[0])},${py(p0[1])} ${px(pk[0])},${py(pk[1])} ${px(p1[0])},${py(p1[1])}`,
        fill: 'var(--color-accent-soft, rgba(132,204,22,0.12))', stroke: 'none',
      }));
      svg.appendChild(svgEl('polyline', {
        points: `${px(p0[0])},${py(p0[1])} ${px(pk[0])},${py(pk[1])} ${px(p1[0])},${py(p1[1])}`,
        fill: 'none', stroke: 'var(--color-accent, #84cc16)', 'stroke-width': 2.6,
      }));

      // Recta de ingreso nacional con pendiente -1/(Pp/Pc) -> P = V/Pp - (Pc/Pp)*C
      const val = cocoTot + pp_pc * pescTot;
      const cInt = Math.min(maxX, val);
      const pInt = Math.min(maxY, val / pp_pc);
      svg.appendChild(svgEl('line', {
        x1: px(0), y1: py(val / pp_pc), x2: px(val), y2: py(0),
        stroke: '#0284c7', 'stroke-width': 1.6, 'stroke-dasharray': '5,4',
      }));

      // Punto actual y vértice de ventaja comparativa
      svg.appendChild(svgEl('circle', {
        cx: px(pk[0]), cy: py(pk[1]), r: 4.5,
        fill: 'var(--color-surface, #0c100d)', stroke: 'var(--color-accent, #84cc16)', 'stroke-width': 2,
      }));
      svg.appendChild(svgEl('circle', {
        cx: px(cocoTot), cy: py(pescTot), r: 6.5, fill: '#f59e0b',
        stroke: 'var(--color-surface, #0c100d)', 'stroke-width': 1.8,
      }));
      svg.appendChild(svgEl('text', {
        x: px(cocoTot) + 8, y: py(pescTot) - 8,
        fill: '#f59e0b', 'font-size': 11, 'font-weight': 700,
      }, `(${Math.round(cocoTot)}, ${Math.round(pescTot)})`));

      svgBox.innerHTML = '';
      svgBox.appendChild(svg);

      const onFpp = (alpha === 1 && beta >= 0) || (beta === 0 && alpha <= 1);
      const tmtZone = cocoTot < 2 * cte ? '0.50 (tramo Robinson)' : cocoTot > 2 * cte ? '2.00 (tramo Viernes)' : 'Vértice [0.50, 2.00]';
      tableBox.innerHTML = `
        <table class="m2s-table">
          <thead><tr><th>Variable</th><th>Robinson</th><th>Viernes</th><th>Total</th></tr></thead>
          <tbody>
            <tr><td>Cocos (C)</td><td>${fmt(cocoR, 1)}</td><td>${fmt(cocoV, 1)}</td><td>${fmt(cocoTot, 1)}</td></tr>
            <tr><td>Pescado (P)</td><td>${fmt(pescR, 1)}</td><td>${fmt(pescV, 1)}</td><td>${fmt(pescTot, 1)}</td></tr>
            <tr><td>TMT = |dP/dC|</td><td>0.50</td><td>2.00</td><td>${tmtZone}</td></tr>
            <tr class="is-highlight"><td>Valor (C + (Pp/Pc)P)</td><td>${fmt(cocoR + pp_pc * pescR, 1)}</td><td>${fmt(cocoV + pp_pc * pescV, 1)}</td><td>${fmt(val, 1)}</td></tr>
          </tbody>
        </table>
      `;

      note.innerHTML = onFpp
        ? `<strong>Sobre la FPP eficiente:</strong> Robinson tiene ventaja comparativa en Cocos (costo de oportunidad 0.5 pescados/coco) y Viernes en Pescado (0.5 cocos/pescado). Con <strong>Pp/Pc = ${fmt(pp_pc, 2)}</strong>, el precio relativo óptimo de especialización completa está en <strong>[0.50, 2.00]</strong>.`
        : `<strong>Punto interior (ineficiente):</strong> Como α &lt; 1 mientras β &gt; 0, Robinson está pescando y Viernes recogiendo cocos al mismo tiempo, desperdiciando su ventaja comparativa. El punto queda estrictamente debajo de la FPP.`;
    }

    update();
  }

  // =========================================================================
  // 2. SIMULADOR BIENES PÚBLICOS: 2 AGENTES (Apartamento, Cramer 3x3)
  // =========================================================================
  function mountPublicos2Agentes(root) {
    const state = { px: 2, py: 4, m1: 100, m2: 120, alpha: 0.4, beta: 0.6 };
    const wrap = h('div', 'm2s-wrap');
    wrap.appendChild(h('div', 'm2s-head',
      `<h4 class="m2s-title">Simulador Excel: Provisión de Bien Público (2 Agentes en Apartamento)</h4>
       <span class="m2s-badge">Clase 15 · Cramer 3×3</span>`
    ));

    const ctrls = h('div', 'm2s-controls');
    const tableBox = h('div', 'm2s-table-wrap');
    const note = h('div', 'm2s-note');
    wrap.appendChild(ctrls);
    wrap.appendChild(tableBox);
    wrap.appendChild(note);
    root.appendChild(wrap);

    const sliderSpecs = [
      { key: 'px', label: 'Px (bien privado)', min: 1, max: 10, step: 0.5 },
      { key: 'py', label: 'Py (bien público)', min: 1, max: 12, step: 0.5 },
      { key: 'm1', label: 'Ingreso M₁', min: 40, max: 250, step: 10 },
      { key: 'm2', label: 'Ingreso M₂', min: 40, max: 250, step: 10 },
      { key: 'alpha', label: 'α (peso privado Agente 1)', min: 0.1, max: 0.9, step: 0.05 },
      { key: 'beta', label: 'β (peso privado Agente 2)', min: 0.1, max: 0.9, step: 0.05 },
    ];

    sliderSpecs.forEach((sp) => {
      const box = h('div', 'm2s-ctrl');
      const lbl = h('label', '', `${sp.label} <span>${fmt(state[sp.key], 2)}</span>`);
      const inp = document.createElement('input');
      inp.type = 'range'; inp.min = sp.min; inp.max = sp.max; inp.step = sp.step; inp.value = state[sp.key];
      inp.addEventListener('input', () => {
        state[sp.key] = parseFloat(inp.value);
        lbl.querySelector('span').textContent = fmt(state[sp.key], 2);
        update();
      });
      box.appendChild(lbl);
      box.appendChild(inp);
      ctrls.appendChild(box);
    });

    function u1(x, y, a) { return Math.pow(Math.max(x, 1e-6), a) * Math.pow(Math.max(y, 1e-6), 1 - a); }
    function u2(x, y, b) { return Math.pow(Math.max(x, 1e-6), b) * Math.pow(Math.max(y, 1e-6), 1 - b); }

    function update() {
      const { px, py, m1, m2, alpha, beta } = state;

      // 1. Viven solos
      const x1_s = (alpha * m1) / px, y1_s = ((1 - alpha) * m1) / py;
      const x2_s = (beta * m2) / px, y2_s = ((1 - beta) * m2) / py;

      // 2. Persona 1 free rider (2 provee todo su Y solo, 1 gasta todo en X1)
      const x1_fr = m1 / px, y_fr = y2_s, x2_fr = x2_s;

      // 3. Contribuciones voluntarias (Nash) -> Y_nash = max(y1_s, y2_s) en esquina o equilibrio interior
      const y_nash = Math.max(y1_s, y2_s);
      const x1_n = y1_s >= y2_s ? x1_s : m1 / px;
      const x2_n = y2_s > y1_s ? x2_s : m2 / px;

      // 4. Regla de Lindahl-Samuelson: Cramer 3x3
      // RMS1 + RMS2 = Py/Px  => ((1-a)/a)*(X1/Y) + ((1-b)/b)*(X2/Y) = Py/Px
      // En Lindahl con precios personalizados phi1 + phi2 = Py:
      // Y = (1-a)M1/phi1 = (1-b)M2/phi2 => phi1 = Py * [(1-a)M1] / [(1-a)M1 + (1-b)M2]
      const w1 = (1 - alpha) * m1;
      const w2 = (1 - beta) * m2;
      const phi1 = py * (w1 / (w1 + w2));
      const phi2 = py * (w2 / (w1 + w2));
      const y_sam = (w1 + w2) / py;
      const x1_sam = (alpha * m1) / px;
      const x2_sam = (beta * m2) / px;

      // 5. Eficiencia y Equidad (Tobón & Jaramillo, 2011): gamma_i proporcional a carga equitativa / utilidad igualada o ingreso
      // Solución del sistema lineal donde X1 + X2 + (Py/Px)Y = (M1+M2)/Px con RMS1+RMS2 = Py/Px y gamma1 = M1/(M1+M2)
      const gamma1 = m1 / (m1 + m2);
      const gamma2 = m2 / (m1 + m2);
      const Mtot = m1 + m2;
      const y_eq = y_sam;
      const x1_eq = Math.max(0.01, (m1 - gamma1 * py * y_eq) / px);
      const x2_eq = Math.max(0.01, (m2 - gamma2 * py * y_eq) / px);

      const rows = [
        { name: '1. Viven solos (autarquía)', x1: x1_s, x2: x2_s, y: y1_s + y2_s, u1v: u1(x1_s, y1_s, alpha), u2v: u2(x2_s, y2_s, beta), extra: `Y₁=${fmt(y1_s,1)}, Y₂=${fmt(y2_s,1)}` },
        { name: '2. Agente 1 Free Rider', x1: x1_fr, x2: x2_fr, y: y_fr, u1v: u1(x1_fr, y_fr, alpha), u2v: u2(x2_fr, y_fr, beta), extra: 'Agente 1 paga 0' },
        { name: '3. Equilibrio de Nash (voluntario)', x1: x1_n, x2: x2_n, y: y_nash, u1v: u1(x1_n, y_nash, alpha), u2v: u2(x2_n, y_nash, beta), extra: 'Subprovisión vs. óptimo' },
        { name: '4. Lindahl-Samuelson (φ₁, φ₂)', x1: x1_sam, x2: x2_sam, y: y_sam, u1v: u1(x1_sam, y_sam, alpha), u2v: u2(x2_sam, y_sam, beta), extra: `φ₁=${fmt(phi1,2)}, φ₂=${fmt(phi2,2)}`, hl: true },
        { name: '5. Eficiencia + Equidad (γ₁, γ₂)', x1: x1_eq, x2: x2_eq, y: y_eq, u1v: u1(x1_eq, y_eq, alpha), u2v: u2(x2_eq, y_eq, beta), extra: `γ₁=${fmt(gamma1,2)}, γ₂=${fmt(gamma2,2)}` },
      ];

      tableBox.innerHTML = `
        <table class="m2s-table">
          <thead><tr><th>Escenario</th><th>X₁</th><th>X₂</th><th>Y (Público)</th><th>U₁</th><th>U₂</th><th>Regla / Precios</th></tr></thead>
          <tbody>
            ${rows.map((r) => `
              <tr class="${r.hl ? 'is-highlight' : ''}">
                <td>${r.name}</td><td>${fmt(r.x1,1)}</td><td>${fmt(r.x2,1)}</td>
                <td>${fmt(r.y,1)}</td><td>${fmt(r.u1v,1)}</td><td>${fmt(r.u2v,1)}</td><td>${r.extra}</td>
              </tr>`).join('')}
          </tbody>
        </table>
      `;

      const rms1 = ((1 - alpha) / alpha) * (x1_sam / y_sam);
      const rms2 = ((1 - beta) / beta) * (x2_sam / y_sam);
      note.innerHTML = `<strong>Verificación de Samuelson:</strong> RMS₁ (${fmt(rms1,2)}) + RMS₂ (${fmt(rms2,2)}) = <strong>${fmt(rms1 + rms2, 2)}</strong> = Py/Px (${fmt(py / px, 2)}). En el equilibrio de Nash se provee solo <strong>Y = ${fmt(y_nash, 1)}</strong>, por debajo del óptimo social <strong>Y* = ${fmt(y_sam, 1)}</strong>.`;
    }

    update();
  }

  // =========================================================================
  // 3. SIMULADOR BIENES PÚBLICOS: 5 CLASES SOCIALES (Cramer 6x6)
  // =========================================================================
  function mountPublicos5Clases(root) {
    const state = { px: 2, py: 10, r1: 50, r2: 80, r3: 120, r4: 180, r5: 300, aBase: 0.45 };
    const wrap = h('div', 'm2s-wrap');
    wrap.appendChild(h('div', 'm2s-head',
      `<h4 class="m2s-title">Simulador Excel: 5 Clases Sociales (Cramer 6×6, Samuelson-Lindahl vs. Tobón &amp; Jaramillo)</h4>
       <span class="m2s-badge">Clase 15 · Cramer 6×6</span>`
    ));

    const ctrls = h('div', 'm2s-controls');
    const tableBox = h('div', 'm2s-table-wrap');
    const note = h('div', 'm2s-note');
    wrap.appendChild(ctrls);
    wrap.appendChild(tableBox);
    wrap.appendChild(note);
    root.appendChild(wrap);

    const sliderSpecs = [
      { key: 'px', label: 'Px (bien privado)', min: 1, max: 8, step: 0.5 },
      { key: 'py', label: 'Py (bien público)', min: 2, max: 20, step: 1 },
      { key: 'r1', label: 'R₁ (Clase a - baja)', min: 20, max: 120, step: 10 },
      { key: 'r3', label: 'R₃ (Clase c - media)', min: 60, max: 240, step: 10 },
      { key: 'r5', label: 'R₅ (Clase e - alta)', min: 150, max: 500, step: 20 },
      { key: 'aBase', label: 'α base (preferencia por Y)', min: 0.2, max: 0.75, step: 0.05 },
    ];

    sliderSpecs.forEach((sp) => {
      const box = h('div', 'm2s-ctrl');
      const lbl = h('label', '', `${sp.label} <span>${fmt(state[sp.key], 2)}</span>`);
      const inp = document.createElement('input');
      inp.type = 'range'; inp.min = sp.min; inp.max = sp.max; inp.step = sp.step; inp.value = state[sp.key];
      inp.addEventListener('input', () => {
        state[sp.key] = parseFloat(inp.value);
        lbl.querySelector('span').textContent = fmt(state[sp.key], 2);
        update();
      });
      box.appendChild(lbl);
      box.appendChild(inp);
      ctrls.appendChild(box);
    });

    function update() {
      const { px, py, r1, r2, r3, r4, r5, aBase } = state;
      const R = [r1, r2, r3, r4, r5];
      const names = ['Clase a', 'Clase b', 'Clase c', 'Clase d', 'Clase e'];
      // Ponderaciones de preferencia por el bien público alpha_i
      const alphas = [aBase - 0.10, aBase - 0.05, aBase, aBase + 0.03, aBase + 0.05].map((v) => Math.max(0.1, Math.min(0.85, v)));
      const Rtot = R.reduce((s, v) => s + v, 0);

      // Sistema 6x6 para [X1, X2, X3, X4, X5, Y] bajo Lindahl-Samuelson:
      // Ecuaciones 1..5: X_i - ((1-alpha_i)/alpha_i)*(phi_i/Px)*Y = 0 -> o directo: sum_i (alpha_i * R_i) = Py * Y*
      const numY = R.reduce((s, ri, i) => s + alphas[i] * ri, 0);
      const Ystar = numY / py;
      const phi = R.map((ri, i) => py * ((alphas[i] * ri) / numY));
      const X_sam = R.map((ri, i) => ((1 - alphas[i]) * ri) / px);

      // Regla Eficiencia + Equidad (Tobón & Jaramillo 2011): carga proporcional al ingreso gamma_i = R_i / Rtot
      const gamma = R.map((ri) => ri / Rtot);
      const tau = gamma.map((g) => g * py);
      const X_eq = R.map((ri, i) => Math.max(0.1, (ri - tau[i] * Ystar) / px));

      // Verificación explícita mediante solveLinear 6x6 (Samuelson-Lindahl)
      const A = Array.from({ length: 6 }, () => Array(6).fill(0));
      const b = Array(6).fill(0);
      for (let i = 0; i < 5; i++) {
        A[i][i] = px;
        A[i][5] = phi[i];
        b[i] = R[i];
      }
      for (let i = 0; i < 5; i++) {
        A[5][i] = (alphas[i] / (1 - alphas[i]));
      }
      // En la última fila: sum RMS_i = Py/Px => sum [alpha_i/((1-alpha_i)*Y)] X_i = Py/Px => linealizado con Y*:
      A[5] = [alphas[0]/(1-alphas[0]), alphas[1]/(1-alphas[1]), alphas[2]/(1-alphas[2]), alphas[3]/(1-alphas[3]), alphas[4]/(1-alphas[4]), -py/px];
      b[5] = 0;
      const sol6 = solveLinear(A, b);
      const detA = det(A);

      tableBox.innerHTML = `
        <table class="m2s-table">
          <thead>
            <tr><th>Clase</th><th>Ingreso Rᵢ</th><th>αᵢ (peso Y)</th><th>φᵢ (Lindahl)</th><th>Xᵢ (Samuelson)</th><th>γᵢ·Py (Equidad)</th><th>Xᵢ (Equidad)</th></tr>
          </thead>
          <tbody>
            ${names.map((nm, i) => `
              <tr>
                <td>${nm}</td><td>${fmt(R[i],0)}</td><td>${fmt(alphas[i],2)}</td>
                <td>${fmt(phi[i],2)}</td><td>${fmt(X_sam[i],1)}</td>
                <td>${fmt(tau[i],2)}</td><td>${fmt(X_eq[i],1)}</td>
              </tr>`).join('')}
            <tr class="is-highlight">
              <td>Total / Óptimo</td><td>${fmt(Rtot,0)}</td><td>—</td>
              <td>Σφᵢ = ${fmt(phi.reduce((s,v)=>s+v,0),2)}</td><td>Y* = ${fmt(Ystar,2)}</td>
              <td>Στᵢ = ${fmt(tau.reduce((s,v)=>s+v,0),2)}</td><td>Y* = ${fmt(Ystar,2)}</td>
            </tr>
          </tbody>
        </table>
      `;

      note.innerHTML = `<strong>Cramer 6×6 resuelto en vivo:</strong> det(A) = <strong>${fmt(detA, 2)}</strong>. El nivel óptimo de provisión pública es <strong>Y* = ${fmt(Ystar, 2)}</strong> unidades${sol6 ? ` (verificado por eliminación 6×6: Y = ${fmt(sol6[5], 2)})` : ''}. Observa cómo en Lindahl (φᵢ) cada clase paga según su valoración marginal, mientras que bajo Eficiencia + Equidad (γᵢ·Py) la carga se distribuye por capacidad de pago (Rᵢ / R_total).`;
    }

    update();
  }

  // =========================================================================
  // 4. SIMULADOR EXTERNALIDADES: TOBÓN & VASCO (Normas vs Tasas vs Mitigación)
  // =========================================================================
  function mountExternalidadesTobonVasco(root) {
    const state = { aDem: 100, bDem: 1, cMgBase: 20, dExt: 15, alpha: 0.4, beta: 0.8 };
    const wrap = h('div', 'm2s-wrap');
    wrap.appendChild(h('div', 'm2s-head',
      `<h4 class="m2s-title">Simulador: Externalidades y Tecnología de Mitigación (Tobón &amp; Vasco)</h4>
       <span class="m2s-badge">Clase 13 · Normas vs. Tasas</span>`
    ));

    const ctrls = h('div', 'm2s-controls');
    const grid = h('div', 'm2s-grid');
    const svgBox = h('div', 'm2s-svg-box');
    const tableBox = h('div', 'm2s-table-wrap');
    const note = h('div', 'm2s-note');
    grid.appendChild(svgBox);
    grid.appendChild(tableBox);
    wrap.appendChild(ctrls);
    wrap.appendChild(grid);
    wrap.appendChild(note);
    root.appendChild(wrap);

    const sliderSpecs = [
      { key: 'aDem', label: 'Intercepto BMg (demanda)', min: 60, max: 140, step: 5 },
      { key: 'cMgBase', label: 'CMg privado base', min: 5, max: 40, step: 5 },
      { key: 'dExt', label: 'Daño marginal externo (d)', min: 5, max: 40, step: 5 },
      { key: 'alpha', label: 'α (costo mitigación barata)', min: 0.1, max: 1.0, step: 0.05 },
      { key: 'beta', label: 'β (costo mitigación costosa)', min: 0.4, max: 2.0, step: 0.1 },
    ];

    sliderSpecs.forEach((sp) => {
      const box = h('div', 'm2s-ctrl');
      const lbl = h('label', '', `${sp.label} <span>${fmt(state[sp.key], 2)}</span>`);
      const inp = document.createElement('input');
      inp.type = 'range'; inp.min = sp.min; inp.max = sp.max; inp.step = sp.step; inp.value = state[sp.key];
      inp.addEventListener('input', () => {
        state[sp.key] = parseFloat(inp.value);
        lbl.querySelector('span').textContent = fmt(state[sp.key], 2);
        update();
      });
      box.appendChild(lbl);
      box.appendChild(inp);
      ctrls.appendChild(box);
    });

    function update() {
      const { aDem, bDem, cMgBase, dExt, alpha, beta } = state;
      const qMerc = Math.max(0, (aDem - cMgBase) / bDem);
      const qSoc = Math.max(0, (aDem - (cMgBase + dExt)) / bDem);
      const tPigou = dExt;
      const pie = 0.5 * (qMerc - qSoc) * dExt;

      // Tecnología de mitigación Tobón & Vasco: C_D = alpha * q^2 => CMg_D = 2*alpha*q
      // C_C = beta * q^2 => CMg_C = 2*beta*q (con salto en umbral q_umbral)
      const qUmbral = Math.round(qSoc * 0.65);

      const maxQ = Math.max(100, qMerc * 1.15);
      const maxP = Math.max(110, aDem * 1.05);
      const { svg, px, py } = createSvgFrame(480, 350, 0, maxQ, 0, maxP, 'Cantidad (Q)', 'Precio / Costo Marginal ($)');

      // Triángulo PIE
      svg.appendChild(svgEl('polygon', {
        points: `${px(qSoc)},${py(aDem - bDem * qSoc)} ${px(qMerc)},${py(cMgBase)} ${px(qMerc)},${py(cMgBase + dExt)}`,
        fill: 'rgba(225, 29, 72, 0.20)', stroke: 'none',
      }));

      // BMg (Demanda)
      svg.appendChild(svgEl('line', {
        x1: px(0), y1: py(aDem), x2: px(aDem / bDem), y2: py(0),
        stroke: '#0284c7', 'stroke-width': 2.4,
      }));
      // CMg Privado
      svg.appendChild(svgEl('line', {
        x1: px(0), y1: py(cMgBase), x2: px(maxQ), y2: py(cMgBase),
        stroke: '#f59e0b', 'stroke-width': 2.2,
      }));
      // CMg Social (Privado + dExt)
      svg.appendChild(svgEl('line', {
        x1: px(0), y1: py(cMgBase + dExt), x2: px(maxQ), y2: py(cMgBase + dExt),
        stroke: 'var(--color-accent, #84cc16)', 'stroke-width': 2.4,
      }));
      // Curva con salto tecnológico Tobón & Vasco
      const cmgD_umbral = 2 * alpha * qUmbral;
      const cmgC_umbral = 2 * beta * qUmbral;
      const cmgC_end = Math.min(maxP, 2 * beta * maxQ);
      svg.appendChild(svgEl('polyline', {
        points: `${px(0)},${py(0)} ${px(qUmbral)},${py(cmgD_umbral)} ${px(qUmbral)},${py(Math.min(maxP, cmgC_umbral))} ${px(maxQ)},${py(cmgC_end)}`,
        fill: 'none', stroke: '#a855f7', 'stroke-width': 2, 'stroke-dasharray': '6,4',
      }));

      // Puntos de equilibrio
      svg.appendChild(svgEl('circle', { cx: px(qMerc), cy: py(cMgBase), r: 5.5, fill: '#f59e0b' }));
      svg.appendChild(svgEl('circle', { cx: px(qSoc), cy: py(cMgBase + dExt), r: 6, fill: 'var(--color-accent, #84cc16)' }));

      svgBox.innerHTML = '';
      svgBox.appendChild(svg);

      const recFiscal = tPigou * qSoc;
      tableBox.innerHTML = `
        <table class="m2s-table">
          <thead><tr><th>Régimen</th><th>Cantidad Q</th><th>Precio</th><th>Impuesto / Norma</th><th>Efecto Bienestar</th></tr></thead>
          <tbody>
            <tr><td>Mercado libre (Laissez-faire)</td><td>${fmt(qMerc,1)}</td><td>${fmt(cMgBase,1)}</td><td>t = 0</td><td>PIE = -${fmt(pie,1)}</td></tr>
            <tr class="is-highlight"><td>Impuesto Pigouviano (t*)</td><td>${fmt(qSoc,1)}</td><td>${fmt(cMgBase + dExt,1)}</td><td>t* = ${fmt(tPigou,1)}</td><td>Recaudo = ${fmt(recFiscal,1)}</td></tr>
            <tr><td>Norma Comando y Control</td><td>${fmt(qSoc,1)}</td><td>${fmt(cMgBase + dExt,1)}</td><td>Tope Q = ${fmt(qSoc,1)}</td><td>Recaudo = 0 (renta a firma)</td></tr>
            <tr><td>Mitigación (α vs. β)</td><td>Umbral ${qUmbral}</td><td>—</td><td>Salto: ${fmt(cmgC_umbral - cmgD_umbral,1)}</td><td>2αQ vs 2βQ</td></tr>
          </tbody>
        </table>
      `;

      note.innerHTML = `<strong>Lectura comparativa:</strong> Sin regulación se sobreproduce en <strong>${fmt(qMerc - qSoc, 1)}</strong> unidades, generando una pérdida irrecuperable de <strong>${fmt(pie, 1)}</strong>. Tanto el impuesto pigouviano <strong>t* = ${fmt(tPigou, 1)}</strong> como la norma <strong>Q ≤ ${fmt(qSoc, 1)}</strong> alcanzan el óptimo social, pero el impuesto recauda <strong>${fmt(recFiscal, 1)}</strong> para el Estado y respeta la heterogeneidad de costos (2αQ frente a 2βQ).`;
    }

    update();
  }

  class Micro2Sim extends HTMLElement {
    connectedCallback() {
      injectStyles();
      if (this.dataset.mounted) return;
      this.dataset.mounted = '1';
      const model = this.getAttribute('model') || 'robinson-viernes';
      if (model === 'robinson-viernes') mountRobinsonViernes(this);
      else if (model === 'bienes-publicos-2agentes') mountPublicos2Agentes(this);
      else if (model === 'bienes-publicos-5clases') mountPublicos5Clases(this);
      else if (model === 'externalidades-tobon-vasco') mountExternalidadesTobonVasco(this);
    }
  }

  if (!customElements.get('micro2-sim')) {
    customElements.define('micro2-sim', Micro2Sim);
  }
})();
