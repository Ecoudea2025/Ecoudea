/**
 * Ecoudea Eco-Lab — Modelos Económicos y Estadísticos Multi-Eje (UMD: navegador + Node).
 * Cada modelo define:
 *   - defaults, sliders (rangos amplios), presets
 *   - solve(params): equilibrio completo unificado
 *   - buildPanels(state, baseState, layout): devuelve array de paneles con curvas, puntos, guias y etiquetas
 *   - stats(state, baseState): tabla en vivo de variables de equilibrio + delta
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.EcoLabModels = factory();
    if (typeof root.dispatchEvent === 'function' && typeof root.CustomEvent === 'function') {
      root.dispatchEvent(new root.CustomEvent('eco-lab:models-ready'));
    }
  }
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  const C = {
    primary: 'var(--color-accent-ink, #84cc16)',
    secondary: 'var(--color-secondary-hover, #069a7e)',
    macro: '#0284c7',
    amber: '#d97706',
    violet: '#7c3aed',
    rose: '#e11d48',
    muted: 'var(--color-text-muted, #94a3a8)',
    text: 'var(--color-text, #e8f0e8)',
  };

  function bisect(fn, lo, hi, iters = 42) {
    let a = lo, b = hi;
    let fa = fn(a), fb = fn(b);
    if (fa * fb > 0) {
      return Math.abs(fa) < Math.abs(fb) ? a : b;
    }
    for (let i = 0; i < iters; i++) {
      const m = 0.5 * (a + b);
      const fm = fn(m);
      if (fa * fm <= 0) { b = m; fb = fm; }
      else { a = m; fa = fm; }
    }
    return 0.5 * (a + b);
  }

  function linspace(min, max, n) {
    const out = new Array(n);
    const step = (max - min) / (n - 1);
    for (let i = 0; i < n; i++) out[i] = min + i * step;
    return out;
  }

  function erf(x) {
    const sign = x >= 0 ? 1 : -1;
    const ax = Math.abs(x);
    const t = 1 / (1 + 0.3275911 * ax);
    const y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-ax * ax);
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

  // =========================================================================
  // 1. EQUILIBRIO GENERAL INTERTEMPORAL (Williamson — Clases 18 y 19)
  // =========================================================================
  const EQUILIBRIO_GENERAL = {
    id: 'equilibrio-general',
    title: 'Equilibrio General Intertemporal (Modelo de Williamson)',
    caption: 'Ejes acoplados: el mercado de trabajo (N, W) determina el empleo N*, la función de producción (N, Y) lo traduce en producto Ys(r), y el cruce con Yd(r) = C₁ + I₁ + G₁ fija r* simultáneamente.',
    defaultLayout: 'L',
    supportedLayouts: ['L', '3', 'overview'],
    defaults: { z1: 1.80, z2: 1.80, G1: 2.20, K1: 4.50, delta: 0.12, beta: 0.90 },
    sliders: [
      { key: 'z1', label: 'PTF presente (z₁)', min: 1.0, max: 3.0, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'z2', label: 'PTF futura (z₂)', min: 1.0, max: 3.0, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'G1', label: 'Gasto público (G₁)', min: 0.5, max: 6.0, step: 0.10, fmt: (v) => v.toFixed(2) },
      { key: 'K1', label: 'Capital inicial (K₁)', min: 2.0, max: 8.0, step: 0.15, fmt: (v) => v.toFixed(2) },
      { key: 'delta', label: 'Depreciación / Costos (δ)', min: 0.04, max: 0.30, step: 0.01, fmt: (v) => (v * 100).toFixed(0) + '%' },
      { key: 'beta', label: 'Factor paciencia (β)', min: 0.70, max: 0.98, step: 0.01, fmt: (v) => v.toFixed(2) },
    ],
    presets: [
      { label: 'Base', params: { z1: 1.80, z2: 1.80, G1: 2.20, K1: 4.50, delta: 0.12, beta: 0.90 } },
      { label: 'Boom PTF (z₁ ↑)', params: { z1: 2.65, z2: 1.80, G1: 2.20, K1: 4.50, delta: 0.12, beta: 0.90 } },
      { label: 'Expectativa (z₂ ↑)', params: { z1: 1.80, z2: 2.75, G1: 2.20, K1: 4.50, delta: 0.12, beta: 0.90 } },
      { label: 'Expansión fiscal (G₁ ↑)', params: { z1: 1.80, z2: 1.80, G1: 5.20, K1: 4.50, delta: 0.12, beta: 0.90 } },
      { label: 'Alza costos (δ ↑)', params: { z1: 1.80, z2: 1.80, G1: 2.20, K1: 4.50, delta: 0.26, beta: 0.90 } },
    ],
    solve(p) {
      const alpha = 0.33;
      const h = 10.0;
      const cw = 1.65;

      const Wd = (N) => (1 - alpha) * p.z1 * Math.pow(p.K1, alpha) * Math.pow(Math.max(N, 0.15), -alpha);
      const Ws = (N, r) => (cw / (Math.pow(1 + r, 1.35) * Math.pow(p.beta, 0.8))) * (N / Math.max(h - N, 0.25));
      const prod = (N) => p.z1 * Math.pow(p.K1, alpha) * Math.pow(Math.max(N, 0.01), 1 - alpha);

      const laborEq = (r) => {
        const N = bisect((n) => Wd(n) - Ws(n, r), 0.3, h - 0.35);
        const W = Wd(N);
        const Y = prod(N);
        return { N, W, Y };
      };

      const invDemand = (r) => {
        const N2 = 5.5;
        const K2 = Math.pow((alpha * p.z2) / Math.max(r + p.delta, 0.03), 1 / (1 - alpha)) * N2 * 0.48;
        return K2 - (1 - p.delta) * p.K1 * 0.65;
      };

      const consDemand = (r, Y1) => {
        const Y2 = p.z2 * Math.pow(p.K1, alpha) * Math.pow(5.5, 1 - alpha);
        const wealth = Math.max(1.0, Y1 - p.G1 + (Y2 - p.G1 * 0.8) / (1 + r));
        const sigma = 1.65;
        const mpc = 1 / (1 + Math.pow(p.beta, sigma) * Math.pow(1 + r, sigma - 1));
        return mpc * wealth;
      };

      const YdFn = (r) => {
        const { Y } = laborEq(r);
        return consDemand(r, Y) + invDemand(r) + p.G1;
      };
      const YsFn = (r) => laborEq(r).Y;

      const rStar = bisect((r) => YdFn(r) - YsFn(r), -0.02, 0.55);
      const lab = laborEq(rStar);
      const I1 = invDemand(rStar);
      const C1 = consDemand(rStar, lab.Y);
      const S1 = lab.Y - C1 - p.G1;
      const Y2 = p.z2 * Math.pow(p.K1, alpha) * Math.pow(5.5, 1 - alpha);
      const C2 = (lab.Y - p.G1 - C1) * (1 + rStar) + (Y2 - p.G1 * 0.8);

      return {
        p, alpha, h, rStar, NStar: lab.N, WStar: lab.W, YStar: lab.Y,
        C1, C2: Math.max(0.5, C2), I1, S1,
        Wd, Ws, prod, laborEq, invDemand, consDemand, YdFn, YsFn,
      };
    },
    buildPanels(st, base, layout) {
      const Ngrid = linspace(0.45, 9.2, 150);
      const rgrid = linspace(-0.02, 0.50, 75);
      const maxW = Math.max(5.5, Math.ceil(Math.max(st.WStar * 1.55, base.WStar * 1.55, st.Wd(1.3) * 1.05) * 2) / 2);
      const maxY = Math.max(18, Math.ceil(Math.max(st.prod(9.2), base.prod(9.2), st.YdFn(0), base.YdFn(0)) * 1.1));

      const panelLabor = {
        id: 'labor',
        title: '1. Mercado de Trabajo (N, W)',
        domain: { xmin: 0, xmax: 10.5, ymin: 0, ymax: maxW, xlabel: 'Trabajo (N)', ylabel: 'Salario real (W)' },
        curves: [
          { id: 'Nd0', pts: Ngrid.map((n) => [n, base.Wd(n)]), color: C.muted, dashed: true, width: 1.6, ghost: true },
          { id: 'Ns0', pts: Ngrid.map((n) => [n, base.Ws(n, base.rStar)]), color: C.muted, dashed: true, width: 1.6, ghost: true },
          { id: 'Nd', pts: Ngrid.map((n) => [n, st.Wd(n)]), color: C.macro, width: 2.8, label: 'Nd (PMgN)', linkVar: 'N' },
          { id: 'Ns', pts: Ngrid.map((n) => [n, st.Ws(n, st.rStar)]), color: C.primary, width: 2.8, label: 'Ns(r*)', linkVar: 'N' },
        ],
        guides: [
          { x1: st.NStar, y1: 0, x2: st.NStar, y2: st.WStar, color: C.amber, linkVar: 'N' },
          { x1: 0, y1: st.WStar, x2: st.NStar, y2: st.WStar, color: C.muted },
        ],
        points: [
          { x: base.NStar, y: base.WStar, color: C.muted, label: 'E₀', r: 5, ghost: true },
          { x: st.NStar, y: st.WStar, color: C.amber, label: 'E*', r: 6.5, priority: 10 },
        ],
        labels: [
          { x: st.NStar, y: maxW * 0.05, text: `N*=${st.NStar.toFixed(1)}`, color: C.amber, anchor: 'middle', priority: 8 },
          { x: 0.55, y: st.WStar, text: `W*=${st.WStar.toFixed(2)}`, color: C.text, anchor: 'start', priority: 7 },
        ],
      };

      const panelProd = {
        id: 'prod',
        title: '2. Función de Producción Y = z₁F(K₁, N)',
        domain: { xmin: 0, xmax: 10.5, ymin: 0, ymax: maxY, xlabel: 'Trabajo (N)', ylabel: 'Producto (Y₁)' },
        curves: [
          { id: 'F0', pts: Ngrid.map((n) => [n, base.prod(n)]), color: C.muted, dashed: true, width: 1.6, ghost: true },
          { id: 'F1', pts: Ngrid.map((n) => [n, st.prod(n)]), color: C.violet, width: 2.8, label: 'z₁F(K₁,N)', linkVar: 'Y' },
        ],
        guides: [
          { x1: st.NStar, y1: 0, x2: st.NStar, y2: st.YStar, color: C.amber, linkVar: 'N' },
          { x1: 0, y1: st.YStar, x2: st.NStar, y2: st.YStar, color: C.secondary, linkVar: 'Y' },
        ],
        points: [
          { x: base.NStar, y: base.YStar, color: C.muted, label: 'P₀', r: 5, ghost: true },
          { x: st.NStar, y: st.YStar, color: C.secondary, label: 'P*', r: 6.5, priority: 10 },
        ],
        labels: [
          { x: st.NStar, y: maxY * 0.05, text: `N*=${st.NStar.toFixed(1)}`, color: C.amber, anchor: 'middle', priority: 8 },
          { x: 0.65, y: st.YStar, text: `Y*=${st.YStar.toFixed(1)}`, color: C.secondary, anchor: 'start', priority: 8 },
        ],
      };

      const panelGoods = {
        id: 'goods',
        title: '3. Mercado de Bienes (r, Y): Ys(r) vs Yd(r)',
        domain: { xmin: -0.02, xmax: 0.50, ymin: 0, ymax: maxY, xlabel: 'Tasa real (r)', ylabel: 'Producto / Demanda (Y)', xfmt: (v) => (v * 100).toFixed(0) + '%' },
        curves: [
          { id: 'Ys0', pts: rgrid.map((r) => [r, base.YsFn(r)]), color: C.muted, dashed: true, width: 1.6, ghost: true },
          { id: 'Yd0', pts: rgrid.map((r) => [r, base.YdFn(r)]), color: C.muted, dashed: true, width: 1.6, ghost: true },
          { id: 'Ys', pts: rgrid.map((r) => [r, st.YsFn(r)]), color: C.primary, width: 2.8, label: 'Ys(r)', linkVar: 'Y' },
          { id: 'Yd', pts: rgrid.map((r) => [r, st.YdFn(r)]), color: C.rose, width: 2.8, label: 'Yd(r)=C+I+G', linkVar: 'Y' },
        ],
        guides: [
          { x1: st.rStar, y1: 0, x2: st.rStar, y2: st.YStar, color: C.macro, linkVar: 'r' },
          { x1: -0.02, y1: st.YStar, x2: st.rStar, y2: st.YStar, color: C.secondary, linkVar: 'Y' },
        ],
        points: [
          { x: base.rStar, y: base.YStar, color: C.muted, label: 'EG₀', r: 5, ghost: true },
          { x: st.rStar, y: st.YStar, color: C.macro, label: 'EG*', r: 6.5, priority: 10 },
        ],
        labels: [
          { x: st.rStar, y: maxY * 0.05, text: `r*=${(st.rStar * 100).toFixed(1)}%`, color: C.macro, anchor: 'middle', priority: 9 },
        ],
      };

      if (layout !== 'overview') {
        return [panelLabor, panelGoods, panelProd];
      }

      // Paneles adicionales para Vista General 2x3 de TODOS los óptimos
      const c1grid = linspace(0.4, 14.5, 110);
      const wealth = st.C1 + st.C2 / (1 + st.rStar);
      const uVal = Math.log(st.C1) + st.p.beta * Math.log(st.C2);
      const panelFisher = {
        id: 'fisher',
        title: '4. Óptimo Consumidor (C₁, C₂)',
        domain: { xmin: 0, xmax: 15, ymin: 0, ymax: 15, xlabel: 'Consumo C₁', ylabel: 'Consumo C₂' },
        curves: [
          { id: 'bc', pts: c1grid.map((c) => [c, (wealth - c) * (1 + st.rStar)]).filter(([, c2]) => c2 >= 0 && c2 <= 15), color: C.primary, width: 2.6, label: 'Restricción' },
          { id: 'indiff', pts: c1grid.map((c) => [c, Math.exp((uVal - Math.log(c)) / st.p.beta)]).filter(([, c2]) => c2 > 0 && c2 <= 15), color: C.macro, width: 2.4, label: 'U*' },
        ],
        guides: [
          { x1: st.C1, y1: 0, x2: st.C1, y2: st.C2, color: C.muted },
        ],
        points: [
          { x: base.C1, y: base.C2, color: C.muted, label: 'C₀', r: 5, ghost: true },
          { x: st.C1, y: st.C2, color: C.amber, label: 'C*', r: 6, priority: 10 },
        ],
        labels: [],
      };

      const panelInvest = {
        id: 'invest',
        title: '5. Demanda de Inversión I₁(r)',
        domain: { xmin: -0.02, xmax: 0.50, ymin: 0, ymax: 9, xlabel: 'Tasa real (r)', ylabel: 'Inversión (I₁)', xfmt: (v) => (v * 100).toFixed(0) + '%' },
        curves: [
          { id: 'I0', pts: rgrid.map((r) => [r, base.invDemand(r)]), color: C.muted, dashed: true, width: 1.6, ghost: true },
          { id: 'I1', pts: rgrid.map((r) => [r, st.invDemand(r)]), color: C.amber, width: 2.8, label: 'I₁(r)' },
        ],
        guides: [
          { x1: st.rStar, y1: 0, x2: st.rStar, y2: st.I1, color: C.macro, linkVar: 'r' },
        ],
        points: [
          { x: base.rStar, y: base.I1, color: C.muted, label: 'I₀', r: 5, ghost: true },
          { x: st.rStar, y: st.I1, color: C.amber, label: 'I*', r: 6, priority: 10 },
        ],
        labels: [],
      };

      const panelLoanable = {
        id: 'loanable',
        title: '6. Fondos Prestables (S₁ vs I₁)',
        domain: { xmin: -0.02, xmax: 0.50, ymin: -2, ymax: 9, xlabel: 'Tasa real (r)', ylabel: 'S₁ / I₁', xfmt: (v) => (v * 100).toFixed(0) + '%' },
        curves: [
          { id: 'S1', pts: rgrid.map((r) => [r, st.YsFn(r) - st.consDemand(r, st.YsFn(r)) - st.p.G1]), color: C.secondary, width: 2.8, label: 'S₁(r)' },
          { id: 'I1', pts: rgrid.map((r) => [r, st.invDemand(r)]), color: C.amber, width: 2.8, label: 'I₁(r)' },
        ],
        guides: [
          { x1: st.rStar, y1: -2, x2: st.rStar, y2: st.I1, color: C.macro, linkVar: 'r' },
        ],
        points: [
          { x: st.rStar, y: st.I1, color: C.macro, label: 'S=I', r: 6, priority: 10 },
        ],
        labels: [],
      };

      return [panelLabor, panelGoods, panelProd, panelFisher, panelInvest, panelLoanable];
    },
    stats(st, base) {
      const fmtDelta = (v, v0, s = 2, mul = 1, suf = '') => {
        const d = (v - v0) * mul;
        const sign = d > 0.005 ? '▲ +' : d < -0.005 ? '▼ ' : '';
        return { val: (v * mul).toFixed(s) + suf, delta: sign ? `${sign}${d.toFixed(s)}${suf}` : '=' };
      };
      return [
        { k: 'Tasa real r*', ...fmtDelta(st.rStar, base.rStar, 1, 100, '%') },
        { k: 'Salario W*', ...fmtDelta(st.WStar, base.WStar, 2) },
        { k: 'Empleo N*', ...fmtDelta(st.NStar, base.NStar, 2) },
        { k: 'Producto Y*', ...fmtDelta(st.YStar, base.YStar, 2) },
        { k: 'Consumo C₁*', ...fmtDelta(st.C1, base.C1, 2) },
        { k: 'Inversión I₁*', ...fmtDelta(st.I1, base.I1, 2) },
      ];
    },
  };

  // =========================================================================
  // 2. INVERSIÓN, CAPITAL ÓPTIMO Y q DE TOBIN (Clases 11–14)
  // =========================================================================
  const INVERSION_TOBIN = {
    id: 'inversion-tobin',
    title: 'Inversión Óptima, Costo de Uso y q de Tobin',
    caption: 'Panel 1: el capital óptimo K* iguala PMgK con r + δ. Panel 2: demanda de inversión I(r). Panel 3: q marginal determina inversión neta con costos convexos C(I).',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { r: 0.08, A2: 2.20, delta: 0.10, chi: 0.35, K1: 4.50 },
    sliders: [
      { key: 'r', label: 'Tasa real (r)', min: 0.01, max: 0.35, step: 0.01, fmt: (v) => (v * 100).toFixed(0) + '%' },
      { key: 'A2', label: 'Productividad futura (A₂)', min: 1.0, max: 3.8, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'delta', label: 'Depreciación (δ)', min: 0.03, max: 0.25, step: 0.01, fmt: (v) => (v * 100).toFixed(0) + '%' },
      { key: 'chi', label: 'Costo ajuste (χ)', min: 0.10, max: 1.00, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'K1', label: 'Capital inicial (K₁)', min: 2.0, max: 9.0, step: 0.25, fmt: (v) => v.toFixed(2) },
    ],
    presets: [
      { label: 'Base', params: { r: 0.08, A2: 2.20, delta: 0.10, chi: 0.35, K1: 4.50 } },
      { label: 'Boom A₂ ↑', params: { r: 0.08, A2: 3.30, delta: 0.10, chi: 0.35, K1: 4.50 } },
      { label: 'Alza tasas r ↑', params: { r: 0.26, A2: 2.20, delta: 0.10, chi: 0.35, K1: 4.50 } },
      { label: 'Fricción alta χ ↑', params: { r: 0.08, A2: 2.80, delta: 0.10, chi: 0.85, K1: 4.50 } },
    ],
    solve(p) {
      const alpha = 0.38;
      const pmgk = (K, A = p.A2) => alpha * A * Math.pow(Math.max(K, 0.3), alpha - 1) * 0.55;
      const kStarFn = (r, A = p.A2) => Math.pow((alpha * A * 0.55) / Math.max(r + p.delta, 0.03), 1 / (1 - alpha));
      const KStar = kStarFn(p.r);
      const userCost = p.r + p.delta;
      const Igap = KStar - (1 - p.delta) * p.K1;
      const qStar = 1 + p.chi * Math.max(-2.5, Math.min(4.5, Igap * 0.45));
      const Iopt = (qStar - 1) / p.chi;
      return { p, pmgk, kStarFn, KStar, userCost, Igap, qStar, Iopt };
    },
    buildPanels(st, base) {
      const rgrid = linspace(0.01, 0.35, 70);
      const maxK = Math.max(12, Math.ceil(Math.max(st.KStar, base.KStar) * 1.35));
      const Kgrid = linspace(0.6, maxK, 140);
      const maxUC = Math.max(0.70, Math.ceil(Math.max(st.userCost * 1.4, st.pmgk(1.2) * 1.05) * 20) / 20);
      const minI = Math.min(-3, Math.floor(st.kStarFn(0.35) - (1 - st.p.delta) * st.p.K1 - 1));
      const maxI = Math.max(8, Math.ceil(st.kStarFn(0.01) - (1 - st.p.delta) * st.p.K1 + 1));
      const minQ = Math.min(0.2, Math.floor((1 - st.p.chi * 3) * 10) / 10);
      const maxQ = Math.max(2.6, Math.ceil((1 + st.p.chi * 5) * 1.1 * 10) / 10);
      const Igrid = linspace(-3, 5, 90);
      return [
        {
          id: 'kstar',
          title: '1. Capital Óptimo: PMgK = r + δ',
          domain: { xmin: 0, xmax: maxK, ymin: 0, ymax: maxUC, xlabel: 'Capital (K₂)', ylabel: 'PMgK / Costo de uso' },
          curves: [
            { id: 'pmg0', pts: Kgrid.map((k) => [k, base.pmgk(k)]), color: C.muted, dashed: true, width: 1.6, ghost: true },
            { id: 'pmg', pts: Kgrid.map((k) => [k, st.pmgk(k)]), color: C.macro, width: 2.8, label: 'PMgK(A₂)' },
            { id: 'uc', pts: [[0, st.userCost], [maxK, st.userCost]], color: C.rose, width: 2.4 },
          ],
          guides: [{ x1: st.KStar, y1: 0, x2: st.KStar, y2: st.userCost, color: C.amber }],
          points: [
            { x: base.KStar, y: base.userCost, color: C.muted, label: 'K₀*', r: 5, ghost: true },
            { x: st.KStar, y: st.userCost, color: C.amber, label: 'K*', r: 6.5, priority: 10 },
          ],
          labels: [
            { x: maxK * 0.06, y: st.userCost + maxUC * 0.05, text: 'r + δ', color: C.rose, anchor: 'start', priority: 6 },
            { x: st.KStar, y: maxUC * 0.06, text: `K*=${st.KStar.toFixed(1)}`, color: C.amber, anchor: 'middle', priority: 8 },
          ],
        },
        {
          id: 'invr',
          title: '2. Demanda de Inversión I₁(r)',
          domain: { xmin: 0, xmax: 0.36, ymin: minI, ymax: maxI, xlabel: 'Tasa real (r)', ylabel: 'Inversión (I₁)', xfmt: (v) => (v * 100).toFixed(0) + '%' },
          curves: [
            { id: 'i0', pts: rgrid.map((r) => [r, base.kStarFn(r) - (1 - base.p.delta) * base.p.K1]), color: C.muted, dashed: true, width: 1.6, ghost: true },
            { id: 'i1', pts: rgrid.map((r) => [r, st.kStarFn(r) - (1 - st.p.delta) * st.p.K1]), color: C.primary, width: 2.8, label: 'I₁(r)' },
          ],
          guides: [{ x1: st.p.r, y1: minI, x2: st.p.r, y2: st.Igap, color: C.macro }],
          points: [
            { x: base.p.r, y: base.Igap, color: C.muted, label: 'I₀', r: 5, ghost: true },
            { x: st.p.r, y: st.Igap, color: C.macro, label: 'I*', r: 6.5, priority: 10 },
          ],
          labels: [],
        },
        {
          id: 'qtobin',
          title: '3. q de Tobin: q = 1 + χ·I',
          domain: { xmin: -3, xmax: 5, ymin: minQ, ymax: maxQ, xlabel: 'Inversión (I)', ylabel: 'q marginal' },
          curves: [
            { id: 'qone', pts: [[-3, 1], [5, 1]], color: C.muted, dashed: true, width: 1.4, label: 'q = 1' },
            { id: 'q0', pts: Igrid.map((I) => [I, 1 + base.p.chi * I]), color: C.muted, dashed: true, width: 1.6, ghost: true },
            { id: 'q1', pts: Igrid.map((I) => [I, 1 + st.p.chi * I]), color: C.violet, width: 2.8, label: 'q(I)' },
          ],
          guides: [{ x1: st.Iopt, y1: minQ, x2: st.Iopt, y2: st.qStar, color: C.violet }],
          points: [
            { x: base.Iopt, y: base.qStar, color: C.muted, label: 'q₀', r: 5, ghost: true },
            { x: st.Iopt, y: st.qStar, color: C.violet, label: 'q*', r: 6.5, priority: 10 },
          ],
          labels: [],
        },
      ];
    },
    stats(st, base) {
      return [
        { k: 'Capital K*', val: st.KStar.toFixed(2), delta: (st.KStar - base.KStar).toFixed(2) },
        { k: 'Costo r + δ', val: (st.userCost * 100).toFixed(1) + '%', delta: ((st.userCost - base.userCost) * 100).toFixed(1) + '%' },
        { k: 'Inversión I*', val: st.Igap.toFixed(2), delta: (st.Igap - base.Igap).toFixed(2) },
        { k: 'q de Tobin', val: st.qStar.toFixed(2), delta: (st.qStar - base.qStar).toFixed(2) },
      ];
    },
  };

  // =========================================================================
  // 3. CONSUMIDOR INTERTEMPORAL DE FISHER (Clase 03)
  // =========================================================================
  const FISHER = {
    id: 'fisher-intertemporal',
    title: 'Consumidor Intertemporal de Fisher (3 Vistas)',
    caption: 'Panel 1: restricción pivota en W y alcanza tangencia real (RMS = 1+r). Panel 2: consumo óptimo C₁(r). Panel 3: ahorro S₁(r) = Y₁ − C₁.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { r: 0.15, y1: 6.0, y2: 4.5, beta: 0.90 },
    sliders: [
      { key: 'r', label: 'Tasa real (r)', min: -0.05, max: 0.80, step: 0.01, fmt: (v) => (v * 100).toFixed(0) + '%' },
      { key: 'y1', label: 'Dotación Y₁', min: 1.5, max: 11.0, step: 0.2, fmt: (v) => v.toFixed(1) },
      { key: 'y2', label: 'Dotación Y₂', min: 1.5, max: 11.0, step: 0.2, fmt: (v) => v.toFixed(1) },
      { key: 'beta', label: 'Paciencia (β)', min: 0.55, max: 0.99, step: 0.01, fmt: (v) => v.toFixed(2) },
    ],
    presets: [
      { label: 'Base', params: { r: 0.15, y1: 6.0, y2: 4.5, beta: 0.90 } },
      { label: 'Alza fuerte r ↑', params: { r: 0.65, y1: 6.0, y2: 4.5, beta: 0.90 } },
      { label: 'Ingreso transitorio Y₁ ↑', params: { r: 0.15, y1: 9.8, y2: 4.5, beta: 0.90 } },
      { label: 'Impaciente β ↓', params: { r: 0.15, y1: 6.0, y2: 4.5, beta: 0.60 } },
    ],
    solve(p) {
      const c1At = (r) => {
        const w = p.y1 + p.y2 / (1 + r);
        return w / (1 + p.beta);
      };
      const c2At = (r) => p.beta * (1 + r) * c1At(r);
      const C1 = c1At(p.r);
      const C2 = c2At(p.r);
      const S1 = p.y1 - C1;
      const W = p.y1 + p.y2 / (1 + p.r);
      const U = Math.log(Math.max(C1, 0.1)) + p.beta * Math.log(Math.max(C2, 0.1));
      return { p, C1, C2, S1, W, U, c1At, c2At };
    },
    buildPanels(st, base) {
      const maxX = Math.max(18, Math.ceil(Math.max(st.W, base.W, st.C1 * 1.35) + 1));
      const maxY = Math.max(18, Math.ceil(Math.max(st.W * (1 + st.p.r), base.W * (1 + base.p.r), st.C2 * 1.35) + 1));
      const cgrid = linspace(0.3, maxX, 160);
      const rgrid = linspace(-0.05, 0.80, 75);
      const minC1 = Math.min(2, Math.floor(st.c1At(0.80) * 0.85));
      const maxC1 = Math.max(12, Math.ceil(st.c1At(-0.05) * 1.12));
      const minS1 = Math.min(-4, Math.floor(st.p.y1 - st.c1At(-0.05) - 0.8));
      const maxS1 = Math.max(5, Math.ceil(st.p.y1 - st.c1At(0.80) + 0.8));
      return [
        {
          id: 'plano',
          title: '1. Plano (C₁, C₂) y Tangencia',
          domain: { xmin: 0, xmax: maxX, ymin: 0, ymax: maxY, xlabel: 'Consumo C₁', ylabel: 'Consumo C₂' },
          curves: [
            { id: 'bc0', pts: cgrid.map((c) => [c, (base.W - c) * (1 + base.p.r)]), color: C.muted, dashed: true, width: 1.6, ghost: true },
            { id: 'bc1', pts: cgrid.map((c) => [c, (st.W - c) * (1 + st.p.r)]), color: C.primary, width: 2.8, label: 'RP' },
            { id: 'u1', pts: cgrid.map((c) => [c, Math.exp((st.U - Math.log(c)) / st.p.beta)]), color: C.macro, width: 2.4, label: 'U*' },
          ],
          guides: [{ x1: st.C1, y1: 0, x2: st.C1, y2: st.C2, color: C.muted }],
          points: [
            { x: st.p.y1, y: st.p.y2, color: C.amber, label: 'W', r: 6, priority: 9 },
            { x: base.C1, y: base.C2, color: C.muted, label: 'E₀', r: 5, ghost: true },
            { x: st.C1, y: st.C2, color: C.macro, label: 'E*', r: 6.5, priority: 10 },
          ],
          labels: [],
        },
        {
          id: 'c1r',
          title: '2. Consumo Presente C₁(r)',
          domain: { xmin: -0.05, xmax: 0.80, ymin: minC1, ymax: maxC1, xlabel: 'Tasa real (r)', ylabel: 'Consumo C₁', xfmt: (v) => (v * 100).toFixed(0) + '%' },
          curves: [
            { id: 'c0', pts: rgrid.map((r) => [r, base.c1At(r)]), color: C.muted, dashed: true, width: 1.6, ghost: true },
            { id: 'c1', pts: rgrid.map((r) => [r, st.c1At(r)]), color: C.macro, width: 2.8, label: 'C₁(r)' },
          ],
          guides: [{ x1: st.p.r, y1: minC1, x2: st.p.r, y2: st.C1, color: C.macro }],
          points: [{ x: st.p.r, y: st.C1, color: C.macro, label: 'C₁*', r: 6, priority: 10 }],
          labels: [],
        },
        {
          id: 's1r',
          title: '3. Ahorro / Préstamo S₁(r)',
          domain: { xmin: -0.05, xmax: 0.80, ymin: minS1, ymax: maxS1, xlabel: 'Tasa real (r)', ylabel: 'Ahorro S₁', xfmt: (v) => (v * 100).toFixed(0) + '%' },
          curves: [
            { id: 'zero', pts: [[-0.05, 0], [0.80, 0]], color: C.muted, dashed: true, width: 1.3 },
            { id: 's1', pts: rgrid.map((r) => [r, st.p.y1 - st.c1At(r)]), color: C.secondary, width: 2.8, label: 'S₁(r)' },
          ],
          guides: [{ x1: st.p.r, y1: minS1, x2: st.p.r, y2: st.S1, color: C.secondary }],
          points: [{ x: st.p.r, y: st.S1, color: C.secondary, label: st.S1 >= 0 ? 'Acreedor' : 'Deudor', r: 6, priority: 10 }],
          labels: [],
        },
      ];
    },
    stats(st, base) {
      return [
        { k: 'Consumo C₁*', val: st.C1.toFixed(2), delta: (st.C1 - base.C1).toFixed(2) },
        { k: 'Consumo C₂*', val: st.C2.toFixed(2), delta: (st.C2 - base.C2).toFixed(2) },
        { k: 'Ahorro S₁*', val: st.S1.toFixed(2), delta: (st.S1 - base.S1).toFixed(2) },
        { k: 'Posición', val: st.S1 >= 0 ? 'Ahorrador' : 'Prestatario', delta: '' },
      ];
    },
  };

  // =========================================================================
  // 4. SOSTENIBILIDAD DE LA DEUDA / PIB (Clase 16)
  // =========================================================================
  const DEUDA = {
    id: 'deuda-sostenibilidad',
    title: 'Dinámica Deuda / PIB y Sostenibilidad Fiscal',
    caption: 'b_{t+1} = [(1+r)/(1+g)] b_t − s. Observa cuándo la bola de nieve (r > g) hace divergir la deuda y qué superávit primario s* la estabiliza.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { b0: 0.60, r: 0.06, g: 0.03, s: 0.01 },
    sliders: [
      { key: 'b0', label: 'Deuda inicial (b₀)', min: 0.20, max: 1.40, step: 0.05, fmt: (v) => (v * 100).toFixed(0) + '% PIB' },
      { key: 'r', label: 'Tasa real deuda (r)', min: 0.01, max: 0.12, step: 0.005, fmt: (v) => (v * 100).toFixed(1) + '%' },
      { key: 'g', label: 'Crecimiento PIB (g)', min: -0.02, max: 0.09, step: 0.005, fmt: (v) => (v * 100).toFixed(1) + '%' },
      { key: 's', label: 'Superávit primario (s)', min: -0.05, max: 0.08, step: 0.005, fmt: (v) => (v * 100).toFixed(1) + '% PIB' },
    ],
    presets: [
      { label: 'Base', params: { b0: 0.60, r: 0.06, g: 0.03, s: 0.01 } },
      { label: 'Explosiva (r > g)', params: { b0: 0.85, r: 0.09, g: 0.01, s: -0.02 } },
      { label: 'Consolidación (s ↑)', params: { b0: 0.85, r: 0.06, g: 0.03, s: 0.045 } },
      { label: 'Crecimiento alto (g > r)', params: { b0: 0.85, r: 0.03, g: 0.06, s: 0.00 } },
    ],
    solve(p) {
      const factor = (1 + p.r) / (1 + p.g);
      const traj = [];
      let b = p.b0;
      for (let t = 0; t <= 20; t++) {
        traj.push([t, Math.max(0, Math.min(2.6, b))]);
        b = factor * b - p.s;
      }
      const sReq = ((p.r - p.g) / (1 + p.g)) * p.b0;
      const bStar = Math.abs(factor - 1) > 1e-4 ? p.s / (factor - 1) : p.b0;
      return { p, factor, traj, sReq, bStar, b20: traj[20][1] };
    },
    buildPanels(st, base) {
      const bgrid = linspace(0, 1.8, 50);
      const maxB = Math.max(2.2, Math.ceil(Math.max(st.b20, base.b20, st.p.b0) * 1.18 * 10) / 10);
      const maxPhase = Math.max(2.0, Math.ceil(Math.max(st.p.b0, st.factor * st.p.b0 - st.p.s) * 1.25 * 10) / 10);
      const maxGap = Math.max(0.14, Math.ceil(Math.max(Math.abs(st.sReq), Math.abs(st.p.s), Math.abs(((st.p.r - st.p.g) / (1 + st.p.g)) * 1.6)) * 1.15 * 100) / 100);
      return [
        {
          id: 'traj',
          title: '1. Trayectoria Deuda/PIB (20 años)',
          domain: { xmin: 0, xmax: 20, ymin: 0, ymax: maxB, xlabel: 'Años (t)', ylabel: 'Deuda / PIB (b_t)', yfmt: (v) => (v * 100).toFixed(0) + '%' },
          curves: [
            { id: 't0', pts: base.traj, color: C.muted, dashed: true, width: 1.6, ghost: true },
            { id: 't1', pts: st.traj, color: st.b20 > st.p.b0 + 0.05 ? C.rose : C.primary, width: 2.8, label: 'b_t' },
          ],
          guides: [],
          points: [{ x: 20, y: st.b20, color: st.b20 > st.p.b0 + 0.05 ? C.rose : C.primary, label: `${(st.b20 * 100).toFixed(0)}%`, r: 6, priority: 10 }],
          labels: [],
        },
        {
          id: 'phase',
          title: '2. Diagrama de Fase (b_t, b_{t+1})',
          domain: { xmin: 0, xmax: maxPhase, ymin: 0, ymax: maxPhase, xlabel: 'b_t', ylabel: 'b_{t+1}', xfmt: (v) => (v * 100).toFixed(0) + '%', yfmt: (v) => (v * 100).toFixed(0) + '%' },
          curves: [
            { id: 'd45', pts: [[0, 0], [maxPhase, maxPhase]], color: C.muted, dashed: true, width: 1.5, label: '45°' },
            { id: 'map', pts: linspace(0, maxPhase, 50).map((b) => [b, st.factor * b - st.p.s]), color: C.macro, width: 2.8, label: 'b_{t+1}' },
          ],
          guides: [],
          points: [{ x: st.p.b0, y: st.factor * st.p.b0 - st.p.s, color: C.amber, label: 'b₀', r: 6, priority: 10 }],
          labels: [],
        },
        {
          id: 'gap',
          title: '3. Carga (r−g)b₀ vs Superávit s',
          domain: { xmin: 0, xmax: 1.6, ymin: -0.06, ymax: maxGap, xlabel: 'Deuda (b)', ylabel: 'Flujo (% PIB)', xfmt: (v) => (v * 100).toFixed(0) + '%', yfmt: (v) => (v * 100).toFixed(1) + '%' },
          curves: [
            { id: 'snow', pts: bgrid.filter((b) => b <= 1.6).map((b) => [b, ((st.p.r - st.p.g) / (1 + st.p.g)) * b]), color: C.rose, width: 2.6, label: 'Carga (r−g)b' },
            { id: 'sup', pts: [[0, st.p.s], [1.6, st.p.s]], color: C.secondary, width: 2.6, label: 'Superávit s' },
          ],
          guides: [{ x1: st.p.b0, y1: -0.06, x2: st.p.b0, y2: st.sReq, color: C.amber }],
          points: [{ x: st.p.b0, y: st.sReq, color: C.amber, label: 's req', r: 6, priority: 10 }],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Brecha (r − g)', val: ((st.p.r - st.p.g) * 100).toFixed(1) + '%', delta: st.p.r > st.p.g ? 'Bola de nieve' : 'Favorable' },
        { k: 'Superávit req. s*', val: (st.sReq * 100).toFixed(2) + '%', delta: '' },
        { k: 'Deuda año 20', val: (st.b20 * 100).toFixed(0) + '%', delta: st.p.s >= st.sReq ? 'Sostenible' : 'Divergente' },
      ];
    },
  };

  // =========================================================================
  // 5. HIPÓTESIS Y POTENCIA ESTADÍSTICA (Estadística II)
  // =========================================================================
  const HIPOTESIS = {
    id: 'hipotesis-potencia',
    title: 'Contraste de Hipótesis, Error α/β y Potencia',
    caption: 'Panel 1: H₀ y H₁ con región crítica y potencia (1−β). Panel 2: potencia en función de n. Panel 3: potencia según tamaño del efecto.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { alpha: 0.05, n: 36, diff: 0.45 },
    sliders: [
      { key: 'alpha', label: 'Significancia (α)', min: 0.01, max: 0.15, step: 0.01, fmt: (v) => (v * 100).toFixed(0) + '%' },
      { key: 'n', label: 'Muestra (n)', min: 10, max: 180, step: 2, fmt: (v) => String(Math.round(v)) },
      { key: 'diff', label: 'Efecto (μ₁ − μ₀)', min: 0.10, max: 1.00, step: 0.05, fmt: (v) => v.toFixed(2) },
    ],
    presets: [
      { label: 'Base', params: { alpha: 0.05, n: 36, diff: 0.45 } },
      { label: 'Muestra grande (n ↑)', params: { alpha: 0.05, n: 140, diff: 0.45 } },
      { label: 'Estricto (α = 1%)', params: { alpha: 0.01, n: 36, diff: 0.45 } },
    ],
    solve(p) {
      const se = 1 / Math.sqrt(p.n);
      const zCrit = normPpf(1 - p.alpha);
      const xCrit = zCrit * se;
      const beta = normCdf(xCrit, p.diff, se);
      const power = 1 - beta;
      return { p, se, xCrit, beta, power };
    },
    buildPanels(st) {
      const peak = normPdf(0, 0, st.se);
      const ymaxDist = Math.max(4.5, Math.ceil(peak * 1.18 * 10) / 10);
      const xminDist = Math.min(-0.6, Number((-3.6 * st.se).toFixed(2)));
      const xmaxDist = Math.max(1.35, Number((st.p.diff + 3.6 * st.se).toFixed(2)));
      const xgrid = linspace(xminDist, xmaxDist, 280);
      const ngrid = linspace(10, 180, 75);
      const dgrid = linspace(0.05, 1.0, 75);
      return [
        {
          id: 'dist',
          title: '1. Distribuciones H₀ y H₁',
          domain: { xmin: xminDist, xmax: xmaxDist, ymin: 0, ymax: ymaxDist, xlabel: 'Media muestral', ylabel: 'Densidad' },
          curves: [
            { id: 'h0', pts: xgrid.map((x) => [x, normPdf(x, 0, st.se)]), color: C.muted, width: 2.4, label: 'H₀' },
            { id: 'h1', pts: xgrid.map((x) => [x, normPdf(x, st.p.diff, st.se)]), color: C.macro, width: 2.8, label: 'H₁' },
          ],
          guides: [{ x1: st.xCrit, y1: 0, x2: st.xCrit, y2: ymaxDist * 0.94, color: C.rose }],
          points: [],
          labels: [{ x: st.xCrit + (xmaxDist - xminDist) * 0.02, y: ymaxDist * 0.86, text: `x_c=${st.xCrit.toFixed(2)}`, color: C.rose, anchor: 'start', priority: 10 }],
        },
        {
          id: 'pown',
          title: '2. Potencia vs Tamaño n',
          domain: { xmin: 10, xmax: 180, ymin: 0, ymax: 1.05, xlabel: 'Muestra (n)', ylabel: 'Potencia (1−β)', yfmt: (v) => (v * 100).toFixed(0) + '%' },
          curves: [
            { id: 'p80', pts: [[10, 0.8], [180, 0.8]], color: C.muted, dashed: true, width: 1.4, label: '80%' },
            { id: 'pn', pts: ngrid.map((n) => { const se = 1 / Math.sqrt(n); const xc = normPpf(1 - st.p.alpha) * se; return [n, 1 - normCdf(xc, st.p.diff, se)]; }), color: C.primary, width: 2.8, label: '1−β(n)' },
          ],
          guides: [{ x1: st.p.n, y1: 0, x2: st.p.n, y2: st.power, color: C.amber }],
          points: [{ x: st.p.n, y: st.power, color: C.amber, label: `${(st.power * 100).toFixed(0)}%`, r: 6, priority: 10 }],
          labels: [],
        },
        {
          id: 'powd',
          title: '3. Potencia vs Efecto (μ₁−μ₀)',
          domain: { xmin: 0.05, xmax: 1.0, ymin: 0, ymax: 1.05, xlabel: 'Efecto', ylabel: 'Potencia (1−β)', yfmt: (v) => (v * 100).toFixed(0) + '%' },
          curves: [
            { id: 'pd', pts: dgrid.map((d) => [d, 1 - normCdf(st.xCrit, d, st.se)]), color: C.violet, width: 2.8, label: '1−β(δ)' },
          ],
          guides: [{ x1: st.p.diff, y1: 0, x2: st.p.diff, y2: st.power, color: C.violet }],
          points: [{ x: st.p.diff, y: st.power, color: C.violet, label: `${(st.power * 100).toFixed(0)}%`, r: 6, priority: 10 }],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Error Tipo I (α)', val: (st.p.alpha * 100).toFixed(0) + '%', delta: '' },
        { k: 'Error Tipo II (β)', val: (st.beta * 100).toFixed(1) + '%', delta: '' },
        { k: 'Potencia (1−β)', val: (st.power * 100).toFixed(1) + '%', delta: st.power >= 0.8 ? 'Óptima ≥80%' : 'Baja' },
      ];
    },
  };

  // =========================================================================
  // 5b. REGRESIÓN LINEAL SIMPLE: MCO, BANDAS IC/IP, RESIDUALES Y R²
  // =========================================================================
  // Secuencia determinista de pares (u_x, z_eps) para que los sliders sean suaves
  const REG_SEED = (() => {
    const arr = [];
    let s = 42197;
    const next = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
    for (let i = 0; i < 80; i++) {
      const ux = 1.5 + 8.5 * ((i + 0.3 + 0.4 * next()) / 80);
      const u1 = Math.max(1e-9, next());
      const u2 = next();
      const z = Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2);
      arr.push([ux, z]);
    }
    return arr;
  })();

  const REGRESION_LINEAL = {
    id: 'regresion-lineal',
    title: 'Regresión Lineal Simple: MCO, Bandas IC/IP y Residuales',
    caption: 'Panel 1: nube de puntos, recta MCO, banda de confianza (media) y banda de predicción (nueva obs.). Panel 2: residuales eᵢ vs. ŷᵢ. Panel 3: R² en función de la dispersión σ.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { b1: 2.0, sigma: 1.5, n: 30, x0: 8.5 },
    sliders: [
      { key: 'b1', label: 'Pendiente (β₁)', min: -2.0, max: 4.0, step: 0.2, fmt: (v) => v.toFixed(1) },
      { key: 'sigma', label: 'Error (σ)', min: 0.5, max: 5.0, step: 0.25, fmt: (v) => v.toFixed(2) },
      { key: 'n', label: 'Muestra (n)', min: 15, max: 80, step: 5, fmt: (v) => String(Math.round(v)) },
      { key: 'x0', label: 'Punto x₀', min: 2.0, max: 10.0, step: 0.5, fmt: (v) => v.toFixed(1) },
    ],
    presets: [
      { label: 'Base (ajuste fuerte)', params: { b1: 2.0, sigma: 1.5, n: 30, x0: 8.5 } },
      { label: 'Alta dispersión (σ ↑)', params: { b1: 2.0, sigma: 4.5, n: 30, x0: 8.5 } },
      { label: 'Pendiente nula (β₁ = 0)', params: { b1: 0.0, sigma: 2.0, n: 30, x0: 8.5 } },
      { label: 'Muestra grande (n = 80)', params: { b1: 2.0, sigma: 1.5, n: 80, x0: 8.5 } },
    ],
    solve(p) {
      const n = Math.round(p.n);
      const b0True = 6.0;
      const pts = [];
      let sx = 0, sy = 0;
      for (let i = 0; i < n; i++) {
        const [x, z] = REG_SEED[i];
        const y = b0True + p.b1 * x + p.sigma * z;
        pts.push([x, y]);
        sx += x; sy += y;
      }
      const xbar = sx / n, ybar = sy / n;
      let Sxx = 0, Sxy = 0, Syy = 0;
      for (let i = 0; i < n; i++) {
        const dx = pts[i][0] - xbar;
        const dy = pts[i][1] - ybar;
        Sxx += dx * dx;
        Sxy += dx * dy;
        Syy += dy * dy;
      }
      const b1Hat = Sxy / Sxx;
      const b0Hat = ybar - b1Hat * xbar;
      const resids = pts.map(([x, y]) => {
        const yh = b0Hat + b1Hat * x;
        return [yh, y - yh];
      });
      const SCE = resids.reduce((acc, [, e]) => acc + e * e, 0);
      const SCR = Math.max(0, Syy - SCE);
      const R2 = Syy > 0 ? SCR / Syy : 0;
      const s2 = SCE / (n - 2);
      const se = Math.sqrt(s2);
      const seB1 = Math.sqrt(s2 / Sxx);
      const tB1 = seB1 > 0 ? b1Hat / seB1 : 0;
      // Aproximación t_{0.025, df} = 1.96 + 2.37/df
      const df = n - 2;
      const tCrit = 1.96 + 2.37 / df + 2.8 / (df * df);
      const y0Hat = b0Hat + b1Hat * p.x0;
      const h0 = 1 / n + Math.pow(p.x0 - xbar, 2) / Sxx;
      const halfIC = tCrit * se * Math.sqrt(h0);
      const halfIP = tCrit * se * Math.sqrt(1 + h0);
      return { p, n, pts, resids, xbar, ybar, Sxx, b0Hat, b1Hat, SCE, Syy, R2, se, tB1, tCrit, y0Hat, halfIC, halfIP };
    },
    buildPanels(st) {
      const xgrid = linspace(1.2, 10.3, 90);
      const df = st.n - 2;
      const tCrit = st.tCrit;
      const icLo = [], icHi = [], ipLo = [], ipHi = [];
      for (const x of xgrid) {
        const yh = st.b0Hat + st.b1Hat * x;
        const h = 1 / st.n + Math.pow(x - st.xbar, 2) / st.Sxx;
        const dIC = tCrit * st.se * Math.sqrt(h);
        const dIP = tCrit * st.se * Math.sqrt(1 + h);
        icLo.push([x, yh - dIC]);
        icHi.push([x, yh + dIC]);
        ipLo.push([x, yh - dIP]);
        ipHi.push([x, yh + dIP]);
      }
      const ysAll = st.pts.map(([, y]) => y).concat(ipLo.map(([, y]) => y), ipHi.map(([, y]) => y));
      const ymin1 = Math.floor(Math.min(...ysAll) - 1);
      const ymax1 = Math.ceil(Math.max(...ysAll) + 1);

      const xhVals = st.resids.map(([yh]) => yh);
      const xmin2 = Math.floor(Math.min(...xhVals) - 1);
      const xmax2 = Math.ceil(Math.max(...xhVals) + 1);
      const eMax = Math.max(3.5, Math.ceil(Math.max(...st.resids.map(([, e]) => Math.abs(e)), 2.2 * st.se) + 0.5));

      const sgrid = linspace(0.5, 5.0, 50);
      const r2Curve = sgrid.map((sig) => {
        const varX = st.Sxx / st.n;
        const r2th = (st.b1Hat * st.b1Hat * varX) / (st.b1Hat * st.b1Hat * varX + sig * sig + 1e-9);
        return [sig, r2th];
      });

      return [
        {
          id: 'rls-fit',
          title: '1. Recta MCO, IC (media) e IP (predicción)',
          domain: { xmin: 1.0, xmax: 10.5, ymin: ymin1, ymax: ymax1, xlabel: 'X', ylabel: 'Y' },
          curves: [
            { id: 'reg', pts: [[1.2, st.b0Hat + st.b1Hat * 1.2], [10.3, st.b0Hat + st.b1Hat * 10.3]], color: C.primary, width: 2.8, label: 'ŷ MCO' },
            { id: 'ic-hi', pts: icHi, color: C.macro, width: 1.6, label: 'IC 95%' },
            { id: 'ic-lo', pts: icLo, color: C.macro, width: 1.6 },
            { id: 'ip-hi', pts: ipHi, color: C.amber, width: 1.5, dashed: true, label: 'IP 95%' },
            { id: 'ip-lo', pts: ipLo, color: C.amber, width: 1.5, dashed: true },
          ],
          guides: [{ x1: st.p.x0, y1: st.y0Hat - st.halfIP, x2: st.p.x0, y2: st.y0Hat + st.halfIP, color: C.rose }],
          points: st.pts.map(([x, y]) => ({ x, y, color: C.muted, r: 3.3, ghost: true })).concat([
            { x: st.p.x0, y: st.y0Hat, color: C.rose, label: `ŷ(${st.p.x0.toFixed(1)})=${st.y0Hat.toFixed(1)}`, r: 6, priority: 10 },
          ]),
          labels: [],
        },
        {
          id: 'rls-resid',
          title: '2. Diagnóstico de Residuales (eᵢ vs. ŷᵢ)',
          domain: { xmin: xmin2, xmax: xmax2, ymin: -eMax, ymax: eMax, xlabel: 'Ajustado (ŷᵢ)', ylabel: 'Residual (eᵢ)' },
          curves: [
            { id: 'zero', pts: [[xmin2, 0], [xmax2, 0]], color: C.primary, width: 2.0, label: 'e = 0' },
            { id: 's2p', pts: [[xmin2, 2 * st.se], [xmax2, 2 * st.se]], color: C.rose, width: 1.4, dashed: true, label: '±2σ̂ₑ' },
            { id: 's2m', pts: [[xmin2, -2 * st.se], [xmax2, -2 * st.se]], color: C.rose, width: 1.4, dashed: true },
          ],
          guides: [],
          points: st.resids.map(([yh, e]) => ({ x: yh, y: e, color: C.secondary, r: 3.8 })),
          labels: [],
        },
        {
          id: 'rls-r2',
          title: '3. Bondad de Ajuste (R²) vs. Dispersión σ',
          domain: { xmin: 0.4, xmax: 5.1, ymin: 0, ymax: 1.05, xlabel: 'Desviación del error (σ)', ylabel: 'R²', yfmt: (v) => (v * 100).toFixed(0) + '%' },
          curves: [
            { id: 'r2c', pts: r2Curve, color: C.violet, width: 2.6, label: 'R²(σ)' },
            { id: 'r80', pts: [[0.4, 0.8], [5.1, 0.8]], color: C.muted, width: 1.3, dashed: true, label: '80%' },
          ],
          guides: [{ x1: st.p.sigma, y1: 0, x2: st.p.sigma, y2: st.R2, color: C.violet }],
          points: [{ x: st.p.sigma, y: st.R2, color: C.violet, label: `R²=${(st.R2 * 100).toFixed(1)}%`, r: 6, priority: 10 }],
          labels: [],
        },
      ];
    },
    stats(st) {
      const sig = Math.abs(st.tB1) > st.tCrit;
      return [
        { k: 'Recta MCO (ŷ)', val: `${st.b0Hat.toFixed(2)} + ${st.b1Hat.toFixed(2)}x`, delta: `σ̂ₑ = ${st.se.toFixed(2)}` },
        { k: 'R² y Estadístico t(β₁)', val: `R²=${(st.R2 * 100).toFixed(1)}% | t=${st.tB1.toFixed(2)}`, delta: sig ? 'Rechaza H₀: β₁=0' : 'No rechaza H₀' },
        { k: `En x₀=${st.p.x0.toFixed(1)}: IC vs IP`, val: `ŷ₀=${st.y0Hat.toFixed(2)}`, delta: `±${st.halfIC.toFixed(2)} (IC) vs ±${st.halfIP.toFixed(2)} (IP)` },
      ];
    },
  };

  // =========================================================================
  // 6. OFERTA Y DEMANDA DE TRABAJO (Clase 19)
  // =========================================================================
  const MERCADO_LABORAL = {
    id: 'mercado-laboral',
    title: 'Oferta y Demanda de Trabajo (Sustitución Intertemporal del Ocio)',
    caption: 'Panel 1: cruce entre Nd(W; z₁, K₁) y Ns(W; r, β). Panel 2: al subir r, la sustitución intertemporal del ocio aumenta el empleo N*(r). Panel 3: efecto sobre el producto Y₁ = z₁F(K₁, N*).',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { r: 0.12, z1: 1.80, K1: 4.50, beta: 0.90, h: 10.0 },
    sliders: [
      { key: 'r', label: 'Tasa interés real (r)', min: -0.05, max: 0.60, step: 0.01, fmt: (v) => (v * 100).toFixed(0) + '%' },
      { key: 'z1', label: 'PTF (z₁)', min: 1.0, max: 3.2, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'K1', label: 'Capital (K₁)', min: 2.0, max: 8.5, step: 0.15, fmt: (v) => v.toFixed(2) },
      { key: 'beta', label: 'Paciencia (β)', min: 0.65, max: 0.98, step: 0.01, fmt: (v) => v.toFixed(2) },
      { key: 'h', label: 'Tiempo total (h)', min: 7.5, max: 12.5, step: 0.25, fmt: (v) => v.toFixed(1) },
    ],
    presets: [
      { label: 'Base', params: { r: 0.12, z1: 1.80, K1: 4.50, beta: 0.90, h: 10.0 } },
      { label: 'Alza fuerte r ↑', params: { r: 0.50, z1: 1.80, K1: 4.50, beta: 0.90, h: 10.0 } },
      { label: 'Boom PTF (z₁ ↑)', params: { r: 0.12, z1: 2.85, K1: 4.50, beta: 0.90, h: 10.0 } },
      { label: 'Más capital (K₁ ↑)', params: { r: 0.12, z1: 1.80, K1: 7.80, beta: 0.90, h: 10.0 } },
    ],
    solve(p) {
      const alpha = 0.33;
      const cw = 1.65;
      const Wd = (N) => (1 - alpha) * p.z1 * Math.pow(p.K1, alpha) * Math.pow(Math.max(N, 0.15), -alpha);
      const Ws = (N, r = p.r) => (cw / (Math.pow(1 + r, 1.35) * Math.pow(p.beta, 0.8))) * (N / Math.max(p.h - N, 0.25));
      const prod = (N) => p.z1 * Math.pow(p.K1, alpha) * Math.pow(Math.max(N, 0.01), 1 - alpha);
      const eqAtR = (r) => {
        const N = bisect((n) => Wd(n) - Ws(n, r), 0.3, p.h - 0.35);
        return { N, W: Wd(N), Y: prod(N) };
      };
      const eq = eqAtR(p.r);
      return { p, NStar: eq.N, WStar: eq.W, YStar: eq.Y, Wd, Ws, prod, eqAtR };
    },
    buildPanels(st, base) {
      const maxN = Math.max(13, Math.ceil(Math.max(st.p.h, base.p.h) + 1.5));
      const Ngrid = linspace(0.45, Math.min(maxN - 0.6, st.p.h - 0.45), 140);
      const Nbase = linspace(0.45, Math.min(maxN - 0.6, base.p.h - 0.45), 120);
      const rgrid = linspace(-0.05, 0.60, 60);
      const maxW = Math.max(6.2, Math.ceil(Math.max(st.WStar * 1.65, base.WStar * 1.65, st.Wd(1.3) * 1.05) * 2) / 2);
      const maxNr = Math.max(10.5, Math.ceil(Math.max(st.p.h, base.p.h) + 0.5));
      const maxY = Math.max(20, Math.ceil(Math.max(st.prod(st.p.h - 0.45), base.prod(base.p.h - 0.45)) * 1.1));
      return [
        {
          id: 'labor',
          title: '1. Oferta y Demanda de Trabajo (N, W)',
          domain: { xmin: 0, xmax: maxN, ymin: 0, ymax: maxW, xlabel: 'Trabajo (N)', ylabel: 'Salario real (W)' },
          curves: [
            { id: 'nd0', pts: Nbase.map((n) => [n, base.Wd(n)]), color: C.muted, dashed: true, width: 1.5, ghost: true },
            { id: 'ns0', pts: Nbase.map((n) => [n, base.Ws(n)]), color: C.muted, dashed: true, width: 1.5, ghost: true },
            { id: 'nd', pts: Ngrid.map((n) => [n, st.Wd(n)]), color: C.macro, width: 2.8, label: 'Nd (PMgN)', linkVar: 'N' },
            { id: 'ns', pts: Ngrid.map((n) => [n, st.Ws(n)]), color: C.primary, width: 2.8, label: 'Ns(r)', linkVar: 'N' },
          ],
          guides: [
            { x1: st.NStar, y1: 0, x2: st.NStar, y2: st.WStar, color: C.amber, linkVar: 'N' },
            { x1: 0, y1: st.WStar, x2: st.NStar, y2: st.WStar, color: C.muted },
          ],
          points: [
            { x: base.NStar, y: base.WStar, color: C.muted, label: 'E₀', r: 5, ghost: true },
            { x: st.NStar, y: st.WStar, color: C.amber, label: 'E*', r: 6.5, priority: 10 },
          ],
          labels: [
            { x: st.NStar, y: maxW * 0.05, text: `N*=${st.NStar.toFixed(1)}`, color: C.amber, anchor: 'middle', priority: 8 },
          ],
        },
        {
          id: 'nr',
          title: '2. Sustitución Intertemporal N*(r)',
          domain: { xmin: -0.05, xmax: 0.60, ymin: 2, ymax: maxNr, xlabel: 'Tasa real (r)', ylabel: 'Empleo (N*)', xfmt: (v) => (v * 100).toFixed(0) + '%' },
          curves: [
            { id: 'nr0', pts: rgrid.map((r) => [r, base.eqAtR(r).N]), color: C.muted, dashed: true, width: 1.5, ghost: true },
            { id: 'nr1', pts: rgrid.map((r) => [r, st.eqAtR(r).N]), color: C.secondary, width: 2.8, label: 'N*(r)', linkVar: 'N' },
          ],
          guides: [{ x1: st.p.r, y1: 2, x2: st.p.r, y2: st.NStar, color: C.amber, linkVar: 'N' }],
          points: [
            { x: base.p.r, y: base.NStar, color: C.muted, label: 'N₀*', r: 5, ghost: true },
            { x: st.p.r, y: st.NStar, color: C.amber, label: 'N*', r: 6.5, priority: 10 },
          ],
          labels: [],
        },
        {
          id: 'prod',
          title: '3. Producto Agregado Y₁(N)',
          domain: { xmin: 0, xmax: maxN, ymin: 0, ymax: maxY, xlabel: 'Trabajo (N)', ylabel: 'Producto (Y₁)' },
          curves: [
            { id: 'p0', pts: Nbase.map((n) => [n, base.prod(n)]), color: C.muted, dashed: true, width: 1.5, ghost: true },
            { id: 'p1', pts: Ngrid.map((n) => [n, st.prod(n)]), color: C.violet, width: 2.8, label: 'z₁F(K₁,N)', linkVar: 'Y' },
          ],
          guides: [
            { x1: st.NStar, y1: 0, x2: st.NStar, y2: st.YStar, color: C.amber, linkVar: 'N' },
            { x1: 0, y1: st.YStar, x2: st.NStar, y2: st.YStar, color: C.violet, linkVar: 'Y' },
          ],
          points: [
            { x: base.NStar, y: base.YStar, color: C.muted, label: 'Y₀', r: 5, ghost: true },
            { x: st.NStar, y: st.YStar, color: C.violet, label: 'Y*', r: 6.5, priority: 10 },
          ],
          labels: [],
        },
      ];
    },
    stats(st, base) {
      return [
        { k: 'Empleo N*', val: st.NStar.toFixed(2), delta: (st.NStar - base.NStar).toFixed(2) },
        { k: 'Salario real W*', val: st.WStar.toFixed(2), delta: (st.WStar - base.WStar).toFixed(2) },
        { k: 'Producto Y*', val: st.YStar.toFixed(2), delta: (st.YStar - base.YStar).toFixed(2) },
        { k: 'Ocio ℓ* = h − N*', val: (st.p.h - st.NStar).toFixed(2), delta: '' },
      ];
    },
  };

  // =========================================================================
  // 7. TRANSFORMACIONES DE FUNCIONES (Matemáticas I — Clase 05)
  // =========================================================================
  const TRANSFORMACIONES = {
    id: 'transformaciones-funciones',
    title: 'Transformaciones de Funciones: y = a·f(x − h) + k',
    caption: 'Explora en vivo cómo los parámetros (a, h, k) estiran, reflejan y trasladan el vértice de √x y x², comparando siempre contra la función base punteada.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { a: -2.0, h: 3.0, k: 2.0 },
    sliders: [
      { key: 'a', label: 'Escala / Reflexión (a)', min: -2.5, max: 2.5, step: 0.1, fmt: (v) => v.toFixed(1) },
      { key: 'h', label: 'Traslación horiz. (h)', min: -3.0, max: 4.5, step: 0.25, fmt: (v) => v.toFixed(2) },
      { key: 'k', label: 'Traslación vert. (k)', min: -3.0, max: 3.5, step: 0.25, fmt: (v) => v.toFixed(2) },
    ],
    presets: [
      { label: 'Base (a=1, h=0, k=0)', params: { a: 1.0, h: 0.0, k: 0.0 } },
      { label: 'Clase 05: 2−2√(x−3)', params: { a: -2.0, h: 3.0, k: 2.0 } },
      { label: 'Estiramiento (a=2.2)', params: { a: 2.2, h: -1.5, k: -1.0 } },
    ],
    solve(p) {
      const fSqrt = (x) => (x >= p.h ? p.k + p.a * Math.sqrt(x - p.h) : NaN);
      const fQuad = (x) => p.k + p.a * (x - p.h) * (x - p.h);
      const x1 = p.h + 1;
      const y1 = p.k + p.a;
      return { p, fSqrt, fQuad, x1, y1 };
    },
    buildPanels(st) {
      const xRoot = linspace(Math.max(-4, st.p.h), 9, 140);
      const xBaseRoot = linspace(0, 9, 100);
      const xQuad = linspace(-4, 7, 140);
      return [
        {
          id: 'raiz',
          title: '1. Radical: k + a·√(x − h)',
          domain: { xmin: -4, xmax: 9, ymin: -5, ymax: 6, xlabel: 'x', ylabel: 'y' },
          curves: [
            { id: 'rb', pts: xBaseRoot.map((x) => [x, Math.sqrt(x)]), color: C.muted, dashed: true, width: 1.6, ghost: true, label: '√x' },
            { id: 'rt', pts: xRoot.map((x) => [x, st.fSqrt(x)]), color: C.primary, width: 2.8, label: 'f(x)' },
          ],
          guides: [
            { x1: st.p.h, y1: -5, x2: st.p.h, y2: st.p.k, color: C.amber },
            { x1: -4, y1: st.p.k, x2: st.p.h, y2: st.p.k, color: C.amber },
          ],
          points: [
            { x: st.p.h, y: st.p.k, color: C.amber, label: `(${st.p.h.toFixed(1)}, ${st.p.k.toFixed(1)})`, r: 6.5, priority: 10 },
            { x: st.x1, y: st.y1, color: C.secondary, label: `f(h+1)`, r: 5 },
          ],
          labels: [],
        },
        {
          id: 'cuad',
          title: '2. Parábola: k + a·(x − h)²',
          domain: { xmin: -4, xmax: 7, ymin: -5, ymax: 6, xlabel: 'x', ylabel: 'y' },
          curves: [
            { id: 'qb', pts: xQuad.map((x) => [x, x * x]), color: C.muted, dashed: true, width: 1.6, ghost: true, label: 'x²' },
            { id: 'qt', pts: xQuad.map((x) => [x, st.fQuad(x)]), color: C.macro, width: 2.8, label: 'g(x)' },
          ],
          guides: [{ x1: st.p.h, y1: -5, x2: st.p.h, y2: 6, color: C.muted }],
          points: [{ x: st.p.h, y: st.p.k, color: C.amber, label: `V(${st.p.h.toFixed(1)}, ${st.p.k.toFixed(1)})`, r: 6.5, priority: 10 }],
          labels: [],
        },
        {
          id: 'corte',
          title: '3. Desplazamiento del Vértice',
          domain: { xmin: -4, xmax: 6, ymin: -4, ymax: 5, xlabel: 'Traslación h', ylabel: 'Traslación k' },
          curves: [],
          guides: [
            { x1: 0, y1: 0, x2: st.p.h, y2: 0, color: C.secondary },
            { x1: st.p.h, y1: 0, x2: st.p.h, y2: st.p.k, color: C.amber },
          ],
          points: [
            { x: 0, y: 0, color: C.muted, label: 'Origen (0,0)', r: 5, ghost: true },
            { x: st.p.h, y: st.p.k, color: C.amber, label: 'Nuevo vértice', r: 7, priority: 10 },
          ],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Vértice (h, k)', val: `(${st.p.h.toFixed(2)}, ${st.p.k.toFixed(2)})`, delta: '' },
        { k: 'Dominio √', val: `[${st.p.h.toFixed(2)}, ∞)`, delta: '' },
        { k: 'Orientación', val: st.p.a >= 0 ? 'Normal (a ≥ 0)' : 'Reflejada (a < 0)', delta: '' },
      ];
    },
  };

  // =========================================================================
  // 8. LÍMITES ε-δ Y EMPAREDADO (Matemáticas I — Clase 07)
  // =========================================================================
  const LIMITES_ED = {
    id: 'limites-epsilon-delta',
    title: 'Definición ε-δ de Límite y Teorema del Emparedado',
    caption: 'Ajusta ε para ver cómo se estrecha automáticamente δ = ε/m alrededor de a = 2, y verifica si el punto móvil x entra en la banda permitida (L − ε, L + ε).',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { eps: 0.80, x: 2.30, m: 1.50 },
    sliders: [
      { key: 'eps', label: 'Tolerancia (ε)', min: 0.15, max: 1.60, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'x', label: 'Punto móvil (x)', min: 0.60, max: 3.40, step: 0.02, fmt: (v) => v.toFixed(2) },
      { key: 'm', label: 'Pendiente (m)', min: 0.50, max: 2.50, step: 0.10, fmt: (v) => v.toFixed(2) },
    ],
    presets: [
      { label: 'Banda amplia (ε=1.2)', params: { eps: 1.20, x: 2.40, m: 1.50 } },
      { label: 'Banda estrecha (ε=0.3)', params: { eps: 0.30, x: 2.12, m: 1.50 } },
      { label: 'Fuera de δ', params: { eps: 0.45, x: 2.65, m: 1.50 } },
    ],
    solve(p) {
      const a = 2.0, L = 3.0;
      const delta = p.eps / p.m;
      const fx = L + p.m * (p.x - a);
      const err = Math.abs(fx - L);
      const dist = Math.abs(p.x - a);
      const inside = dist < delta && err < p.eps;
      return { p, a, L, delta, fx, err, dist, inside };
    },
    buildPanels(st) {
      const xg = linspace(0.2, 3.8, 100);
      const xemp = linspace(-1.2, 1.2, 220);
      const { a, L, delta } = st;
      return [
        {
          id: 'ed',
          title: '1. Banda ε-δ en f(x) = 3 + m(x − 2)',
          domain: { xmin: 0.2, xmax: 3.8, ymin: 0.5, ymax: 5.5, xlabel: 'x', ylabel: 'f(x)' },
          curves: [
            { id: 'fn', pts: xg.map((x) => [x, L + st.p.m * (x - a)]), color: C.primary, width: 2.8, label: 'f(x)' },
            { id: 'ephi', pts: [[0.2, L + st.p.eps], [3.8, L + st.p.eps]], color: C.rose, dashed: true, width: 1.5, label: 'L+ε' },
            { id: 'eplo', pts: [[0.2, L - st.p.eps], [3.8, L - st.p.eps]], color: C.rose, dashed: true, width: 1.5, label: 'L−ε' },
          ],
          guides: [
            { x1: a - delta, y1: 0.5, x2: a - delta, y2: 5.5, color: C.macro },
            { x1: a + delta, y1: 0.5, x2: a + delta, y2: 5.5, color: C.macro },
            { x1: st.p.x, y1: 0.5, x2: st.p.x, y2: st.fx, color: C.amber },
          ],
          points: [
            { x: a, y: L, color: C.muted, label: '(2, 3)', r: 5 },
            { x: st.p.x, y: st.fx, color: st.inside ? C.secondary : C.rose, label: st.inside ? 'Dentro' : 'Fuera', r: 6.5, priority: 10 },
          ],
          labels: [],
        },
        {
          id: 'err',
          title: '2. Error |f(x) − L| vs. |x − a|',
          domain: { xmin: 0, xmax: 1.6, ymin: 0, ymax: 2.5, xlabel: '|x − a|', ylabel: '|f(x) − L|' },
          curves: [
            { id: 'sl', pts: [[0, 0], [1.6, 1.6 * st.p.m]], color: C.primary, width: 2.6, label: 'm·|x−a|' },
            { id: 'eb', pts: [[0, st.p.eps], [1.6, st.p.eps]], color: C.rose, dashed: true, width: 1.6, label: 'ε' },
          ],
          guides: [{ x1: delta, y1: 0, x2: delta, y2: st.p.eps, color: C.macro }],
          points: [
            { x: delta, y: st.p.eps, color: C.macro, label: `δ=${delta.toFixed(2)}`, r: 5.5 },
            { x: st.dist, y: st.err, color: st.inside ? C.secondary : C.rose, label: 'x actual', r: 6.5, priority: 10 },
          ],
          labels: [],
        },
        {
          id: 'emp',
          title: '3. Emparedado: −x² ≤ x²·sen(1/x) ≤ x²',
          domain: { xmin: -1.2, xmax: 1.2, ymin: -1.3, ymax: 1.3, xlabel: 'x', ylabel: 'y' },
          curves: [
            { id: 'sup', pts: xemp.map((x) => [x, x * x]), color: C.macro, dashed: true, width: 1.8, label: '+x²' },
            { id: 'inf', pts: xemp.map((x) => [x, -x * x]), color: C.macro, dashed: true, width: 1.8, label: '−x²' },
            { id: 'mid', pts: xemp.map((x) => [x, Math.abs(x) < 1e-4 ? 0 : x * x * Math.sin(1 / x)]), color: C.amber, width: 2.2, label: 'x²sen(1/x)' },
          ],
          guides: [],
          points: [{ x: 0, y: 0, color: C.primary, label: 'Lím = 0', r: 6, priority: 10 }],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'δ = ε / m', val: st.delta.toFixed(3), delta: '' },
        { k: '|x − 2|', val: st.dist.toFixed(3), delta: st.dist < st.delta ? '< δ (OK)' : '≥ δ' },
        { k: '|f(x) − 3|', val: st.err.toFixed(3), delta: st.inside ? '< ε (Cumple)' : '≥ ε' },
      ];
    },
  };

  // =========================================================================
  // 9. SECANTE → TANGENTE Y CRITERIO DE DERIVADAS (Matemáticas I — Clases 08–09)
  // =========================================================================
  const DERIVADA_OPT = {
    id: 'derivada-optimizacion',
    title: 'Secante → Tangente y Criterio de 1ª y 2ª Derivada',
    caption: 'Mueve el punto a y encoge h → 0 para ver cómo la secante converge a la tangente en f(x) = x³ − 3x² − 9x + 2, mientras f′(x) y f″(x) revelan máximos, mínimos e inflexión.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { a: 0.50, h: 1.40 },
    sliders: [
      { key: 'a', label: 'Punto base (a)', min: -2.2, max: 4.2, step: 0.10, fmt: (v) => v.toFixed(2) },
      { key: 'h', label: 'Paso secante (h)', min: 0.05, max: 2.00, step: 0.05, fmt: (v) => v.toFixed(2) },
    ],
    presets: [
      { label: 'Secante amplia (h=1.4)', params: { a: 0.50, h: 1.40 } },
      { label: 'Límite tangente (h→0)', params: { a: 0.50, h: 0.05 } },
      { label: 'Máximo local (a=−1)', params: { a: -1.00, h: 0.05 } },
      { label: 'Inflexión (a=1)', params: { a: 1.00, h: 0.05 } },
      { label: 'Mínimo local (a=3)', params: { a: 3.00, h: 0.05 } },
    ],
    solve(p) {
      const f = (x) => x ** 3 - 3 * x ** 2 - 9 * x + 2;
      const fp = (x) => 3 * x ** 2 - 6 * x - 9;
      const fpp = (x) => 6 * x - 6;
      const fa = f(p.a);
      const fah = f(p.a + p.h);
      const mSec = (fah - fa) / p.h;
      const mTan = fp(p.a);
      const conc = fpp(p.a);
      return { p, f, fp, fpp, fa, fah, mSec, mTan, conc };
    },
    buildPanels(st) {
      const xg = linspace(-2.6, 4.6, 150);
      const { a, h } = st.p;
      const tanPts = linspace(a - 1.4, a + 1.4, 20).map((x) => [x, st.fa + st.mTan * (x - a)]);
      const secPts = linspace(a - 0.6, a + h + 0.6, 20).map((x) => [x, st.fa + st.mSec * (x - a)]);
      return [
        {
          id: 'fx',
          title: '1. f(x) = x³ − 3x² − 9x + 2',
          domain: { xmin: -2.6, xmax: 4.6, ymin: -28, ymax: 14, xlabel: 'x', ylabel: 'f(x)' },
          curves: [
            { id: 'f', pts: xg.map((x) => [x, st.f(x)]), color: C.primary, width: 2.8, label: 'f(x)' },
            { id: 'tan', pts: tanPts, color: C.rose, width: 2.2, label: 'Tangente' },
            { id: 'sec', pts: secPts, color: C.amber, dashed: true, width: 2.0, label: 'Secante' },
          ],
          guides: [{ x1: a, y1: -28, x2: a, y2: st.fa, color: C.muted }],
          points: [
            { x: a, y: st.fa, color: C.rose, label: `a=${a.toFixed(1)}`, r: 6.5, priority: 10 },
            { x: a + h, y: st.fah, color: C.amber, label: 'a+h', r: 5.5 },
          ],
          labels: [],
        },
        {
          id: 'fpx',
          title: '2. Primera Derivada f′(x)',
          domain: { xmin: -2.6, xmax: 4.6, ymin: -15, ymax: 30, xlabel: 'x', ylabel: 'f′(x)' },
          curves: [
            { id: 'z0', pts: [[-2.6, 0], [4.6, 0]], color: C.muted, dashed: true, width: 1.3 },
            { id: 'fp', pts: xg.map((x) => [x, st.fp(x)]), color: C.macro, width: 2.8, label: 'f′(x)' },
          ],
          guides: [{ x1: a, y1: -15, x2: a, y2: st.mTan, color: C.rose }],
          points: [
            { x: -1, y: 0, color: C.secondary, label: 'x=−1', r: 5 },
            { x: 3, y: 0, color: C.secondary, label: 'x=3', r: 5 },
            { x: a, y: st.mTan, color: C.rose, label: `f′=${st.mTan.toFixed(1)}`, r: 6.5, priority: 10 },
            { x: a, y: st.mSec, color: C.amber, label: `m_sec`, r: 5 },
          ],
          labels: [],
        },
        {
          id: 'fppx',
          title: '3. Segunda Derivada f″(x) = 6x − 6',
          domain: { xmin: -2.6, xmax: 4.6, ymin: -22, ymax: 22, xlabel: 'x', ylabel: 'f″(x)' },
          curves: [
            { id: 'z1', pts: [[-2.6, 0], [4.6, 0]], color: C.muted, dashed: true, width: 1.3 },
            { id: 'fpp', pts: xg.map((x) => [x, st.fpp(x)]), color: C.violet, width: 2.8, label: 'f″(x)' },
          ],
          guides: [{ x1: a, y1: 0, x2: a, y2: st.conc, color: C.violet }],
          points: [
            { x: 1, y: 0, color: C.amber, label: 'Inflexión (1,0)', r: 5.5 },
            { x: a, y: st.conc, color: C.violet, label: st.conc > 0 ? 'Cóncava ↑' : st.conc < 0 ? 'Cóncava ↓' : 'Inflexión', r: 6.5, priority: 10 },
          ],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Pend. secante', val: st.mSec.toFixed(2), delta: `Δ=${(st.mSec - st.mTan).toFixed(2)}` },
        { k: 'Derivada f′(a)', val: st.mTan.toFixed(2), delta: st.mTan > 0 ? 'Crece' : st.mTan < 0 ? 'Decrece' : 'Crítico' },
        { k: 'Concavidad f″(a)', val: st.conc.toFixed(2), delta: st.conc > 0 ? 'f″ > 0 (∪)' : st.conc < 0 ? 'f″ < 0 (∩)' : 'Inflexión' },
      ];
    },
  };

  // =========================================================================
  // 10. MÉTODO DE NEWTON-RAPHSON (Matemáticas II — Clase 01)
  // =========================================================================
  const NEWTON_RAPHSON = {
    id: 'newton-raphson',
    title: 'Método de Newton-Raphson: xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ)',
    caption: 'Explora cómo las rectas tangentes desde la conjetura inicial x₀ convergen cuadráticamente hacia la raíz de f(x) = x³ − x + k (o divergen cerca de f′(x) = 0).',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { x0: -1.50, k: 1.00 },
    sliders: [
      { key: 'x0', label: 'Conjetura inicial (x₀)', min: -2.2, max: 2.2, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'k', label: 'Parámetro (k)', min: -1.5, max: 2.0, step: 0.1, fmt: (v) => v.toFixed(2) },
    ],
    presets: [
      { label: 'Clase 01 (x₀=−1.5, k=1)', params: { x0: -1.50, k: 1.00 } },
      { label: 'Cerca del extremo (x₀=0.6)', params: { x0: 0.60, k: 1.00 } },
      { label: 'Tres raíces (k=0.2)', params: { x0: 1.30, k: 0.20 } },
    ],
    solve(p) {
      const f = (x) => x ** 3 - x + p.k;
      const fp = (x) => 3 * x ** 2 - 1;
      const iters = [p.x0];
      for (let i = 0; i < 4; i++) {
        const xn = iters[iters.length - 1];
        const d = fp(xn);
        if (Math.abs(d) < 1e-4) break;
        const next = xn - f(xn) / d;
        iters.push(Math.max(-5, Math.min(5, next)));
      }
      const xLast = iters[iters.length - 1];
      const err = iters.length >= 2 ? Math.abs(iters[iters.length - 1] - iters[iters.length - 2]) : NaN;
      return { p, f, fp, iters, xLast, err };
    },
    buildPanels(st) {
      const xg = linspace(-2.4, 2.4, 140);
      const tangents = [];
      const guides = [];
      const pts = [];
      const tanColors = [C.amber, C.rose, C.secondary];
      for (let i = 0; i < Math.min(3, st.iters.length - 1); i++) {
        const xn = st.iters[i];
        const xnext = st.iters[i + 1];
        const yn = st.f(xn);
        if (Math.abs(yn) <= 9 && Math.abs(xn) <= 2.4 && Math.abs(xnext) <= 2.4) {
          tangents.push({
            id: `tan${i}`,
            pts: [[xn, yn], [xnext, 0]],
            color: tanColors[i % tanColors.length],
            width: 2.0,
            label: i === 0 ? 'Tangente x₀' : undefined,
          });
          guides.push({ x1: xn, y1: 0, x2: xn, y2: yn, color: C.muted });
          pts.push({ x: xn, y: yn, color: tanColors[i % tanColors.length], label: `x${i}`, r: 5.5, priority: 9 - i });
        }
      }
      pts.push({ x: st.xLast, y: 0, color: C.macro, label: `x*≈${st.xLast.toFixed(3)}`, r: 6.5, priority: 10 });

      const errPts = [];
      for (let i = 1; i < st.iters.length; i++) {
        errPts.push([i, Math.min(3.0, Math.abs(st.iters[i] - st.iters[i - 1]))]);
      }

      return [
        {
          id: 'newton-tan',
          title: '1. Iteraciones de Newton-Raphson',
          domain: { xmin: -2.4, xmax: 2.4, ymin: -5, ymax: 7, xlabel: 'x', ylabel: 'f(x)' },
          curves: [
            { id: 'z0', pts: [[-2.4, 0], [2.4, 0]], color: C.muted, dashed: true, width: 1.3 },
            { id: 'fx', pts: xg.map((x) => [x, st.f(x)]), color: C.primary, width: 2.8, label: 'f(x)' },
            ...tangents,
          ],
          guides,
          points: pts,
          labels: [],
        },
        {
          id: 'newton-split',
          title: '2. Intersección y = x³ vs y = x − k',
          domain: { xmin: -2.4, xmax: 2.4, ymin: -5, ymax: 5, xlabel: 'x', ylabel: 'y' },
          curves: [
            { id: 'cub', pts: xg.map((x) => [x, x ** 3]), color: C.primary, width: 2.6, label: 'x³' },
            { id: 'lin', pts: xg.map((x) => [x, x - st.p.k]), color: C.amber, width: 2.4, label: 'x−k' },
          ],
          guides: [{ x1: st.xLast, y1: -5, x2: st.xLast, y2: st.xLast ** 3, color: C.macro }],
          points: [{ x: st.xLast, y: st.xLast ** 3, color: C.macro, label: `(${st.xLast.toFixed(2)}, ${(st.xLast ** 3).toFixed(2)})`, r: 6.5, priority: 10 }],
          labels: [],
        },
        {
          id: 'newton-err',
          title: '3. Error por Iteración |xₙ − xₙ₋₁|',
          domain: { xmin: 0.5, xmax: 4.5, ymin: 0, ymax: 2.5, xlabel: 'Iteración n', ylabel: '|xₙ − xₙ₋₁|' },
          curves: errPts.length >= 2 ? [{ id: 'err', pts: errPts, color: C.rose, width: 2.6, label: 'Error' }] : [],
          guides: [],
          points: errPts.map(([n, e]) => ({ x: n, y: e, color: C.rose, label: e.toFixed(3), r: 5.5, priority: 8 })),
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Raíz aprox. x*', val: st.xLast.toFixed(4), delta: `f(x*)=${st.f(st.xLast).toFixed(4)}` },
        { k: 'Último paso |Δx|', val: Number.isFinite(st.err) ? st.err.toFixed(4) : '—', delta: st.err < 0.01 ? 'Convergió' : 'Iterando' },
        { k: 'Derivada f′(x₀)', val: st.fp(st.p.x0).toFixed(2), delta: Math.abs(st.fp(st.p.x0)) < 0.3 ? 'Pendiente plana' : 'Buena pendiente' },
      ];
    },
  };

  // =========================================================================
  // 11. OPTIMIZACIÓN ECONÓMICA Y MONOPOLIO (Matemáticas II — Clases 02-03)
  // =========================================================================
  const OPT_MONOPOLIO = {
    id: 'optimizacion-monopolio-impuesto',
    title: 'Optimización Económica: Monopolio, Costo Medio e Impuesto',
    caption: 'Analiza cómo el impuesto unitario t desplaza CMg + t, reduce la cantidad óptima Q* donde Π′(Q) = 0, eleva el precio P* y cambia el beneficio máximo.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { a: 24, c: 4, t: 2 },
    sliders: [
      { key: 'a', label: 'Intercepto demanda (a)', min: 14, max: 32, step: 1, fmt: (v) => v.toFixed(0) },
      { key: 'c', label: 'Costo marginal (c)', min: 1, max: 10, step: 0.5, fmt: (v) => v.toFixed(1) },
      { key: 't', label: 'Impuesto unitario (t)', min: 0, max: 8, step: 0.5, fmt: (v) => v.toFixed(1) },
    ],
    presets: [
      { label: 'Sin impuesto (t=0)', params: { a: 24, c: 4, t: 0 } },
      { label: 'Impuesto t=2', params: { a: 24, c: 4, t: 2 } },
      { label: 'Impuesto alto (t=6)', params: { a: 24, c: 4, t: 6 } },
    ],
    solve(p) {
      const b = 1.0;
      const F = 18;
      const P = (q) => p.a - b * q;
      const IMg = (q) => p.a - 2 * b * q;
      const Pi0 = (q) => (p.a - b * q - p.c) * q - F;
      const Pi = (q) => (p.a - b * q - p.c - p.t) * q - F;
      const CMe = (q) => (q > 0.2 ? F / q + p.c + p.t : NaN);
      const q0 = Math.max(0, (p.a - p.c) / (2 * b));
      const qStar = Math.max(0, (p.a - p.c - p.t) / (2 * b));
      const pStar = P(qStar);
      const piStar = Pi(qStar);
      return { p, b, F, P, IMg, Pi0, Pi, CMe, q0, qStar, pStar, piStar };
    },
    buildPanels(st) {
      const qg = linspace(0, 18, 120);
      const qc = linspace(0.8, 18, 110);
      return [
        {
          id: 'beneficio',
          title: '1. Beneficio Total Π(Q) y Máximo',
          domain: { xmin: 0, xmax: 18, ymin: -30, ymax: 140, xlabel: 'Cantidad Q', ylabel: 'Beneficio Π(Q)' },
          curves: [
            { id: 'z0', pts: [[0, 0], [18, 0]], color: C.muted, dashed: true, width: 1.2 },
            { id: 'pi0', pts: qg.map((q) => [q, st.Pi0(q)]), color: C.muted, dashed: true, width: 1.6, ghost: true, label: 'Sin t' },
            { id: 'pi', pts: qg.map((q) => [q, st.Pi(q)]), color: C.primary, width: 2.8, label: 'Π(Q)' },
          ],
          guides: [{ x1: st.qStar, y1: -30, x2: st.qStar, y2: st.piStar, color: C.amber }],
          points: [
            { x: st.q0, y: st.Pi0(st.q0), color: C.muted, label: 'Q₀*', r: 5, ghost: true },
            { x: st.qStar, y: st.piStar, color: C.amber, label: `Π*=${st.piStar.toFixed(1)}`, r: 6.5, priority: 10 },
          ],
          labels: [],
        },
        {
          id: 'equilibrio',
          title: '2. Demanda P(Q), IMg(Q) y CMg + t',
          domain: { xmin: 0, xmax: 18, ymin: 0, ymax: 34, xlabel: 'Cantidad Q', ylabel: 'Precio / Costo' },
          curves: [
            { id: 'dem', pts: qg.map((q) => [q, st.P(q)]), color: C.primary, width: 2.6, label: 'P(Q)' },
            { id: 'img', pts: qg.map((q) => [q, st.IMg(q)]), color: C.secondary, width: 2.3, label: 'IMg' },
            { id: 'cmg0', pts: [[0, st.p.c], [18, st.p.c]], color: C.muted, dashed: true, width: 1.5, ghost: true, label: 'CMg' },
            { id: 'cmgt', pts: [[0, st.p.c + st.p.t], [18, st.p.c + st.p.t]], color: C.rose, width: 2.4, label: 'CMg+t' },
          ],
          guides: [
            { x1: st.qStar, y1: 0, x2: st.qStar, y2: st.pStar, color: C.amber },
            { x1: 0, y1: st.pStar, x2: st.qStar, y2: st.pStar, color: C.amber },
          ],
          points: [
            { x: st.qStar, y: st.pStar, color: C.amber, label: `(Q*=${st.qStar.toFixed(1)}, P*=${st.pStar.toFixed(1)})`, r: 6.5, priority: 10 },
            { x: st.qStar, y: st.p.c + st.p.t, color: C.rose, label: 'IMg=CMg+t', r: 5.5 },
          ],
          labels: [],
        },
        {
          id: 'cme',
          title: '3. Costo Medio CMe(Q) y Costo Marginal',
          domain: { xmin: 0, xmax: 18, ymin: 0, ymax: 32, xlabel: 'Cantidad Q', ylabel: 'Costo Unitario' },
          curves: [
            { id: 'cme', pts: qc.map((q) => [q, st.CMe(q)]), color: C.violet, width: 2.6, label: 'CMe(Q)' },
            { id: 'cmg', pts: [[0, st.p.c + st.p.t], [18, st.p.c + st.p.t]], color: C.rose, width: 2.2, label: 'CMg+t' },
          ],
          guides: [{ x1: st.qStar, y1: 0, x2: st.qStar, y2: st.CMe(st.qStar), color: C.violet }],
          points: [{ x: st.qStar, y: st.CMe(st.qStar), color: C.violet, label: `CMe(Q*)=${st.CMe(st.qStar).toFixed(1)}`, r: 6, priority: 10 }],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Cantidad óptima Q*', val: st.qStar.toFixed(2), delta: `ΔQ=${(st.qStar - st.q0).toFixed(2)}` },
        { k: 'Precio monopolio P*', val: st.pStar.toFixed(2), delta: `ΔP=+${(st.p.t / 2).toFixed(2)} (50%)` },
        { k: 'Beneficio máx. Π*', val: st.piStar.toFixed(1), delta: `Recaudo=${(st.p.t * st.qStar).toFixed(1)}` },
      ];
    },
  };

  // =========================================================================
  // 12. SUMAS DE RIEMANN, TFC Y EXCEDENTES (Matemáticas II — Clases 04-05)
  // =========================================================================
  const RIEMANN_TFC = {
    id: 'riemann-tfc-excedentes',
    title: 'Sumas de Riemann, TFC y Excedentes del Mercado',
    caption: 'Visualiza cómo los rectángulos de Riemann convergen al área exacta ∫₀ᵇ f(x)dx, cómo A′(x) = f(x) (TFC I) y cómo un impuesto t afecta EC y EP.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { n: 6, b: 3.0, t: 1.5 },
    sliders: [
      { key: 'n', label: 'Rectángulos Riemann (n)', min: 2, max: 24, step: 1, fmt: (v) => v.toFixed(0) },
      { key: 'b', label: 'Límite superior (b)', min: 1.0, max: 4.0, step: 0.1, fmt: (v) => v.toFixed(1) },
      { key: 't', label: 'Impuesto mercado (t)', min: 0.0, max: 5.0, step: 0.25, fmt: (v) => v.toFixed(2) },
    ],
    presets: [
      { label: 'Pocos rectángulos (n=4)', params: { n: 4, b: 3.0, t: 0.0 } },
      { label: 'Alta precisión (n=20)', params: { n: 20, b: 3.5, t: 1.5 } },
      { label: 'Choque fiscal (t=4.0)', params: { n: 10, b: 3.0, t: 4.0 } },
    ],
    solve(p) {
      const f = (x) => 0.35 * x * x + 0.6;
      const A = (x) => (0.35 / 3) * x * x * x + 0.6 * x;
      const nInt = Math.max(2, Math.round(p.n));
      const dx = p.b / nInt;
      let riemannSum = 0;
      const rects = [];
      for (let i = 0; i < nInt; i++) {
        const xL = i * dx;
        const xR = (i + 1) * dx;
        const xMid = (xL + xR) / 2;
        const h = f(xMid);
        riemannSum += h * dx;
        rects.push({ xL, xR, h });
      }
      const exactArea = A(p.b);
      const Pd = (q) => 12 - 0.8 * q;
      const Ps = (q) => 2 + p.t + 0.6 * q;
      const qEq = Math.max(0, (10 - p.t) / 1.4);
      const pEq = Pd(qEq);
      const EC = 0.5 * (12 - pEq) * qEq;
      const EP = 0.5 * (pEq - (2 + p.t)) * qEq;
      return { p, f, A, nInt, riemannSum, exactArea, rects, Pd, Ps, qEq, pEq, EC, EP };
    },
    buildPanels(st) {
      const xg = linspace(0, 4.2, 100);
      const rectCurves = st.rects.map((r, i) => ({
        id: `rect${i}`,
        pts: [[r.xL, 0], [r.xL, r.h], [r.xR, r.h], [r.xR, 0]],
        color: C.secondary,
        fill: C.secondary,
        fillOpacity: 0.22,
        closed: true,
        width: 1.2,
      }));
      const qMax = 12;
      return [
        {
          id: 'riemann',
          title: `1. Suma de Riemann (n = ${st.nInt})`,
          domain: { xmin: 0, xmax: 4.2, ymin: 0, ymax: 7, xlabel: 'x', ylabel: 'f(x)' },
          curves: [
            ...rectCurves,
            { id: 'fx', pts: xg.map((x) => [x, st.f(x)]), color: C.primary, width: 2.8, label: 'f(x)' },
          ],
          guides: [{ x1: st.p.b, y1: 0, x2: st.p.b, y2: st.f(st.p.b), color: C.amber }],
          points: [{ x: st.p.b, y: st.f(st.p.b), color: C.amber, label: `b=${st.p.b.toFixed(1)}`, r: 6, priority: 10 }],
          labels: [],
        },
        {
          id: 'tfc',
          title: '2. Función Acumulación A(x) = ∫₀ˣ f(s)ds',
          domain: { xmin: 0, xmax: 4.2, ymin: 0, ymax: 11, xlabel: 'x', ylabel: 'A(x)' },
          curves: [
            { id: 'ax', pts: xg.map((x) => [x, st.A(x)]), color: C.macro, width: 2.8, label: 'A(x)' },
          ],
          guides: [
            { x1: st.p.b, y1: 0, x2: st.p.b, y2: st.exactArea, color: C.amber },
            { x1: 0, y1: st.exactArea, x2: st.p.b, y2: st.exactArea, color: C.amber },
          ],
          points: [{ x: st.p.b, y: st.exactArea, color: C.amber, label: `A(b)=${st.exactArea.toFixed(2)}`, r: 6.5, priority: 10 }],
          labels: [],
        },
        {
          id: 'excedentes',
          title: '3. Excedente Consumidor (EC) y Productor (EP)',
          domain: { xmin: 0, xmax: qMax, ymin: 0, ymax: 13, xlabel: 'Cantidad Q', ylabel: 'Precio P' },
          curves: [
            { id: 'ec-area', pts: [[0, st.pEq], [0, 12], [st.qEq, st.pEq]], color: C.primary, fill: C.primary, fillOpacity: 0.20, closed: true, width: 0 },
            { id: 'ep-area', pts: [[0, 2 + st.p.t], [0, st.pEq], [st.qEq, st.pEq]], color: C.macro, fill: C.macro, fillOpacity: 0.20, closed: true, width: 0 },
            { id: 'pd', pts: [[0, 12], [qMax, st.Pd(qMax)]], color: C.primary, width: 2.6, label: 'Demanda' },
            { id: 'ps', pts: [[0, 2 + st.p.t], [qMax, st.Ps(qMax)]], color: C.rose, width: 2.6, label: 'Oferta' },
          ],
          guides: [
            { x1: st.qEq, y1: 0, x2: st.qEq, y2: st.pEq, color: C.amber },
            { x1: 0, y1: st.pEq, x2: st.qEq, y2: st.pEq, color: C.amber },
          ],
          points: [{ x: st.qEq, y: st.pEq, color: C.amber, label: `E(${st.qEq.toFixed(1)}, ${st.pEq.toFixed(1)})`, r: 6.5, priority: 10 }],
          labels: [
            { x: st.qEq * 0.35, y: (12 + st.pEq) / 2, text: `EC=${st.EC.toFixed(1)}`, color: C.primary, priority: 7 },
            { x: st.qEq * 0.35, y: (2 + st.p.t + st.pEq) / 2, text: `EP=${st.EP.toFixed(1)}`, color: C.macro, priority: 7 },
          ],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Riemann / Exacta', val: `${st.riemannSum.toFixed(3)} / ${st.exactArea.toFixed(3)}`, delta: `Error=${Math.abs(st.riemannSum - st.exactArea).toFixed(4)}` },
        { k: 'Excedente Cons. (EC)', val: st.EC.toFixed(2), delta: `P*=${st.pEq.toFixed(2)}` },
        { k: 'Excedente Prod. (EP)', val: st.EP.toFixed(2), delta: `Q*=${st.qEq.toFixed(2)}` },
      ];
    },
  };

  // =========================================================================
  // 13. EDOs: CRECIMIENTO MALTHUSIANO VS LOGÍSTICO (Matemáticas II — Clases 06-07)
  // =========================================================================
  const EDOS_LOGISTICO = {
    id: 'edos-crecimiento-logistico',
    title: 'Ecuaciones Diferenciales: Malthus vs Logístico de Verhulst',
    caption: 'Compara el crecimiento exponencial ilimitado y₀eʳᵗ contra la EDO logística y′ = ry(1 − y/K), su punto de inflexión en K/2 y el factor de descuento e⁻ʳᵗ.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { r: 0.45, K: 100, y0: 12 },
    sliders: [
      { key: 'r', label: 'Tasa intrínseca (r)', min: 0.10, max: 1.00, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'K', label: 'Capacidad de carga (K)', min: 50, max: 140, step: 5, fmt: (v) => v.toFixed(0) },
      { key: 'y0', label: 'Población inicial (y₀)', min: 5, max: 120, step: 5, fmt: (v) => v.toFixed(0) },
    ],
    presets: [
      { label: 'Crecimiento sigmoide', params: { r: 0.45, K: 100, y0: 12 } },
      { label: 'Rápida saturación', params: { r: 0.85, K: 90, y0: 20 } },
      { label: 'Sobre-capacidad (y₀>K)', params: { r: 0.45, K: 80, y0: 115 } },
    ],
    solve(p) {
      const yLog = (t) => p.K / (1 + ((p.K - p.y0) / p.y0) * Math.exp(-p.r * t));
      const yExp = (t) => p.y0 * Math.exp(p.r * t);
      const dydt = (y) => p.r * y * (1 - y / p.K);
      const vp = (t) => Math.exp(-p.r * t);
      const tInf = p.y0 < p.K ? Math.log((p.K - p.y0) / p.y0) / p.r : NaN;
      return { p, yLog, yExp, dydt, vp, tInf };
    },
    buildPanels(st) {
      const tg = linspace(0, 14, 130);
      const yg = linspace(0, st.p.K * 1.15, 110);
      const tInfOk = Number.isFinite(st.tInf) && st.tInf >= 0 && st.tInf <= 14;
      return [
        {
          id: 'trayectoria',
          title: '1. Trayectoria y(t): Logístico vs Exponencial',
          domain: { xmin: 0, xmax: 14, ymin: 0, ymax: 155, xlabel: 'Tiempo t', ylabel: 'y(t)' },
          curves: [
            { id: 'cap', pts: [[0, st.p.K], [14, st.p.K]], color: C.amber, dashed: true, width: 1.8, label: `K=${st.p.K}` },
            { id: 'exp', pts: tg.map((t) => [t, Math.min(155, st.yExp(t))]), color: C.muted, dashed: true, width: 1.7, ghost: true, label: 'Malthus' },
            { id: 'log', pts: tg.map((t) => [t, st.yLog(t)]), color: C.primary, width: 2.8, label: 'Logístico' },
          ],
          guides: tInfOk ? [{ x1: st.tInf, y1: 0, x2: st.tInf, y2: st.p.K / 2, color: C.rose }] : [],
          points: [
            { x: 0, y: st.p.y0, color: C.secondary, label: `y₀=${st.p.y0}`, r: 5.5 },
            ...(tInfOk ? [{ x: st.tInf, y: st.p.K / 2, color: C.rose, label: 'Inflexión K/2', r: 6.5, priority: 10 }] : []),
          ],
          labels: [],
        },
        {
          id: 'fase',
          title: '2. Tasa de Cambio dy/dt = r·y·(1 − y/K)',
          domain: { xmin: 0, xmax: 150, ymin: -15, ymax: 40, xlabel: 'Nivel y', ylabel: 'dy/dt' },
          curves: [
            { id: 'z0', pts: [[0, 0], [150, 0]], color: C.muted, dashed: true, width: 1.3 },
            { id: 'f', pts: yg.map((y) => [y, st.dydt(y)]), color: C.macro, width: 2.8, label: 'dy/dt' },
          ],
          guides: [{ x1: st.p.K / 2, y1: 0, x2: st.p.K / 2, y2: st.dydt(st.p.K / 2), color: C.rose }],
          points: [
            { x: st.p.K / 2, y: st.dydt(st.p.K / 2), color: C.rose, label: `Máx en K/2`, r: 6.5, priority: 10 },
            { x: st.p.K, y: 0, color: C.amber, label: `Equil. K`, r: 6 },
          ],
          labels: [],
        },
        {
          id: 'descuento',
          title: '3. Valor Presente Continuo e⁻ʳᵗ',
          domain: { xmin: 0, xmax: 14, ymin: 0, ymax: 1.05, xlabel: 'Tiempo t', ylabel: 'Factor e⁻ʳᵗ' },
          curves: [
            { id: 'vp-fill', pts: [[0, 0], ...tg.map((t) => [t, st.vp(t)]), [14, 0]], color: C.violet, fill: C.violet, fillOpacity: 0.16, closed: true, width: 0 },
            { id: 'vp', pts: tg.map((t) => [t, st.vp(t)]), color: C.violet, width: 2.8, label: 'e⁻ʳᵗ' },
          ],
          guides: [{ x1: 5, y1: 0, x2: 5, y2: st.vp(5), color: C.violet }],
          points: [{ x: 5, y: st.vp(5), color: C.violet, label: `t=5: ${st.vp(5).toFixed(2)}`, r: 6, priority: 10 }],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Punto inflexión K/2', val: (st.p.K / 2).toFixed(1), delta: Number.isFinite(st.tInf) ? `t*=${st.tInf.toFixed(2)}` : 'Decrece hacia K' },
        { k: 'Crec. máx. (dy/dt)', val: st.dydt(st.p.K / 2).toFixed(2), delta: `en y=${(st.p.K / 2).toFixed(0)}` },
        { k: 'Factor desc. (t=10)', val: st.vp(10).toFixed(3), delta: `r=${st.p.r.toFixed(2)}` },
      ];
    },
  };

  // =========================================================================
  // 14. CURVAS DE NIVEL Y LAGRANGE (Matemáticas II — Clases 08-09)
  // =========================================================================
  const LAGRANGE_NIVEL = {
    id: 'lagrange-curvas-nivel',
    title: 'Curvas de Nivel, Isocuantas y Multiplicadores de Lagrange',
    caption: 'Maximiza U(x,y) = x^α · y^(1−α) sujeto a pₓx + pᵧy = M. Observa la tangencia entre la curva de nivel óptima y la restricción donde ∇U = λ∇g.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { alpha: 0.50, M: 60, px: 3.0 },
    sliders: [
      { key: 'alpha', label: 'Elasticidad (α)', min: 0.20, max: 0.80, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'M', label: 'Presupuesto (M)', min: 25, max: 100, step: 5, fmt: (v) => v.toFixed(0) },
      { key: 'px', label: 'Precio pₓ (pᵧ=2)', min: 1.5, max: 6.0, step: 0.5, fmt: (v) => v.toFixed(1) },
    ],
    presets: [
      { label: 'Simétrica (α=0.5, M=60)', params: { alpha: 0.50, M: 60, px: 3.0 } },
      { label: 'Preferencia por x (α=0.75)', params: { alpha: 0.75, M: 60, px: 3.0 } },
      { label: 'Mayor presupuesto (M=90)', params: { alpha: 0.50, M: 90, px: 3.0 } },
    ],
    solve(p) {
      const py = 2.0;
      const xStar = (p.alpha * p.M) / p.px;
      const yStar = ((1 - p.alpha) * p.M) / py;
      const U = (x, y) => Math.pow(x, p.alpha) * Math.pow(y, 1 - p.alpha);
      const uStar = U(xStar, yStar);
      const lambdaStar = uStar / p.M;
      const isoY = (uLevel, x) => (x > 0.2 ? Math.pow(uLevel / Math.pow(x, p.alpha), 1 / (1 - p.alpha)) : NaN);
      return { p, py, xStar, yStar, U, uStar, lambdaStar, isoY };
    },
    buildPanels(st) {
      const xg = linspace(0.8, 38, 120);
      const mg = linspace(10, 110, 60);
      const kScale = Math.pow(st.p.alpha / st.p.px, st.p.alpha) * Math.pow((1 - st.p.alpha) / st.py, 1 - st.p.alpha);
      return [
        {
          id: 'lagrange-2d',
          title: '1. Curvas de Nivel U(x,y) y Restricción',
          domain: { xmin: 0, xmax: 38, ymin: 0, ymax: 48, xlabel: 'x', ylabel: 'y' },
          curves: [
            { id: 'u-low', pts: xg.map((x) => [x, st.isoY(st.uStar * 0.7, x)]), color: C.muted, dashed: true, width: 1.5, ghost: true },
            { id: 'u-opt', pts: xg.map((x) => [x, st.isoY(st.uStar, x)]), color: C.primary, width: 2.8, label: `U*=${st.uStar.toFixed(1)}` },
            { id: 'u-high', pts: xg.map((x) => [x, st.isoY(st.uStar * 1.3, x)]), color: C.muted, dashed: true, width: 1.5, ghost: true },
            { id: 'budget', pts: [[0, st.p.M / st.py], [st.p.M / st.p.px, 0]], color: C.rose, width: 2.5, label: 'Restricción' },
          ],
          guides: [
            { x1: st.xStar, y1: 0, x2: st.xStar, y2: st.yStar, color: C.amber },
            { x1: 0, y1: st.yStar, x2: st.xStar, y2: st.yStar, color: C.amber },
          ],
          points: [{ x: st.xStar, y: st.yStar, color: C.amber, label: `(${st.xStar.toFixed(1)}, ${st.yStar.toFixed(1)})`, r: 6.5, priority: 10 }],
          labels: [],
        },
        {
          id: 'gradiente',
          title: '2. Ortogonalidad: ∇U y ∇g en el Óptimo',
          domain: { xmin: 0, xmax: 10, ymin: 0, ymax: 10, xlabel: 'Componente x', ylabel: 'Componente y' },
          curves: [
            { id: 'vec-g', pts: [[1, 1], [1 + st.p.px, 1 + st.py]], color: C.rose, width: 2.8, label: '∇g=(pₓ,pᵧ)' },
            { id: 'vec-u', pts: [[1, 1], [1 + st.p.px * 1.35, 1 + st.py * 1.35]], color: C.primary, dashed: true, width: 2.4, label: '∇U=λ∇g' },
          ],
          guides: [],
          points: [
            { x: 1, y: 1, color: C.muted, label: 'Óptimo', r: 5 },
            { x: 1 + st.p.px, y: 1 + st.py, color: C.rose, label: '∇g', r: 5.5 },
            { x: 1 + st.p.px * 1.35, y: 1 + st.py * 1.35, color: C.primary, label: '∇U', r: 6, priority: 10 },
          ],
          labels: [],
        },
        {
          id: 'valor-lambda',
          title: '3. Función de Valor U*(M) y Pendiente λ*',
          domain: { xmin: 10, xmax: 110, ymin: 0, ymax: 55, xlabel: 'Presupuesto M', ylabel: 'Utilidad Máx. U*(M)' },
          curves: [
            { id: 'um', pts: mg.map((m) => [m, kScale * m]), color: C.macro, width: 2.8, label: 'U*(M)' },
          ],
          guides: [{ x1: st.p.M, y1: 0, x2: st.p.M, y2: st.uStar, color: C.amber }],
          points: [{ x: st.p.M, y: st.uStar, color: C.amber, label: `λ*=${st.lambdaStar.toFixed(3)}`, r: 6.5, priority: 10 }],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Óptimo (x*, y*)', val: `(${st.xStar.toFixed(2)}, ${st.yStar.toFixed(2)})`, delta: `U*=${st.uStar.toFixed(2)}` },
        { k: 'Multiplicador λ*', val: st.lambdaStar.toFixed(4), delta: '∂U*/∂M' },
        { k: 'TMS = pₓ / pᵧ', val: (st.p.px / st.py).toFixed(2), delta: `pₓ=${st.p.px.toFixed(1)}, pᵧ=2` },
      ];
    },
  };

  // =========================================================================
  // 15. INTEGRALES IMPROPIAS Y PERPETUIDAD (Matemáticas III — Clases 01-04)
  // =========================================================================
  const IMPROPIAS_P = {
    id: 'integrales-impropias-p',
    title: 'Integrales Impropias: ∫₁ᵇ x⁻ᵖ dx y Valor Presente a Perpetuidad',
    caption: 'Explora la frontera crítica p = 1: cuando p > 1 el área ∫₁^∞ x⁻ᵖ dx converge a 1/(p−1); cuando p ≤ 1 diverge a infinito.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { p: 1.50, b: 6.0, r: 0.08 },
    sliders: [
      { key: 'p', label: 'Exponente (p)', min: 0.50, max: 3.00, step: 0.10, fmt: (v) => v.toFixed(2) },
      { key: 'b', label: 'Límite superior (b)', min: 2.0, max: 12.0, step: 0.5, fmt: (v) => v.toFixed(1) },
      { key: 'r', label: 'Tasa descuento (r)', min: 0.03, max: 0.20, step: 0.01, fmt: (v) => `${(v * 100).toFixed(0)}%` },
    ],
    presets: [
      { label: 'Converge (p=1.5)', params: { p: 1.50, b: 6.0, r: 0.08 } },
      { label: 'Armónica p=1 (Diverge)', params: { p: 1.00, b: 8.0, r: 0.08 } },
      { label: 'Rápida (p=2.5)', params: { p: 2.50, b: 8.0, r: 0.12 } },
    ],
    solve(pr) {
      const f = (x) => Math.pow(x, -pr.p);
      const area = (x) => Math.abs(pr.p - 1) < 1e-4 ? Math.log(x) : (1 - Math.pow(x, 1 - pr.p)) / (pr.p - 1);
      const valB = area(pr.b);
      const valInf = pr.p > 1 ? 1 / (pr.p - 1) : Infinity;
      const vp = (t) => 10 * Math.exp(-pr.r * t);
      const vpAcum = (t) => (10 / pr.r) * (1 - Math.exp(-pr.r * t));
      const vpPerp = 10 / pr.r;
      return { pr, f, area, valB, valInf, vp, vpAcum, vpPerp };
    },
    buildPanels(st) {
      const xg = linspace(1, 12.5, 130);
      const xb = linspace(1, st.pr.b, 80);
      const tg = linspace(0, 40, 120);
      return [
        {
          id: 'impropia-area',
          title: `1. Área ∫₁ᵇ x⁻ᵖ dx (p = ${st.pr.p.toFixed(2)})`,
          domain: { xmin: 0.8, xmax: 12.5, ymin: 0, ymax: 1.15, xlabel: 'x', ylabel: 'x⁻ᵖ' },
          curves: [
            { id: 'fill-a', pts: [[1, 0], ...xb.map((x) => [x, st.f(x)]), [st.pr.b, 0]], color: C.primary, fill: C.primary, fillOpacity: 0.22, closed: true, width: 0 },
            { id: 'arm', pts: xg.map((x) => [x, 1 / x]), color: C.muted, dashed: true, width: 1.5, ghost: true, label: '1/x' },
            { id: 'fx', pts: xg.map((x) => [x, st.f(x)]), color: C.primary, width: 2.8, label: 'x⁻ᵖ' },
          ],
          guides: [{ x1: st.pr.b, y1: 0, x2: st.pr.b, y2: st.f(st.pr.b), color: C.amber }],
          points: [{ x: st.pr.b, y: st.f(st.pr.b), color: C.amber, label: `b=${st.pr.b.toFixed(1)}`, r: 6, priority: 10 }],
          labels: [],
        },
        {
          id: 'impropia-acum',
          title: '2. Función Acumulación F(b) = ∫₁ᵇ x⁻ᵖ dx',
          domain: { xmin: 1, xmax: 12.5, ymin: 0, ymax: 5.5, xlabel: 'Límite b', ylabel: 'Área F(b)' },
          curves: [
            ...(Number.isFinite(st.valInf) && st.valInf <= 5.5 ? [{ id: 'lim', pts: [[1, st.valInf], [12.5, st.valInf]], color: C.macro, dashed: true, width: 1.8, label: `L=${st.valInf.toFixed(2)}` }] : []),
            { id: 'fb', pts: xg.map((x) => [x, Math.min(5.5, st.area(x))]), color: C.secondary, width: 2.8, label: 'F(b)' },
          ],
          guides: [{ x1: st.pr.b, y1: 0, x2: st.pr.b, y2: Math.min(5.5, st.valB), color: C.amber }],
          points: [{ x: st.pr.b, y: Math.min(5.5, st.valB), color: C.amber, label: `F(b)=${st.valB.toFixed(2)}`, r: 6.5, priority: 10 }],
          labels: [],
        },
        {
          id: 'perpetuidad',
          title: '3. Valor Presente a Perpetuidad (C=10, e⁻ʳᵗ)',
          domain: { xmin: 0, xmax: 40, ymin: 0, ymax: 350, xlabel: 'Horizonte T', ylabel: 'VP Acumulado' },
          curves: [
            { id: 'perp', pts: [[0, Math.min(350, st.vpPerp)], [40, Math.min(350, st.vpPerp)]], color: C.violet, dashed: true, width: 1.8, label: `C/r=${st.vpPerp.toFixed(0)}` },
            { id: 'vpa', pts: tg.map((t) => [t, Math.min(350, st.vpAcum(t))]), color: C.violet, width: 2.8, label: 'VP(T)' },
          ],
          guides: [{ x1: 25, y1: 0, x2: 25, y2: Math.min(350, st.vpAcum(25)), color: C.amber }],
          points: [{ x: 25, y: Math.min(350, st.vpAcum(25)), color: C.amber, label: `T=25: ${st.vpAcum(25).toFixed(1)}`, r: 6, priority: 10 }],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Integral F(b)', val: st.valB.toFixed(3), delta: Number.isFinite(st.valInf) ? `Lím ∞ = ${st.valInf.toFixed(3)}` : 'Diverge (p ≤ 1)' },
        { k: 'Criterio p', val: st.pr.p > 1 ? 'Converge (p > 1)' : 'Diverge (p ≤ 1)', delta: `p=${st.pr.p.toFixed(2)}` },
        { k: 'Perpetuidad C/r', val: st.vpPerp.toFixed(1), delta: `r=${(st.pr.r * 100).toFixed(0)}%` },
      ];
    },
  };

  // =========================================================================
  // 16. MÉTODO NUMÉRICO DE EULER Y EDOs (Matemáticas III — Clase 05)
  // =========================================================================
  const EULER_EDO = {
    id: 'euler-edo-campo',
    title: 'Método Numérico de Euler: yₙ₊₁ = yₙ + h·f(tₙ, yₙ)',
    caption: 'Compara la aproximación poligonal de Euler con paso h frente a la solución analítica de la EDO lineal y′ = r·y − A (o y′ = r·y).',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { h: 0.50, r: 0.40, y0: 4.0 },
    sliders: [
      { key: 'h', label: 'Tamaño de paso (h)', min: 0.10, max: 1.00, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'r', label: 'Tasa (r)', min: 0.15, max: 0.70, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'y0', label: 'Condición inicial (y₀)', min: 1.0, max: 8.0, step: 0.5, fmt: (v) => v.toFixed(1) },
    ],
    presets: [
      { label: 'Paso grueso (h=0.8)', params: { h: 0.80, r: 0.40, y0: 4.0 } },
      { label: 'Paso fino (h=0.15)', params: { h: 0.15, r: 0.40, y0: 4.0 } },
      { label: 'Crecimiento rápido', params: { h: 0.35, r: 0.65, y0: 2.0 } },
    ],
    solve(p) {
      const T = 4.0;
      const yExact = (t) => p.y0 * Math.exp(p.r * t);
      const eulerPts = [[0, p.y0]];
      const errPts = [[0, 0]];
      let t = 0;
      let y = p.y0;
      const steps = Math.round(T / p.h);
      for (let i = 0; i < steps && t < T + 1e-6; i++) {
        const slope = p.r * y;
        y = y + p.h * slope;
        t = Number((t + p.h).toFixed(4));
        if (t <= T + 0.05) {
          eulerPts.push([t, y]);
          errPts.push([t, Math.abs(yExact(t) - y)]);
        }
      }
      const lastT = eulerPts[eulerPts.length - 1][0];
      const lastY = eulerPts[eulerPts.length - 1][1];
      const exactLast = yExact(lastT);
      return { p, T, yExact, eulerPts, errPts, lastT, lastY, exactLast };
    },
    buildPanels(st) {
      const tg = linspace(0, 4.0, 100);
      const slopes = [];
      for (let tt = 0.4; tt <= 3.6; tt += 0.8) {
        for (let yy = 4; yy <= 36; yy += 8) {
          const m = st.p.r * yy;
          const dx = 0.22;
          slopes.push({ id: `s-${tt}-${yy}`, pts: [[tt - dx, yy - m * dx], [tt + dx, yy + m * dx]], color: C.muted, width: 1.2, ghost: true });
        }
      }
      return [
        {
          id: 'euler-sol',
          title: `1. Euler (h = ${st.p.h.toFixed(2)}) vs Solución Exacta`,
          domain: { xmin: 0, xmax: 4.2, ymin: 0, ymax: 48, xlabel: 't', ylabel: 'y(t)' },
          curves: [
            { id: 'ex', pts: tg.map((t) => [t, Math.min(48, st.yExact(t))]), color: C.primary, width: 2.8, label: 'Exacta' },
            { id: 'eu', pts: st.eulerPts.map(([t, y]) => [t, Math.min(48, y)]), color: C.rose, dashed: true, width: 2.4, label: 'Euler' },
          ],
          guides: [{ x1: st.lastT, y1: Math.min(48, st.lastY), x2: st.lastT, y2: Math.min(48, st.exactLast), color: C.amber }],
          points: st.eulerPts.map(([t, y], idx) => ({
            x: t, y: Math.min(48, y), color: C.rose,
            label: idx === st.eulerPts.length - 1 ? `y=${y.toFixed(1)}` : undefined,
            r: idx === st.eulerPts.length - 1 ? 6 : 4,
            priority: idx === st.eulerPts.length - 1 ? 10 : 4,
          })),
          labels: [],
        },
        {
          id: 'campo-dir',
          title: '2. Campo Direccional dy/dt = r·y',
          domain: { xmin: 0, xmax: 4.2, ymin: 0, ymax: 44, xlabel: 't', ylabel: 'y' },
          curves: [
            ...slopes,
            { id: 'ex2', pts: tg.map((t) => [t, Math.min(44, st.yExact(t))]), color: C.macro, width: 2.6, label: 'Trayectoria' },
          ],
          guides: [],
          points: [{ x: 0, y: st.p.y0, color: C.amber, label: `y₀=${st.p.y0}`, r: 6, priority: 10 }],
          labels: [],
        },
        {
          id: 'euler-err',
          title: '3. Error Global |y(tₙ) − yₙ|',
          domain: { xmin: 0, xmax: 4.2, ymin: 0, ymax: 14, xlabel: 't', ylabel: 'Error' },
          curves: st.errPts.length >= 2 ? [{ id: 'err', pts: st.errPts.map(([t, e]) => [t, Math.min(14, e)]), color: C.amber, width: 2.6, label: 'Error' }] : [],
          guides: [],
          points: [{ x: st.lastT, y: Math.min(14, Math.abs(st.exactLast - st.lastY)), color: C.amber, label: `Err=${Math.abs(st.exactLast - st.lastY).toFixed(2)}`, r: 6, priority: 10 }],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: `Euler en t=${st.lastT.toFixed(1)}`, val: st.lastY.toFixed(2), delta: `Exacta=${st.exactLast.toFixed(2)}` },
        { k: 'Error global', val: Math.abs(st.exactLast - st.lastY).toFixed(3), delta: `Paso h=${st.p.h.toFixed(2)}` },
        { k: 'Pasos totales', val: String(st.eulerPts.length - 1), delta: `r=${st.p.r.toFixed(2)}` },
      ];
    },
  };

  // =========================================================================
  // 17. SERIE GEOMÉTRICA Y MULTIPLICADOR KEYNESIANO (Matemáticas III — Clases 06-07)
  // =========================================================================
  const SERIE_GEOM = {
    id: 'serie-geometrica-multiplicador',
    title: 'Serie Geométrica ∑ arᵏ y Multiplicador Keynesiano 1/(1−c)',
    caption: 'Visualiza cómo las sumas parciales Sₙ = ∑ₖ₌₀ⁿ a·rᵏ convergen a a/(1−r) cuando |r| < 1 (multiplicador del gasto) y divergen si |r| ≥ 1.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { a: 10, r: 0.75, N: 12 },
    sliders: [
      { key: 'a', label: 'Impulso inicial (a)', min: 2, max: 20, step: 1, fmt: (v) => v.toFixed(0) },
      { key: 'r', label: 'Razón / PMC (r = c)', min: -0.90, max: 1.05, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'N', label: 'Términos parciales (N)', min: 3, max: 20, step: 1, fmt: (v) => v.toFixed(0) },
    ],
    presets: [
      { label: 'Keynesiano (c=0.75)', params: { a: 10, r: 0.75, N: 12 } },
      { label: 'Alternada (r=−0.7)', params: { a: 10, r: -0.70, N: 12 } },
      { label: 'Divergente (r=1.05)', params: { a: 5, r: 1.05, N: 12 } },
    ],
    solve(pr) {
      const nInt = Math.round(pr.N);
      const terms = [];
      const partials = [];
      let sum = 0;
      for (let k = 0; k <= nInt; k++) {
        const ak = pr.a * Math.pow(pr.r, k);
        sum += ak;
        terms.push([k, ak]);
        partials.push([k, sum]);
      }
      const conv = Math.abs(pr.r) < 1;
      const limitSum = conv ? pr.a / (1 - pr.r) : NaN;
      const mult = conv ? 1 / (1 - pr.r) : NaN;
      return { pr, nInt, terms, partials, sum, conv, limitSum, mult };
    },
    buildPanels(st) {
      const yLim = st.conv ? Math.min(120, Math.max(25, Math.abs(st.limitSum) * 1.25)) : 120;
      const pSeries = linspace(1, Math.max(3, st.nInt), st.nInt).map((k) => [Math.round(k), 1 / Math.pow(Math.round(k), 1.5)]);
      return [
        {
          id: 'sumas-parciales',
          title: '1. Sumas Parciales Sₙ vs Límite a/(1−r)',
          domain: { xmin: 0, xmax: 20, ymin: -10, ymax: yLim, xlabel: 'n', ylabel: 'Sₙ' },
          curves: [
            ...(st.conv ? [{ id: 'lim', pts: [[0, st.limitSum], [20, st.limitSum]], color: C.macro, dashed: true, width: 2.0, label: `S∞=${st.limitSum.toFixed(1)}` }] : []),
            { id: 'sn', pts: st.partials.map(([k, s]) => [k, Math.max(-10, Math.min(yLim, s))]), color: C.primary, width: 2.8, label: 'Sₙ' },
          ],
          guides: [],
          points: [{ x: st.nInt, y: Math.max(-10, Math.min(yLim, st.sum)), color: C.amber, label: `S${st.nInt}=${st.sum.toFixed(1)}`, r: 6.5, priority: 10 }],
          labels: [],
        },
        {
          id: 'terminos',
          title: '2. Término General a·rⁿ',
          domain: { xmin: 0, xmax: 20, ymin: -15, ymax: 25, xlabel: 'n', ylabel: 'a·rⁿ' },
          curves: [
            { id: 'z0', pts: [[0, 0], [20, 0]], color: C.muted, dashed: true, width: 1.2 },
            { id: 'ak', pts: st.terms.map(([k, v]) => [k, Math.max(-15, Math.min(25, v))]), color: C.rose, width: 2.4, label: 'a·rⁿ' },
          ],
          guides: [],
          points: st.terms.slice(0, 8).map(([k, v]) => ({ x: k, y: Math.max(-15, Math.min(25, v)), color: C.rose, r: 4 })),
          labels: [],
        },
        {
          id: 'comparacion-p',
          title: '3. Decaimiento: Geométrica vs Serie-p (1/k¹·⁵)',
          domain: { xmin: 1, xmax: 20, ymin: 0, ymax: 1.05, xlabel: 'k', ylabel: 'Término normalizado' },
          curves: [
            { id: 'pk', pts: pSeries, color: C.violet, width: 2.4, label: '1/k¹·⁵' },
            { id: 'rk', pts: st.terms.slice(1).map(([k, v]) => [k, Math.min(1.05, Math.abs(v) / st.pr.a)]), color: C.secondary, width: 2.4, label: '|r|ᵏ' },
          ],
          guides: [],
          points: [],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: `Suma parcial S_${st.nInt}`, val: st.sum.toFixed(2), delta: st.conv ? `Límite=${st.limitSum.toFixed(2)}` : 'Diverge (|r|≥1)' },
        { k: 'Multiplicador 1/(1−r)', val: st.conv ? st.mult.toFixed(2) : '∞', delta: `r=${st.pr.r.toFixed(2)}` },
        { k: 'Convergencia', val: st.conv ? '|r| < 1 (Sí)' : '|r| ≥ 1 (No)', delta: `a=${st.pr.a}` },
      ];
    },
  };

  // =========================================================================
  // 18. POLINOMIOS DE TAYLOR Y MACLAURIN (Matemáticas III — Clases 08-09)
  // =========================================================================
  const TAYLOR_MACLAURIN = {
    id: 'taylor-maclaurin-aprox',
    title: 'Polinomios de Taylor y Maclaurin Tₙ(x) y Residuo',
    caption: 'Aumenta el grado n del polinomio de Maclaurin para ver cómo Tₙ(x) envuelve a eˣ y sin(x) en todo ℝ, mientras ln(1+x) solo converge en (−1, 1].',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { n: 3, xEval: 1.5 },
    sliders: [
      { key: 'n', label: 'Grado del polinomio (n)', min: 1, max: 9, step: 1, fmt: (v) => v.toFixed(0) },
      { key: 'xEval', label: 'Punto evaluación (x)', min: -2.2, max: 2.2, step: 0.1, fmt: (v) => v.toFixed(1) },
    ],
    presets: [
      { label: 'Lineal / Cúbica (n=3)', params: { n: 3, xEval: 1.5 } },
      { label: 'Grado alto (n=7)', params: { n: 7, xEval: 1.8 } },
      { label: 'Borde ln(1+x) (x=0.9)', params: { n: 6, xEval: 0.9 } },
    ],
    solve(p) {
      const nInt = Math.round(p.n);
      const fact = (k) => { let r = 1; for (let i = 2; i <= k; i++) r *= i; return r; };
      const tExp = (x) => {
        let s = 0;
        for (let k = 0; k <= nInt; k++) s += Math.pow(x, k) / fact(k);
        return s;
      };
      const tSin = (x) => {
        let s = 0;
        for (let k = 0; k <= nInt; k++) {
          if (k % 2 === 1) s += (Math.pow(-1, (k - 1) / 2) * Math.pow(x, k)) / fact(k);
        }
        return s;
      };
      const tLn = (x) => {
        let s = 0;
        for (let k = 1; k <= nInt; k++) s += (Math.pow(-1, k - 1) * Math.pow(x, k)) / k;
        return s;
      };
      const errExp = Math.abs(Math.exp(p.xEval) - tExp(p.xEval));
      const errSin = Math.abs(Math.sin(p.xEval) - tSin(p.xEval));
      const errLn = p.xEval > -1 ? Math.abs(Math.log(1 + p.xEval) - tLn(p.xEval)) : NaN;
      return { p, nInt, tExp, tSin, tLn, errExp, errSin, errLn };
    },
    buildPanels(st) {
      const xg = linspace(-2.5, 2.5, 130);
      const xSin = linspace(-4.0, 4.0, 140);
      const xLnExact = linspace(-0.92, 2.2, 110);
      const xLnPoly = linspace(-1.6, 2.2, 110);
      return [
        {
          id: 't-exp',
          title: `1. eˣ vs Tₙ(x) (n = ${st.nInt})`,
          domain: { xmin: -2.5, xmax: 2.5, ymin: -1, ymax: 12, xlabel: 'x', ylabel: 'y' },
          curves: [
            { id: 'ex', pts: xg.map((x) => [x, Math.exp(x)]), color: C.primary, width: 2.8, label: 'eˣ' },
            { id: 'tex', pts: xg.map((x) => [x, Math.max(-1, Math.min(12, st.tExp(x)))]), color: C.rose, dashed: true, width: 2.4, label: `T${st.nInt}(x)` },
          ],
          guides: [{ x1: st.p.xEval, y1: 0, x2: st.p.xEval, y2: Math.min(12, Math.exp(st.p.xEval)), color: C.amber }],
          points: [{ x: st.p.xEval, y: Math.min(12, st.tExp(st.p.xEval)), color: C.amber, label: `Err=${st.errExp.toFixed(3)}`, r: 6, priority: 10 }],
          labels: [],
        },
        {
          id: 't-sin',
          title: `2. sin(x) vs Tₙ(x) (n = ${st.nInt})`,
          domain: { xmin: -4, xmax: 4, ymin: -2.2, ymax: 2.2, xlabel: 'x', ylabel: 'y' },
          curves: [
            { id: 'sn', pts: xSin.map((x) => [x, Math.sin(x)]), color: C.macro, width: 2.8, label: 'sin(x)' },
            { id: 'tsn', pts: xSin.map((x) => [x, Math.max(-2.2, Math.min(2.2, st.tSin(x)))]), color: C.amber, dashed: true, width: 2.4, label: `T${st.nInt}(x)` },
          ],
          guides: [{ x1: st.p.xEval, y1: 0, x2: st.p.xEval, y2: Math.sin(st.p.xEval), color: C.amber }],
          points: [{ x: st.p.xEval, y: Math.max(-2.2, Math.min(2.2, st.tSin(st.p.xEval))), color: C.amber, label: `Err=${st.errSin.toFixed(3)}`, r: 6, priority: 10 }],
          labels: [],
        },
        {
          id: 't-ln',
          title: '3. ln(1+x): Radio de Convergencia R = 1',
          domain: { xmin: -1.6, xmax: 2.2, ymin: -2.5, ymax: 1.8, xlabel: 'x', ylabel: 'y' },
          curves: [
            { id: 'r1', pts: [[1, -2.5], [1, 1.8]], color: C.muted, dashed: true, width: 1.4, label: 'x=1' },
            { id: 'r-1', pts: [[-1, -2.5], [-1, 1.8]], color: C.muted, dashed: true, width: 1.4, label: 'x=−1' },
            { id: 'ln', pts: xLnExact.map((x) => [x, Math.log(1 + x)]), color: C.violet, width: 2.8, label: 'ln(1+x)' },
            { id: 'tln', pts: xLnPoly.map((x) => [x, Math.max(-2.5, Math.min(1.8, st.tLn(x)))]), color: C.secondary, dashed: true, width: 2.3, label: `T${st.nInt}(x)` },
          ],
          guides: [],
          points: Number.isFinite(st.errLn) ? [{ x: st.p.xEval, y: Math.max(-2.5, Math.min(1.8, st.tLn(st.p.xEval))), color: C.amber, label: `x=${st.p.xEval.toFixed(1)}`, r: 6, priority: 10 }] : [],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: `Error eˣ en x=${st.p.xEval.toFixed(1)}`, val: st.errExp.toFixed(4), delta: `Grado n=${st.nInt}` },
        { k: 'Error sin(x)', val: st.errSin.toFixed(4), delta: 'Converge en todo ℝ' },
        { k: 'Error ln(1+x)', val: Number.isFinite(st.errLn) ? st.errLn.toFixed(4) : 'Fuera de (−1,1]', delta: 'R = 1' },
      ];
    },
  };

  // =========================================================================
  // 19. INTEGRALES DOBLES Y POLARES (Matemáticas III — Clase 10)
  // =========================================================================
  const INTEGRALES_DOBLES = {
    id: 'integrales-dobles-regiones',
    title: 'Integrales Dobles: Regiones Tipo I/II y Coordenadas Polares',
    caption: 'Explora la región acotada por y = a·x² y y = x (inversión de orden dx dy ↔ dy dx), el volumen bajo f(x,y)=x+y y el cambio polar r ≤ R.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { a: 1.00, R: 2.00 },
    sliders: [
      { key: 'a', label: 'Curvatura parábola (a)', min: 0.50, max: 2.00, step: 0.10, fmt: (v) => v.toFixed(2) },
      { key: 'R', label: 'Radio polar (R)', min: 1.00, max: 3.00, step: 0.25, fmt: (v) => v.toFixed(2) },
    ],
    presets: [
      { label: 'Estándar (a=1, R=2)', params: { a: 1.00, R: 2.00 } },
      { label: 'Región amplia (a=0.5)', params: { a: 0.50, R: 2.50 } },
      { label: 'Región estrecha (a=1.8)', params: { a: 1.80, R: 1.50 } },
    ],
    solve(p) {
      const xInt = 1 / p.a;
      const areaD = (1 / 6) * Math.pow(xInt, 2);
      // ∫₀^(1/a) ∫_(a x²)^x (x+y) dy dx
      const vol = (1 / (8 * Math.pow(p.a, 3))) + (1 / (30 * Math.pow(p.a, 3))) * 0 +
        (() => {
          // Exact: ∫₀^(1/a) [ x(x - a x²) + 0.5(x² - a² x⁴) ] dx = (1/3 - 1/4)/a³ + 0.5*(1/3 - 1/5)/a³ = (1/12 + 1/15)/a³ = 3/20 / a³
          return 0.15 / Math.pow(p.a, 3);
        })();
      const areaPolar = 0.25 * Math.PI * p.R * p.R;
      const volCampana = Math.PI * (1 - Math.exp(-p.R * p.R));
      return { p, xInt, areaD, vol, areaPolar, volCampana };
    },
    buildPanels(st) {
      const xg = linspace(0, st.xInt, 80);
      const xFull = linspace(0, 2.2, 90);
      const regPts = [
        ...xg.map((x) => [x, x]),
        ...[...xg].reverse().map((x) => [x, st.p.a * x * x]),
      ];
      const th = linspace(0, Math.PI / 2, 60);
      const polarPts = [[0, 0], ...th.map((t) => [st.p.R * Math.cos(t), st.p.R * Math.sin(t)]), [0, 0]];
      return [
        {
          id: 'reg-tipo1',
          title: '1. Región D: a·x² ≤ y ≤ x',
          domain: { xmin: 0, xmax: 2.2, ymin: 0, ymax: 2.2, xlabel: 'x', ylabel: 'y' },
          curves: [
            { id: 'd-fill', pts: regPts, color: C.primary, fill: C.primary, fillOpacity: 0.24, closed: true, width: 0 },
            { id: 'yx', pts: xFull.map((x) => [x, x]), color: C.primary, width: 2.5, label: 'y = x' },
            { id: 'yax2', pts: xFull.map((x) => [x, st.p.a * x * x]), color: C.rose, width: 2.5, label: 'y = a·x²' },
          ],
          guides: [{ x1: st.xInt, y1: 0, x2: st.xInt, y2: st.xInt, color: C.amber }],
          points: [{ x: st.xInt, y: st.xInt, color: C.amber, label: `(1/a=${st.xInt.toFixed(2)})`, r: 6.5, priority: 10 }],
          labels: [],
        },
        {
          id: 'seccion',
          title: '2. Sección Transversal A(x) = ∫(x+y)dy',
          domain: { xmin: 0, xmax: 2.2, ymin: 0, ymax: 3.5, xlabel: 'x', ylabel: 'A(x)' },
          curves: [
            { id: 'ax-fill', pts: [[0, 0], ...xg.map((x) => [x, x * (x - st.p.a * x * x) + 0.5 * (x * x - st.p.a * st.p.a * Math.pow(x, 4))]), [st.xInt, 0]], color: C.macro, fill: C.macro, fillOpacity: 0.22, closed: true, width: 0 },
            { id: 'ax', pts: xg.map((x) => [x, x * (x - st.p.a * x * x) + 0.5 * (x * x - st.p.a * st.p.a * Math.pow(x, 4))]), color: C.macro, width: 2.8, label: 'A(x)' },
          ],
          guides: [],
          points: [{ x: st.xInt * 0.65, y: (st.xInt * 0.65) * ((st.xInt * 0.65) - st.p.a * (st.xInt * 0.65) ** 2) + 0.5 * ((st.xInt * 0.65) ** 2 - st.p.a ** 2 * (st.xInt * 0.65) ** 4), color: C.amber, label: `Vol=${st.vol.toFixed(3)}`, r: 6, priority: 10 }],
          labels: [],
        },
        {
          id: 'polar',
          title: `3. Cuadrante Polar (0 ≤ r ≤ ${st.p.R.toFixed(2)})`,
          domain: { xmin: 0, xmax: 3.2, ymin: 0, ymax: 3.2, xlabel: 'x = r cos θ', ylabel: 'y = r sin θ' },
          curves: [
            { id: 'p-fill', pts: polarPts, color: C.violet, fill: C.violet, fillOpacity: 0.22, closed: true, width: 2.6, label: `R=${st.p.R.toFixed(2)}` },
          ],
          guides: [{ x1: 0, y1: 0, x2: st.p.R * Math.cos(Math.PI / 4), y2: st.p.R * Math.sin(Math.PI / 4), color: C.amber }],
          points: [{ x: st.p.R * Math.cos(Math.PI / 4), y: st.p.R * Math.sin(Math.PI / 4), color: C.amber, label: `r=${st.p.R.toFixed(2)}`, r: 6, priority: 10 }],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Área región D', val: st.areaD.toFixed(3), delta: `Corte x = ${st.xInt.toFixed(2)}` },
        { k: 'Volumen ∬(x+y)dA', val: st.vol.toFixed(3), delta: 'Tipo I / Tipo II' },
        { k: 'Área cuadrante polar', val: st.areaPolar.toFixed(3), delta: `∬e⁻ʳ² r dr dθ = ${(st.volCampana / 4).toFixed(3)}` },
      ];
    },
  };

  // =========================================================================
  // 20. ELECCIÓN DEL CONSUMIDOR Y SLUTSKY (Microeconomía I — Clases 07–10)
  // =========================================================================
  const SLUTSKY = {
    id: 'slutsky-consumidor',
    title: 'Elección del Consumidor y Descomposición de Slutsky',
    caption: 'Cambia p₁, p₂, I o α para observar el giro presupuestario, la cesta compensada de Slutsky (B) que separa Efecto Sustitución y Efecto Renta, la Demanda Marshalliana y la Curva de Engel.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { p1: 2.5, p2: 4.0, I: 100, alpha: 0.50 },
    sliders: [
      { key: 'p1', label: 'Precio bien 1 (p₁)', min: 1.0, max: 10.0, step: 0.25, fmt: (v) => v.toFixed(2) },
      { key: 'p2', label: 'Precio bien 2 (p₂)', min: 1.0, max: 10.0, step: 0.25, fmt: (v) => v.toFixed(2) },
      { key: 'I', label: 'Ingreso (I)', min: 40, max: 160, step: 5, fmt: (v) => '$' + Math.round(v) },
      { key: 'alpha', label: 'Preferencia (α)', min: 0.20, max: 0.80, step: 0.05, fmt: (v) => v.toFixed(2) },
    ],
    presets: [
      { label: 'Base (p₁=4)', params: { p1: 4.0, p2: 4.0, I: 100, alpha: 0.50 } },
      { label: 'Caída de p₁ (4 → 2)', params: { p1: 2.0, p2: 4.0, I: 100, alpha: 0.50 } },
      { label: 'Alza de ingreso (I ↑)', params: { p1: 4.0, p2: 4.0, I: 145, alpha: 0.50 } },
    ],
    solve(p) {
      const x1 = (p.alpha * p.I) / p.p1;
      const x2 = ((1 - p.alpha) * p.I) / p.p2;
      const U = Math.pow(x1, p.alpha) * Math.pow(x2, 1 - p.alpha);
      const x1_0 = (p.alpha * 100) / 4.0;
      const x2_0 = ((1 - p.alpha) * 100) / 4.0;
      const I_comp = p.p1 * x1_0 + p.p2 * x2_0;
      const x1_B = (p.alpha * I_comp) / p.p1;
      const x2_B = ((1 - p.alpha) * I_comp) / p.p2;
      return { p, x1, x2, U, x1_0, x2_0, I_comp, x1_B, x2_B, es: x1_B - x1_0, er: x1 - x1_B };
    },
    buildPanels(st) {
      const { p1, p2, I, alpha } = st.p;
      const xmax = 55;
      const ymax = 45;
      const indiff = (Uval) => linspace(1.2, xmax, 120).map((x) => [x, Math.pow(Uval / Math.pow(x, alpha), 1 / (1 - alpha))]).filter((pt) => pt[1] <= ymax);
      const pgrid = linspace(1.0, 10.0, 80);
      const igrid = linspace(40, 160, 60);
      return [
        {
          id: 'opt',
          title: '1. Óptimo y Slutsky (x₁, x₂)',
          domain: { xmin: 0, xmax: xmax, ymin: 0, ymax: ymax, xlabel: 'Bien 1 (x₁)', ylabel: 'Bien 2 (x₂)' },
          curves: [
            { id: 'r0', pts: [[0, 100 / 4], [100 / 4, 0]], color: C.muted, dashed: true, width: 1.5, ghost: true, label: 'Base' },
            { id: 'rs', pts: [[0, st.I_comp / p2], [st.I_comp / p1, 0]], color: C.amber, dashed: true, width: 1.8, label: 'Comp. Slutsky' },
            { id: 'r1', pts: [[0, I / p2], [I / p1, 0]], color: C.macro, width: 2.6, label: 'Recta' },
            { id: 'u1', pts: indiff(st.U), color: C.primary, width: 2.4, label: 'U*' },
          ],
          guides: [
            { x1: st.x1, y1: 0, x2: st.x1, y2: st.x2, color: C.primary },
            { x1: 0, y1: st.x2, x2: st.x1, y2: st.x2, color: C.primary },
          ],
          points: [
            { x: st.x1_0, y: st.x2_0, color: C.muted, label: 'A (base)', r: 5, ghost: true },
            { x: st.x1_B, y: st.x2_B, color: C.amber, label: 'B (Slutsky)', r: 5.5 },
            { x: st.x1, y: st.x2, color: C.primary, label: 'C*', r: 7, priority: 10 },
          ],
          labels: [],
        },
        {
          id: 'dem',
          title: '2. Demanda Marshalliana x₁(p₁)',
          domain: { xmin: 1, xmax: 10, ymin: 0, ymax: 55, xlabel: 'Precio p₁', ylabel: 'Cantidad x₁*' },
          curves: [
            { id: 'd1', pts: pgrid.map((px) => [px, (alpha * I) / px]), color: C.macro, width: 2.8, label: 'x₁(p₁)' },
          ],
          guides: [{ x1: p1, y1: 0, x2: p1, y2: st.x1, color: C.primary }],
          points: [{ x: p1, y: st.x1, color: C.primary, label: `(${p1.toFixed(1)}, ${st.x1.toFixed(1)})`, r: 6.5, priority: 10 }],
          labels: [],
        },
        {
          id: 'eng',
          title: '3. Curva de Engel x₁(I)',
          domain: { xmin: 40, xmax: 160, ymin: 0, ymax: 55, xlabel: 'Ingreso (I)', ylabel: 'Cantidad x₁*' },
          curves: [
            { id: 'e1', pts: igrid.map((inc) => [inc, (alpha * inc) / p1]), color: C.violet, width: 2.8, label: 'Engel' },
          ],
          guides: [{ x1: I, y1: 0, x2: I, y2: st.x1, color: C.violet }],
          points: [{ x: I, y: st.x1, color: C.violet, label: `x₁=${st.x1.toFixed(1)}`, r: 6.5, priority: 10 }],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Cesta C* (x₁, x₂)', val: `(${st.x1.toFixed(1)}, ${st.x2.toFixed(1)})`, delta: '' },
        { k: 'Ef. Sustitución (B−A)', val: (st.es >= 0 ? '+' : '') + st.es.toFixed(2), delta: '' },
        { k: 'Ef. Renta (C−B)', val: (st.er >= 0 ? '+' : '') + st.er.toFixed(2), delta: '' },
        { k: 'Utilidad U*', val: st.U.toFixed(2), delta: '' },
      ];
    },
  };

  // =========================================================================
  // 21. EQUILIBRIO PARCIAL, INCIDENCIA Y LAFFER (Microeconomía I — Clases 19–20)
  // =========================================================================
  const EQUILIBRIO_IMP = {
    id: 'equilibrio-impuestos',
    title: 'Equilibrio Parcial, Incidencia Fiscal y Pérdida de Eficiencia',
    caption: 'Ajusta el impuesto unitario t y las pendientes de demanda (b) y oferta (d) para ver quién absorbe realmente la carga fiscal, cómo crece el triángulo de Harberger (PIE) y la curva de Laffer.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { t: 18, b: 1.5, d: 1.0 },
    sliders: [
      { key: 't', label: 'Impuesto unitario (t)', min: 0, max: 45, step: 1, fmt: (v) => '$' + Math.round(v) },
      { key: 'b', label: 'Pendiente Demanda (b)', min: 0.5, max: 3.0, step: 0.1, fmt: (v) => v.toFixed(1) },
      { key: 'd', label: 'Pendiente Oferta (d)', min: 0.5, max: 3.0, step: 0.1, fmt: (v) => v.toFixed(1) },
    ],
    presets: [
      { label: 'Sin impuesto (t=0)', params: { t: 0, b: 1.5, d: 1.0 } },
      { label: 'Demanda inelástica (b=2.6)', params: { t: 20, b: 2.6, d: 0.8 } },
      { label: 'Oferta inelástica (d=2.6)', params: { t: 20, b: 0.8, d: 2.6 } },
    ],
    solve(p) {
      const qStar = 90.0 / (p.b + p.d);
      const pStar = 10.0 + p.d * qStar;
      const qt = Math.max(0, (90.0 - p.t) / (p.b + p.d));
      const pc = 100.0 - p.b * qt;
      const pv = 10.0 + p.d * qt;
      const rev = p.t * qt;
      const pie = 0.5 * p.t * (qStar - qt);
      const shareCons = p.b / (p.b + p.d);
      return { p, qStar, pStar, qt, pc, pv, rev, pie, shareCons };
    },
    buildPanels(st) {
      const { t, b, d } = st.p;
      const qmax = 65;
      const qg = linspace(0, qmax, 100);
      const tg = linspace(0, 50, 60);
      return [
        {
          id: 'eq',
          title: '1. Mercado y Cuña Fiscal',
          domain: { xmin: 0, xmax: qmax, ymin: 0, ymax: 110, xlabel: 'Cantidad (Q)', ylabel: 'Precio (P)' },
          curves: [
            { id: 'dem', pts: qg.map((q) => [q, 100 - b * q]).filter((pt) => pt[1] >= 0), color: C.macro, width: 2.8, label: 'Demanda' },
            { id: 'sup', pts: qg.map((q) => [q, 10 + d * q]).filter((pt) => pt[1] <= 110), color: C.secondary, width: 2.6, label: 'Oferta' },
            { id: 'supt', pts: qg.map((q) => [q, 10 + t + d * q]).filter((pt) => pt[1] <= 110), color: C.rose, dashed: true, width: 2.2, label: 'S + t' },
          ],
          guides: [
            { x1: st.qt, y1: 0, x2: st.qt, y2: st.pc, color: C.amber },
            { x1: 0, y1: st.pc, x2: st.qt, y2: st.pc, color: C.macro },
            { x1: 0, y1: st.pv, x2: st.qt, y2: st.pv, color: C.secondary },
          ],
          points: [
            { x: st.qStar, y: st.pStar, color: C.muted, label: 'E*', r: 5.5, ghost: true },
            { x: st.qt, y: st.pc, color: C.macro, label: `Pc=${st.pc.toFixed(0)}`, r: 6.5, priority: 10 },
            { x: st.qt, y: st.pv, color: C.secondary, label: `Pv=${st.pv.toFixed(0)}`, r: 6.5 },
          ],
          labels: [],
        },
        {
          id: 'laf',
          title: '2. Recaudación T(t) (Curva de Laffer)',
          domain: { xmin: 0, xmax: 50, ymin: 0, ymax: 1200, xlabel: 'Impuesto (t)', ylabel: 'Recaudación (T)' },
          curves: [
            { id: 'laffer', pts: tg.map((ti) => [ti, ti * Math.max(0, (90 - ti) / (b + d))]), color: C.primary, width: 2.8, label: 'T(t)' },
          ],
          guides: [{ x1: t, y1: 0, x2: t, y2: st.rev, color: C.primary }],
          points: [{ x: t, y: st.rev, color: C.primary, label: `T=${st.rev.toFixed(0)}`, r: 6.5, priority: 10 }],
          labels: [],
        },
        {
          id: 'pie',
          title: '3. Pérdida Irrecuperable PIE(t)',
          domain: { xmin: 0, xmax: 50, ymin: 0, ymax: 600, xlabel: 'Impuesto (t)', ylabel: 'PIE (Harberger)' },
          curves: [
            { id: 'dwl', pts: tg.map((ti) => { const dq = Math.min(90 / (b + d), ti / (b + d)); return [ti, 0.5 * ti * dq]; }), color: C.rose, width: 2.8, label: 'PIE(t)' },
          ],
          guides: [{ x1: t, y1: 0, x2: t, y2: st.pie, color: C.rose }],
          points: [{ x: t, y: st.pie, color: C.rose, label: `PIE=${st.pie.toFixed(0)}`, r: 6.5, priority: 10 }],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Cantidad Qₜ (vs Q*)', val: `${st.qt.toFixed(1)} (${st.qStar.toFixed(1)})`, delta: '' },
        { k: 'Carga consumidor', val: (st.shareCons * 100).toFixed(0) + '%', delta: '' },
        { k: 'Recaudación T', val: st.rev.toFixed(1), delta: '' },
        { k: 'Pérdida PIE', val: st.pie.toFixed(1), delta: '' },
      ];
    },
  };

  // =========================================================================
  // 22. INTEGRACIÓN POR PARTES Y FLUJO DESCONTADO (Matemáticas III — Clase 01)
  // =========================================================================
  const FLUJO_PARTES = {
    id: 'flujo-partes-descuento',
    title: 'Integración por Partes: Valor Presente de Flujo Creciente ∫ R₀t e^(−rt) dt',
    caption: 'Explora cómo la tasa de descuento r domina al crecimiento lineal R₀t y hace converger el valor presente acumulado hacia la perpetuidad R₀/r².',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { R0: 100, r: 0.12, T: 15 },
    sliders: [
      { key: 'R0', label: 'Pendiente del flujo (R₀)', min: 40, max: 200, step: 10, fmt: (v) => v.toFixed(0) },
      { key: 'r', label: 'Tasa de descuento (r)', min: 0.04, max: 0.30, step: 0.01, fmt: (v) => `${(v * 100).toFixed(0)}%` },
      { key: 'T', label: 'Horizonte (T años)', min: 4, max: 25, step: 1, fmt: (v) => v.toFixed(0) },
    ],
    presets: [
      { label: 'Base (R₀=100, r=12%)', params: { R0: 100, r: 0.12, T: 15 } },
      { label: 'Descuento alto (r=22%)', params: { R0: 100, r: 0.22, T: 15 } },
      { label: 'Descuento bajo (r=6%)', params: { R0: 100, r: 0.06, T: 20 } },
    ],
    solve(p) {
      const vp = (t) => p.R0 * ((1 - Math.exp(-p.r * t)) / (p.r ** 2) - (t * Math.exp(-p.r * t)) / p.r);
      const vpT = vp(p.T);
      const vpInf = p.R0 / (p.r ** 2);
      return { p, vp, vpT, vpInf };
    },
    buildPanels(st) {
      const tg = linspace(0, 25, 160);
      const ts = linspace(0, st.p.T, 100);
      const f = (t) => st.p.R0 * t * Math.exp(-st.p.r * t);
      const nom = (t) => st.p.R0 * t;
      const ymax1 = Math.max(800, st.p.R0 * 12);
      const ymax2 = Math.min(25000, Math.max(2500, st.vpInf * 1.18));

      return [
        {
          id: 'vp-flow',
          title: '1. Flujo Nominal vs Descontado',
          domain: { xmin: 0, xmax: 25, ymin: 0, ymax: ymax1, xlabel: 't (años)', ylabel: 'Flujo' },
          fills: [
            { upper: ts.map((t) => [t, f(t)]), lower: ts.map((t) => [t, 0]), color: 'rgba(2,132,199,0.22)' },
          ],
          curves: [
            { id: 'nom', pts: tg.map((t) => [t, Math.min(ymax1 * 1.1, nom(t))]), color: C.muted, dashed: true, width: 1.8, label: 'R₀t' },
            { id: 'desc', pts: tg.map((t) => [t, f(t)]), color: C.primary, width: 2.8, label: 'R₀t e^(−rt)' },
          ],
          guides: [{ x1: st.p.T, y1: 0, x2: st.p.T, y2: f(st.p.T), color: C.amber }],
          points: [{ x: st.p.T, y: f(st.p.T), color: C.amber, label: `T=${st.p.T}`, r: 6, priority: 10 }],
          labels: [],
        },
        {
          id: 'vp-accum',
          title: '2. Valor Presente Acumulado VP(t)',
          domain: { xmin: 0, xmax: 25, ymin: 0, ymax: ymax2, xlabel: 'Horizonte t', ylabel: 'VP(t)' },
          curves: [
            { id: 'inf', pts: [[0, st.vpInf], [25, st.vpInf]], color: C.rose, dashed: true, width: 1.8, label: 'R₀/r²' },
            { id: 'vp', pts: tg.map((t) => [t, st.vp(t)]), color: C.macro, width: 2.8, label: 'VP(t)' },
          ],
          guides: [{ x1: st.p.T, y1: 0, x2: st.p.T, y2: st.vpT, color: C.amber }],
          points: [{ x: st.p.T, y: st.vpT, color: C.amber, label: `VP=${st.vpT.toFixed(0)}`, r: 6.5, priority: 10 }],
          labels: [],
        },
        {
          id: 'vp-peak',
          title: '3. Perpetuidad Límite R₀/r²',
          domain: { xmin: 0.04, xmax: 0.30, ymin: 0, ymax: 18000, xlabel: 'Tasa r', ylabel: 'Perpetuidad R₀/r²' },
          curves: [
            { id: 'perp', pts: linspace(0.05, 0.30, 80).map((r) => [r, Math.min(18000, st.p.R0 / (r * r))]), color: C.secondary, width: 2.6, label: 'R₀/r²' },
          ],
          guides: [{ x1: st.p.r, y1: 0, x2: st.p.r, y2: Math.min(18000, st.vpInf), color: C.amber }],
          points: [{ x: st.p.r, y: Math.min(18000, st.vpInf), color: C.amber, label: `r=${(st.p.r * 100).toFixed(0)}%`, r: 6.5, priority: 10 }],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'VP(T) acumulado', val: st.vpT.toFixed(1), delta: `${((st.vpT / st.vpInf) * 100).toFixed(1)}% de perpetuidad` },
        { k: 'Perpetuidad (T→∞)', val: st.vpInf.toFixed(1), delta: 'R₀ / r²' },
        { k: 'Pico del flujo t*', val: (1 / st.p.r).toFixed(2) + ' años', delta: 't* = 1/r' },
      ];
    },
  };

  // =========================================================================
  // 23. SRAFFA: FRONTERA w-r Y MERCANCÍA COMPUESTA PATRÓN (Economía Clásica)
  // =========================================================================
  const SRAFFA_MCP = {
    id: 'sraffa-mcp-frontera',
    title: 'Sraffa: Frontera Salario–Beneficio y Mercancía Compuesta Patrón',
    caption: 'Explora cómo la composición relativa de capital γ = a₁₂l₂ − a₂₂l₁ curva la frontera w–r, mientras que en el Producto Neto Patrón (PNP) la relación r = R(1 − ω) es siempre lineal.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { omega: 0.60, a12: 0.10, a22: 0.30 },
    sliders: [
      { key: 'omega', label: 'Salario en PNP (ω)', min: 0.0, max: 1.0, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'a12', label: 'Insumo a₁₂ (hierro en trigo)', min: 0.02, max: 0.45, step: 0.02, fmt: (v) => v.toFixed(2) },
      { key: 'a22', label: 'Insumo a₂₂ (hierro en hierro)', min: 0.15, max: 0.45, step: 0.02, fmt: (v) => v.toFixed(2) },
    ],
    presets: [
      { label: 'Sraffa ω=0.60', params: { omega: 0.60, a12: 0.10, a22: 0.30 } },
      { label: 'Composiciones iguales (γ≈0)', params: { omega: 0.50, a12: 0.15, a22: 0.30 } },
      { label: 'Alta intensidad hierro (γ>0)', params: { omega: 0.40, a12: 0.40, a22: 0.20 } },
    ],
    solve(p) {
      // Matriz A 2x2 con a11 = 0.12, a21 = 0.40, l1 = 0.20, l2 = 0.40
      const a11 = 0.12, a21 = 0.40, l1 = 0.20, l2 = 0.40;
      const tr = a11 + p.a22;
      const det = a11 * p.a22 - p.a12 * a21;
      const disc = Math.max(0, tr * tr - 4 * det);
      const lambdaMax = 0.5 * (tr + Math.sqrt(disc));
      const R = (1 - lambdaMax) / lambdaMax;
      const rStar = R * (1 - p.omega);
      const gamma = p.a12 * l2 - p.a22 * l1;
      // Frontera w(r) = (1 - (a11 + a22)(1+r) + det*(1+r)^2) / (l1 + gamma*(1+r)) aprox normalizado p1=1:
      const wFn = (r) => {
        const u = 1 + r;
        const num = 1 - tr * u + det * u * u;
        const den = l1 + (p.a12 * l2 - p.a22 * l1) * u;
        return den > 0.02 ? Math.max(0, num / den) : 0;
      };
      const wStar = wFn(rStar);
      // Precio relativo p2/p1 en r:
      const p2Fn = (r) => {
        const u = 1 + r;
        const den = 1 - p.a22 * u;
        return den > 0.05 ? (a21 * u + l2 * wFn(r)) / den : 6.0;
      };
      return { p, lambdaMax, R, rStar, gamma, wFn, wStar, p2Fn };
    },
    buildPanels(st) {
      const rg = linspace(0, st.R * 0.99, 100);
      const og = linspace(0, 1, 60);
      const wMax = st.wFn(0);
      const ymax1 = Math.max(3.5, wMax * 1.15);

      return [
        {
          id: 'sraffa-wr',
          title: '1. Frontera w(r) (Numerario bien 1)',
          domain: { xmin: 0, xmax: Math.max(1.2, st.R * 1.1), ymin: 0, ymax: ymax1, xlabel: 'Tasa r', ylabel: 'Salario w' },
          curves: [
            { id: 'wr', pts: rg.map((r) => [r, Math.min(ymax1, st.wFn(r))]), color: C.primary, width: 2.7, label: 'w(r)' },
          ],
          guides: [{ x1: st.rStar, y1: 0, x2: st.rStar, y2: st.wStar, color: C.amber }],
          points: [{ x: st.rStar, y: st.wStar, color: C.amber, label: `r*=${(st.rStar * 100).toFixed(1)}%`, r: 6.5, priority: 10 }],
          labels: [],
        },
        {
          id: 'sraffa-pnp',
          title: '2. Recta Patrón r = R(1 − ω)',
          domain: { xmin: 0, xmax: 1.05, ymin: 0, ymax: Math.max(1.5, st.R * 1.15), xlabel: 'Participación ω', ylabel: 'Tasa r' },
          curves: [
            { id: 'lin', pts: og.map((o) => [o, st.R * (1 - o)]), color: C.macro, width: 2.8, label: 'R(1−ω)' },
          ],
          guides: [{ x1: st.p.omega, y1: 0, x2: st.p.omega, y2: st.rStar, color: C.amber }],
          points: [{ x: st.p.omega, y: st.rStar, color: C.amber, label: `ω=${st.p.omega.toFixed(2)}`, r: 6.5, priority: 10 }],
          labels: [],
        },
        {
          id: 'sraffa-px',
          title: '3. Precio Relativo p₂/p₁ y MCP',
          domain: { xmin: 0, xmax: Math.max(1.2, st.R * 1.1), ymin: 0, ymax: 4.5, xlabel: 'Tasa r', ylabel: 'Precios' },
          curves: [
            { id: 'p2', pts: rg.map((r) => [r, Math.min(4.5, st.p2Fn(r))]), color: C.amber, width: 2.5, label: 'p₂/p₁' },
            { id: 'pmcp', pts: [[0, 1.0], [st.R, 1.0]], color: C.macro, dashed: true, width: 2.2, label: 'P_MCP=1' },
          ],
          guides: [{ x1: st.rStar, y1: 0, x2: st.rStar, y2: Math.min(4.5, st.p2Fn(st.rStar)), color: C.amber }],
          points: [{ x: st.rStar, y: Math.min(4.5, st.p2Fn(st.rStar)), color: C.amber, label: `p₂=${st.p2Fn(st.rStar).toFixed(2)}`, r: 6, priority: 10 }],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Razón patrón R', val: `${(st.R * 100).toFixed(1)}%`, delta: `λ* = ${st.lambdaMax.toFixed(3)}` },
        { k: 'Tasa de beneficio r*', val: `${(st.rStar * 100).toFixed(1)}%`, delta: `ω = ${st.p.omega.toFixed(2)}` },
        { k: 'Curvatura γ', val: st.gamma.toFixed(3), delta: Math.abs(st.gamma) < 0.005 ? 'Lineal (γ≈0)' : st.gamma > 0 ? 'Convexa (γ>0)' : 'Cóncava (γ<0)' },
      ];
    },
  };

  // =========================================================================
  // 24. GRAVITACIÓN DE BOGGIO Y DEMANDA EFECTIVA (Economía Clásica)
  // =========================================================================
  const GRAVITACION_BOGGIO = {
    id: 'gravitacion-boggio-torrens',
    title: 'Gravitación Clásica: Demanda Efectiva yᵢₜ·pᵢₜ = D y Convergencia',
    caption: 'Simula cómo el precio de mercado gravita hacia el precio natural p* sobre la hipérbola de demanda efectiva ante choques iniciales de oferta y₀.',
    defaultLayout: '3',
    supportedLayouts: ['3'],
    defaults: { y0: 3.0, D: 36.0, alpha: 0.38 },
    sliders: [
      { key: 'y0', label: 'Oferta inicial (y₀)', min: 2.0, max: 18.0, step: 0.5, fmt: (v) => v.toFixed(1) },
      { key: 'D', label: 'Demanda efectiva (D)', min: 20.0, max: 60.0, step: 2.0, fmt: (v) => v.toFixed(0) },
      { key: 'alpha', label: 'Velocidad de ajuste (α)', min: 0.15, max: 0.85, step: 0.05, fmt: (v) => v.toFixed(2) },
    ],
    presets: [
      { label: 'Escasez (y₀=3, D=36)', params: { y0: 3.0, D: 36.0, alpha: 0.38 } },
      { label: 'Abundancia (y₀=15, D=36)', params: { y0: 15.0, D: 36.0, alpha: 0.38 } },
      { label: 'Ajuste rápido (α=0.75)', params: { y0: 3.0, D: 36.0, alpha: 0.75 } },
    ],
    solve(p) {
      const pStar = 4.0;
      const yStar = p.D / pStar;
      const trajP = [];
      const trajY = [];
      let y = p.y0;
      for (let t = 0; t <= 12; t++) {
        const pr = p.D / y;
        trajP.push([t, pr]);
        trajY.push([t, y]);
        // Ajuste clásico: oferta responde a desviación de precio respecto a p*
        y = Math.max(1.0, y + p.alpha * (pr - pStar) * (y / pStar));
      }
      return { p, pStar, yStar, p0: p.D / p.y0, trajP, trajY };
    },
    buildPanels(st) {
      const yg = linspace(2.0, 19.0, 140);
      return [
        {
          id: 'grav-hip',
          title: '1. Hipérbola de Demanda Efectiva y·p = D',
          domain: { xmin: 1.5, xmax: 19.5, ymin: 0, ymax: 18, xlabel: 'Cantidad yᵢₜ', ylabel: 'Precio pᵢₜ' },
          curves: [
            { id: 'hip', pts: yg.map((y) => [y, Math.min(18, st.p.D / y)]), color: C.primary, width: 2.7, label: `y·p=${st.p.D}` },
          ],
          guides: [{ x1: st.yStar, y1: 0, x2: st.yStar, y2: st.pStar, color: C.macro }],
          points: [
            { x: st.p.y0, y: Math.min(18, st.p0), color: C.amber, label: 'Inicial', r: 6, priority: 9 },
            { x: st.yStar, y: st.pStar, color: C.macro, label: `E*(${st.yStar.toFixed(1)}, 4)`, r: 6.5, priority: 10 },
          ],
          labels: [],
        },
        {
          id: 'grav-pt',
          title: '2. Gravitación del Precio pᵢₜ → p*',
          domain: { xmin: 0, xmax: 12, ymin: 0, ymax: 18, xlabel: 'Período t', ylabel: 'pᵢₜ' },
          curves: [
            { id: 'ps', pts: [[0, st.pStar], [12, st.pStar]], color: C.macro, dashed: true, width: 1.8, label: 'p*=4' },
            { id: 'pt', pts: st.trajP.map(([t, p]) => [t, Math.min(18, p)]), color: C.amber, width: 2.6, label: 'pᵢₜ' },
          ],
          guides: [],
          points: st.trajP.slice(-1).map(([t, p]) => ({ x: t, y: Math.min(18, p), color: C.amber, label: p.toFixed(2), r: 5.5, priority: 10 })),
          labels: [],
        },
        {
          id: 'grav-yt',
          title: '3. Ajuste de Cantidades yᵢₜ → y*',
          domain: { xmin: 0, xmax: 12, ymin: 0, ymax: 20, xlabel: 'Período t', ylabel: 'yᵢₜ' },
          curves: [
            { id: 'ys', pts: [[0, st.yStar], [12, st.yStar]], color: C.macro, dashed: true, width: 1.8, label: `y*=${st.yStar.toFixed(1)}` },
            { id: 'yt', pts: st.trajY, color: C.secondary, width: 2.6, label: 'yᵢₜ' },
          ],
          guides: [],
          points: st.trajY.slice(-1).map(([t, y]) => ({ x: t, y, color: C.secondary, label: y.toFixed(2), r: 5.5, priority: 10 })),
          labels: [],
        },
      ];
    },
    stats(st) {
      const lastP = st.trajP[st.trajP.length - 1][1];
      const lastY = st.trajY[st.trajY.length - 1][1];
      return [
        { k: 'Equilibrio natural', val: `(y*=${st.yStar.toFixed(1)}, p*=4.0)`, delta: `D = ${st.p.D.toFixed(0)}` },
        { k: 'Precio inicial p₀', val: st.p0.toFixed(2), delta: st.p0 > st.pStar ? 'Escasez inicial' : 'Abundancia inicial' },
        { k: 'Estado en t=12', val: `(y=${lastY.toFixed(2)}, p=${lastP.toFixed(2)})`, delta: Math.abs(lastP - st.pStar) < 0.15 ? 'Convergió' : 'Oscilando' },
      ];
    },
  };


  // =========================================================================
  // MICROECONOMÍA II (1503703) — 6 Modelos Interactivos Eco-Lab
  // =========================================================================

  const MICRO2_EDGEWORTH = {
    id: 'micro2-edgeworth-walras',
    title: 'Caja de Edgeworth y Equilibrio Walrasiano',
    defaults: { alpha: 0.5, beta: 0.5, wxA: 8, wyA: 2 },
    sliders: [
      { key: 'alpha', label: 'α (peso X en Agente A)', min: 0.2, max: 0.8, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'beta', label: 'β (peso X en Agente B)', min: 0.2, max: 0.8, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'wxA', label: 'Dotación inicial ωxᴬ', min: 1, max: 9, step: 0.5, fmt: (v) => v.toFixed(1) },
      { key: 'wyA', label: 'Dotación inicial ωyᴬ', min: 1, max: 9, step: 0.5, fmt: (v) => v.toFixed(1) },
    ],
    presets: [
      { label: 'Simétrico (α=β=0.5)', params: { alpha: 0.5, beta: 0.5, wxA: 8, wyA: 2 } },
      { label: 'Sesgo en gustos (α=0.7, β=0.3)', params: { alpha: 0.7, beta: 0.3, wxA: 8, wyA: 2 } },
      { label: 'Dotación en el núcleo', params: { alpha: 0.5, beta: 0.5, wxA: 5, wyA: 5 } },
    ],
    solve(p) {
      const Xtot = 10, Ytot = 10;
      const wxB = Xtot - p.wxA, wyB = Ytot - p.wyA;
      // Py = 1 => Px = [alpha*wyA + beta*wyB] / [(1-alpha)*wxA + (1-beta)*wxB]
      const num = p.alpha * p.wyA + p.beta * wyB;
      const den = (1 - p.alpha) * p.wxA + (1 - p.beta) * wxB;
      const px_py = num / Math.max(den, 1e-6);
      const mA = px_py * p.wxA + p.wyA;
      const mB = px_py * wxB + wyB;
      const xA = (p.alpha * mA) / px_py;
      const yA = (1 - p.alpha) * mA;
      const xB = Xtot - xA, yB = Ytot - yA;
      return { p, Xtot, Ytot, wxB, wyB, px_py, xA, yA, xB, yB };
    },
    buildPanels(st, base) {
      const { Xtot, Ytot, p, px_py, xA, yA } = st;
      // Curva de contrato: yA = [(1-a)*b*Ytot*xA] / [a*(1-b)*(Xtot-xA) + (1-a)*b*xA]
      const ccPts = [];
      for (let i = 0; i <= 50; i++) {
        const x = (i / 50) * Xtot;
        const n = (1 - p.alpha) * p.beta * Ytot * x;
        const d = p.alpha * (1 - p.beta) * (Xtot - x) + (1 - p.alpha) * p.beta * x;
        ccPts.push([x, d > 1e-6 ? n / d : Ytot]);
      }
      // Recta presupuestaria desde dotación: y = wyA - px_py*(x - wxA)
      const budPts = [];
      for (let i = 0; i <= 40; i++) {
        const x = (i / 40) * Xtot;
        const y = p.wyA - px_py * (x - p.wxA);
        if (y >= 0 && y <= Ytot) budPts.push([x, y]);
      }
      // Indiferencia A en equilibrio: x^a * y^(1-a) = uA*
      const uA = Math.pow(xA, p.alpha) * Math.pow(yA, 1 - p.alpha);
      const icAPts = [];
      for (let i = 1; i <= 50; i++) {
        const x = 0.2 + (i / 50) * (Xtot - 0.3);
        const y = Math.pow(uA / Math.pow(x, p.alpha), 1 / (1 - p.alpha));
        if (y >= 0 && y <= Ytot) icAPts.push([x, y]);
      }
      return [
        {
          id: 'edgeworth',
          title: 'Caja de Edgeworth (Agente A)',
          domain: { xmin: 0, xmax: Xtot, ymin: 0, ymax: Ytot, xlabel: 'Bien X (Agente A)', ylabel: 'Bien Y (Agente A)' },
          curves: [
            { id: 'cc', pts: ccPts, color: C.secondary, width: 2.4 },
            { id: 'bud', pts: budPts, color: C.amber, width: 1.8, dashed: true },
            { id: 'ica', pts: icAPts, color: C.macro, width: 2.1 },
          ],
          points: [
            { id: 'w', x: p.wxA, y: p.wyA, color: C.rose, r: 5 },
            { id: 'eq', x: xA, y: yA, color: C.primary, r: 6 },
          ],
          labels: [
            { text: 'ω', x: p.wxA, y: p.wyA, color: C.rose, anchor: 'end' },
            { text: 'E*', x: xA, y: yA, color: C.primary, anchor: 'start' },
          ],
        },
        {
          id: 'prices',
          title: 'Exceso de Demanda Netos Zx(Px/Py)',
          domain: { xmin: 0.2, xmax: 3.5, ymin: -8, ymax: 8, xlabel: 'Precio relativo Px / Py', ylabel: 'Exceso de demanda Zx' },
          curves: [
            {
              id: 'zx',
              pts: Array.from({ length: 45 }, (_, i) => {
                const pr = 0.25 + (i / 44) * 3.1;
                const mA_ = pr * p.wxA + p.wyA;
                const mB_ = pr * st.wxB + st.wyB;
                const zx = (p.alpha * mA_ + p.beta * mB_) / pr - Xtot;
                return [pr, Math.max(-8, Math.min(8, zx))];
              }),
              color: C.macro, width: 2.3,
            },
            { id: 'zero', pts: [[0.2, 0], [3.5, 0]], color: C.muted, width: 1.2, dashed: true },
          ],
          points: [{ id: 'eqp', x: Math.min(3.4, Math.max(0.25, px_py)), y: 0, color: C.primary, r: 5.5 }],
          labels: [{ text: 'Px/Py*', x: Math.min(3.3, Math.max(0.3, px_py)), y: 0.7, color: C.primary, anchor: 'middle' }],
        },
      ];
    },
    stats(st, base) {
      return [
        { k: 'Precio relativo Px/Py*', val: st.px_py.toFixed(3), delta: `Base: ${base.px_py.toFixed(3)}` },
        { k: 'Asignación A (xA*, yA*)', val: `(${st.xA.toFixed(2)}, ${st.yA.toFixed(2)})`, delta: `ωA=(${st.p.wxA}, ${st.p.wyA})` },
        { k: 'Asignación B (xB*, yB*)', val: `(${st.xB.toFixed(2)}, ${st.yB.toFixed(2)})`, delta: 'Ley de Walras: Zx=Zy=0' },
      ];
    },
  };

  const MICRO2_FPP = {
    id: 'micro2-fpp-comercio',
    title: 'Equilibrio General con Producción: FPP y Apertura Comercial',
    defaults: { Ltot: 100, alpha: 0.5, px_int: 3.0 },
    sliders: [
      { key: 'Ltot', label: 'Dotación de trabajo L̄', min: 64, max: 144, step: 8, fmt: (v) => v.toFixed(0) },
      { key: 'alpha', label: 'α (preferencia por X)', min: 0.25, max: 0.75, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'px_int', label: 'Precio internacional Px/Py', min: 1.0, max: 6.0, step: 0.25, fmt: (v) => v.toFixed(2) },
    ],
    presets: [
      { label: 'Equilibrio estándar (L=100)', params: { Ltot: 100, alpha: 0.5, px_int: 3.0 } },
      { label: 'Precio alto de X (Px/Py=4.5)', params: { Ltot: 100, alpha: 0.5, px_int: 4.5 } },
      { label: 'Precio bajo de X (Px/Py=1.5)', params: { Ltot: 100, alpha: 0.5, px_int: 1.5 } },
    ],
    solve(p) {
      // X = 0.5*sqrt(Lx), Y = sqrt(Ly), Lx+Ly=Ltot => 4X^2 + Y^2 = Ltot
      const xmax = Math.sqrt(p.Ltot) / 2;
      const ymax = Math.sqrt(p.Ltot);
      // En autarquía: TMT = 4X/Y = RMS = (a/(1-a))*(Y/X) => 4(1-a)X^2 = a*Y^2
      // Sustituyendo Y^2 = Ltot - 4X^2 => 4X^2 = a*Ltot => X_aut = 0.5*sqrt(a*Ltot), Y_aut = sqrt((1-a)*Ltot)
      const xAut = 0.5 * Math.sqrt(p.alpha * p.Ltot);
      const yAut = Math.sqrt((1 - p.alpha) * p.Ltot);
      const pxAut = (4 * xAut) / Math.max(yAut, 1e-6);

      // En apertura: TMT = 4X/Y = px_int => Y = 4X/px_int => 4X^2 + 16X^2/px_int^2 = Ltot
      const xProd = Math.sqrt(p.Ltot / (4 + 16 / (p.px_int * p.px_int)));
      const yProd = (4 * xProd) / p.px_int;
      const M = p.px_int * xProd + yProd;
      const xCons = (p.alpha * M) / p.px_int;
      const yCons = (1 - p.alpha) * M;
      return { p, xmax, ymax, xAut, yAut, pxAut, xProd, yProd, xCons, yCons };
    },
    buildPanels(st) {
      const { p, xmax, ymax, xAut, yAut, xProd, yProd, xCons, yCons } = st;
      const fppPts = [];
      for (let i = 0; i <= 50; i++) {
        const x = (i / 50) * xmax;
        const y = Math.sqrt(Math.max(0, p.Ltot - 4 * x * x));
        fppPts.push([x, y]);
      }
      const budPts = [];
      const M = p.px_int * xProd + yProd;
      for (let i = 0; i <= 40; i++) {
        const x = (i / 40) * (xmax * 1.35);
        const y = M - p.px_int * x;
        if (y >= 0 && y <= ymax * 1.35) budPts.push([x, y]);
      }
      return [
        {
          id: 'fpp',
          title: 'FPP (4X² + Y² = L̄): Autarquía vs. Apertura',
          domain: { xmin: 0, xmax: xmax * 1.35, ymin: 0, ymax: ymax * 1.35, xlabel: 'Bien X', ylabel: 'Bien Y' },
          curves: [
            { id: 'fpp', pts: fppPts, color: C.primary, width: 2.5 },
            { id: 'bud', pts: budPts, color: C.amber, width: 1.8, dashed: true },
          ],
          points: [
            { id: 'aut', x: xAut, y: yAut, color: C.macro, r: 5 },
            { id: 'prod', x: xProd, y: yProd, color: C.amber, r: 5.5 },
            { id: 'cons', x: xCons, y: yCons, color: C.rose, r: 5.5 },
          ],
          labels: [
            { text: 'E (Aut)', x: xAut, y: yAut, color: C.macro, anchor: 'end' },
            { text: "E' (Prod)", x: xProd, y: yProd, color: C.amber, anchor: 'start' },
            { text: "E'' (Cons)", x: xCons, y: yCons, color: C.rose, anchor: 'end' },
          ],
        },
      ];
    },
    stats(st) {
      const uAut = Math.pow(st.xAut, st.p.alpha) * Math.pow(st.yAut, 1 - st.p.alpha);
      const uOpen = Math.pow(st.xCons, st.p.alpha) * Math.pow(st.yCons, 1 - st.p.alpha);
      return [
        { k: 'Autarquía E (X, Y)', val: `(${st.xAut.toFixed(2)}, ${st.yAut.toFixed(2)})`, delta: `Px/Py*=${st.pxAut.toFixed(2)}` },
        { k: "Producción abierta E'", val: `(${st.xProd.toFixed(2)}, ${st.yProd.toFixed(2)})`, delta: `Px/Py=${st.p.px_int.toFixed(2)}` },
        { k: 'Bienestar (U apertura vs U aut.)', val: `${uOpen.toFixed(2)} vs ${uAut.toFixed(2)}`, delta: `+${(((uOpen/uAut)-1)*100).toFixed(1)}%` },
      ];
    },
  };

  const MICRO2_EXT = {
    id: 'micro2-externalidades',
    title: 'Externalidades: Equilibrio Privado vs. Óptimo Social',
    defaults: { aDem: 100, cBase: 20, dExt: 20 },
    sliders: [
      { key: 'aDem', label: 'BMg máximo (intercepto)', min: 70, max: 140, step: 5, fmt: (v) => v.toFixed(0) },
      { key: 'cBase', label: 'CMg privado', min: 10, max: 40, step: 5, fmt: (v) => v.toFixed(0) },
      { key: 'dExt', label: 'Daño marginal externo d', min: 5, max: 40, step: 5, fmt: (v) => v.toFixed(0) },
    ],
    presets: [
      { label: 'Caso base (d=20)', params: { aDem: 100, cBase: 20, dExt: 20 } },
      { label: 'Daño severo (d=35)', params: { aDem: 100, cBase: 20, dExt: 35 } },
    ],
    solve(p) {
      const qMerc = Math.max(0, p.aDem - p.cBase);
      const qSoc = Math.max(0, p.aDem - (p.cBase + p.dExt));
      const pie = 0.5 * (qMerc - qSoc) * p.dExt;
      return { p, qMerc, qSoc, pie };
    },
    buildPanels(st) {
      const { p, qMerc, qSoc } = st;
      return [
        {
          id: 'ext',
          title: 'Brecha CMg Privado vs. CMg Social',
          domain: { xmin: 0, xmax: 120, ymin: 0, ymax: 145, xlabel: 'Cantidad Q', ylabel: 'Precio / Costo ($)' },
          curves: [
            { id: 'bmg', pts: [[0, p.aDem], [p.aDem, 0]], color: C.macro, width: 2.4 },
            { id: 'cmgp', pts: [[0, p.cBase], [115, p.cBase]], color: C.amber, width: 2.2 },
            { id: 'cmgs', pts: [[0, p.cBase + p.dExt], [115, p.cBase + p.dExt]], color: C.primary, width: 2.4 },
          ],
          points: [
            { id: 'qm', x: qMerc, y: p.cBase, color: C.amber, r: 5.5 },
            { id: 'qs', x: qSoc, y: p.cBase + p.dExt, color: C.primary, r: 6 },
          ],
          labels: [
            { text: 'Qm (Mercado)', x: qMerc, y: p.cBase, color: C.amber, anchor: 'start' },
            { text: 'Q* (Social)', x: qSoc, y: p.cBase + p.dExt, color: C.primary, anchor: 'end' },
          ],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Equilibrio privado Qm', val: st.qMerc.toFixed(1), delta: `Precio = ${st.p.cBase}` },
        { k: 'Óptimo social Q*', val: st.qSoc.toFixed(1), delta: `Impuesto t* = ${st.p.dExt}` },
        { k: 'Pérdida Irrecuperable (PIE)', val: st.pie.toFixed(1), delta: `Sobreproducción: ${(st.qMerc - st.qSoc).toFixed(1)}` },
      ];
    },
  };

  const MICRO2_REDES = {
    id: 'micro2-redes-demanda',
    title: 'Economía de Redes: Demanda en U Invertida y Masa Crítica',
    defaults: { nMax: 1000, scale: 0.001, cMg: 160 },
    sliders: [
      { key: 'nMax', label: 'Tamaño potencial de red (N)', min: 600, max: 1200, step: 50, fmt: (v) => v.toFixed(0) },
      { key: 'cMg', label: 'Costo marginal / Precio p', min: 40, max: 240, step: 10, fmt: (v) => v.toFixed(0) },
    ],
    presets: [
      { label: 'Estándar p = n(1000-n)/1000', params: { nMax: 1000, scale: 0.001, cMg: 160 } },
      { label: 'Costo bajo (adopción masiva)', params: { nMax: 1000, scale: 0.001, cMg: 90 } },
    ],
    solve(p) {
      // p(n) = scale * n * (nMax - n) = cMg => n^2 - nMax*n + cMg/scale = 0
      const disc = p.nMax * p.nMax - 4 * (p.cMg / p.scale);
      const n1 = disc >= 0 ? 0.5 * (p.nMax - Math.sqrt(disc)) : null;
      const n2 = disc >= 0 ? 0.5 * (p.nMax + Math.sqrt(disc)) : null;
      const pPeak = p.scale * 0.25 * p.nMax * p.nMax;
      return { p, n1, n2, pPeak };
    },
    buildPanels(st) {
      const { p, n1, n2 } = st;
      const pts = Array.from({ length: 60 }, (_, i) => {
        const n = (i / 59) * p.nMax;
        return [n, p.scale * n * (p.nMax - n)];
      });
      const points = [];
      const labels = [];
      if (n1 !== null) {
        points.push({ id: 'n1', x: n1, y: p.cMg, color: C.rose, r: 5.5 });
        labels.push({ text: 'n₁ (Masa crítica)', x: n1, y: p.cMg, color: C.rose, anchor: 'end' });
      }
      if (n2 !== null) {
        points.push({ id: 'n2', x: n2, y: p.cMg, color: C.primary, r: 6 });
        labels.push({ text: 'n₂ (Estable)', x: n2, y: p.cMg, color: C.primary, anchor: 'start' });
      }
      return [
        {
          id: 'red',
          title: 'Disposición a pagar p(n) y Masa Crítica',
          domain: { xmin: 0, xmax: p.nMax, ymin: 0, ymax: 380, xlabel: 'Usuarios conectados (n)', ylabel: 'Disposición a pagar p(n)' },
          curves: [
            { id: 'dem', pts, color: C.macro, width: 2.5 },
            { id: 'cmg', pts: [[0, p.cMg], [p.nMax, p.cMg]], color: C.amber, width: 2, dashed: true },
          ],
          points,
          labels,
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Pico disposición a pagar', val: st.pPeak.toFixed(1), delta: `En n = ${(st.p.nMax / 2).toFixed(0)}` },
        { k: 'Masa crítica n₁ (inestable)', val: st.n1 !== null ? st.n1.toFixed(0) : 'No existe', delta: 'Debajo colapsa a 0' },
        { k: 'Equilibrio estable n₂', val: st.n2 !== null ? st.n2.toFixed(0) : '0', delta: 'Adopción sostenida' },
      ];
    },
  };

  const MICRO2_RIESGO = {
    id: 'micro2-riesgo-jensen',
    title: 'Utilidad Esperada VNM, Desigualdad de Jensen y Prima de Riesgo',
    defaults: { w1: 16, w2: 100, prob: 0.5, rho: 0.5 },
    sliders: [
      { key: 'w1', label: 'Riqueza estado malo W₁', min: 4, max: 60, step: 4, fmt: (v) => v.toFixed(0) },
      { key: 'w2', label: 'Riqueza estado bueno W₂', min: 64, max: 144, step: 4, fmt: (v) => v.toFixed(0) },
      { key: 'prob', label: 'Probabilidad p (estado bueno)', min: 0.1, max: 0.9, step: 0.05, fmt: (v) => v.toFixed(2) },
      { key: 'rho', label: 'Aversión relativa γR (CRRA)', min: 0.2, max: 0.85, step: 0.05, fmt: (v) => v.toFixed(2) },
    ],
    presets: [
      { label: 'Raíz cuadrada (γR = 0.5)', params: { w1: 16, w2: 100, prob: 0.5, rho: 0.5 } },
      { label: 'Alta aversión (γR = 0.8)', params: { w1: 16, w2: 100, prob: 0.5, rho: 0.8 } },
    ],
    solve(p) {
      const U = (w) => Math.pow(w, 1 - p.rho) / (1 - p.rho);
      const Uinv = (u) => Math.pow(u * (1 - p.rho), 1 / (1 - p.rho));
      const ew = (1 - p.prob) * p.w1 + p.prob * p.w2;
      const eu = (1 - p.prob) * U(p.w1) + p.prob * U(p.w2);
      const uew = U(ew);
      const ec = Uinv(eu);
      const prima = ew - ec;
      return { p, ew, eu, uew, ec, prima, U };
    },
    buildPanels(st) {
      const { p, ew, eu, uew, ec, U } = st;
      const ymax = U(150) * 1.08;
      const uPts = Array.from({ length: 60 }, (_, i) => {
        const w = 2 + (i / 59) * 145;
        return [w, U(w)];
      });
      return [
        {
          id: 'jensen',
          title: 'Concavidad de U(W), Equivalente Cierto C y Prima Π',
          domain: { xmin: 0, xmax: 150, ymin: 0, ymax, xlabel: 'Riqueza W', ylabel: 'Utilidad U(W)' },
          curves: [
            { id: 'u', pts: uPts, color: C.primary, width: 2.5 },
            { id: 'cuerda', pts: [[p.w1, U(p.w1)], [p.w2, U(p.w2)]], color: C.amber, width: 2, dashed: true },
            { id: 'eu_line', pts: [[0, eu], [ew, eu]], color: C.rose, width: 1.4, dashed: true },
          ],
          points: [
            { id: 'ewp', x: ew, y: uew, color: C.macro, r: 5.5 },
            { id: 'eup', x: ew, y: eu, color: C.amber, r: 5 },
            { id: 'ecp', x: ec, y: eu, color: C.rose, r: 5.5 },
          ],
          labels: [
            { text: 'U(E[W])', x: ew, y: uew, color: C.macro, anchor: 'end' },
            { text: 'E[U(W)]', x: ew, y: eu, color: C.amber, anchor: 'start' },
            { text: 'C(f,U)', x: ec, y: eu, color: C.rose, anchor: 'end' },
          ],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Riqueza esperada E[W]', val: st.ew.toFixed(2), delta: `U(E[W]) = ${st.uew.toFixed(2)}` },
        { k: 'Equivalente cierto C(f,U)', val: st.ec.toFixed(2), delta: `E[U(W)] = ${st.eu.toFixed(2)}` },
        { k: 'Prima de riesgo Π = E[W]-C', val: st.prima.toFixed(2), delta: `γR = ${st.p.rho.toFixed(2)}` },
      ];
    },
  };

  const MICRO2_SPENCE = {
    id: 'micro2-spence-senalizacion',
    title: 'Señalización de Spence: Equilibrio Separador (e*)',
    defaults: { yL: 10, yH: 25, cL: 3.0, cH: 1.5 },
    sliders: [
      { key: 'yL', label: 'Productividad tipo bajo yL', min: 5, max: 18, step: 1, fmt: (v) => v.toFixed(0) },
      { key: 'yH', label: 'Productividad tipo alto yH', min: 18, max: 40, step: 1, fmt: (v) => v.toFixed(0) },
      { key: 'cL', label: 'Costo marginal señal cL (bajo)', min: 1.5, max: 5.0, step: 0.25, fmt: (v) => v.toFixed(2) },
      { key: 'cH', label: 'Costo marginal señal cH (alto)', min: 0.5, max: 2.5, step: 0.25, fmt: (v) => v.toFixed(2) },
    ],
    presets: [
      { label: 'Spence estándar', params: { yL: 10, yH: 25, cL: 3.0, cH: 1.5 } },
      { label: 'Señal más barata para H', params: { yL: 10, yH: 25, cL: 3.5, cH: 1.0 } },
    ],
    solve(p) {
      const diff = Math.max(0, p.yH - p.yL);
      const eMin = diff / p.cL;
      const eMax = diff / Math.max(p.cH, 0.1);
      return { p, eMin, eMax };
    },
    buildPanels(st) {
      const { p, eMin, eMax } = st;
      const xmax = Math.max(18, eMax * 1.15);
      const ymax = Math.max(45, p.yH * 1.4);
      return [
        {
          id: 'spence',
          title: 'Banda de Equilibrios Separadores [e_min, e_max]',
          domain: { xmin: 0, xmax, ymin: 0, ymax, xlabel: 'Nivel de educación / señal (e)', ylabel: 'Salario y Costo ($)' },
          curves: [
            { id: 'c_l', pts: [[0, p.yL], [xmax, p.yL + p.cL * xmax]], color: C.rose, width: 2.2 },
            { id: 'c_h', pts: [[0, p.yL], [xmax, p.yL + p.cH * xmax]], color: C.primary, width: 2.4 },
            { id: 'yh', pts: [[0, p.yH], [xmax, p.yH]], color: C.macro, width: 2, dashed: true },
          ],
          points: [
            { id: 'emin', x: eMin, y: p.yH, color: C.rose, r: 5.5 },
            { id: 'emax', x: Math.min(xmax - 0.5, eMax), y: p.yH, color: C.primary, r: 5.5 },
          ],
          labels: [
            { text: 'e_min', x: eMin, y: p.yH, color: C.rose, anchor: 'end' },
            { text: 'e_max', x: Math.min(xmax - 0.5, eMax), y: p.yH, color: C.primary, anchor: 'start' },
          ],
        },
      ];
    },
    stats(st) {
      const ok = st.eMin < st.eMax;
      return [
        { k: 'Umbral mínimo e_min = Δy/cL', val: st.eMin.toFixed(2), delta: 'Disuade al tipo bajo' },
        { k: 'Umbral máximo e_max = Δy/cH', val: st.eMax.toFixed(2), delta: 'Rentable para tipo alto' },
        { k: 'Separación factible', val: ok ? `[${st.eMin.toFixed(2)}, ${st.eMax.toFixed(2)}]` : 'No existe (cH ≥ cL)', delta: ok ? 'Single-crossing OK' : 'Revisar costos' },
      ];
    },
  };

  // =========================================================================
  // TEORÍA DE JUEGOS
  // =========================================================================
  const TJ_MIXTAS_2X2 = {
    id: 'tj-mixtas-2x2',
    title: 'Estrategias Mixtas: Correspondencias de Mejor Respuesta',
    defaults: { a11: 3, a22: 2, b11: 2, b22: 3 },
    sliders: [
      { key: 'a11', label: 'Pago J1 en (F, F)', min: 1, max: 6, step: 0.5 },
      { key: 'a22', label: 'Pago J1 en (C, C)', min: 1, max: 6, step: 0.5 },
      { key: 'b11', label: 'Pago J2 en (F, F)', min: 1, max: 6, step: 0.5 },
      { key: 'b22', label: 'Pago J2 en (C, C)', min: 1, max: 6, step: 0.5 },
    ],
    presets: [
      { name: 'Batalla de los Sexos', params: { a11: 3, a22: 2, b11: 2, b22: 3 } },
      { name: 'Coordinación Pura', params: { a11: 4, a22: 4, b11: 4, b22: 4 } },
      { name: 'Asimetría Fuerte', params: { a11: 5, a22: 1, b11: 1, b22: 5 } },
    ],
    solve(p) {
      const qStar = p.a22 / (p.a11 + p.a22);
      const pStar = p.b22 / (p.b11 + p.b22);
      const u1Mix = p.a11 * qStar;
      const u2Mix = p.b11 * pStar;
      return { p, qStar, pStar, u1Mix, u2Mix };
    },
    buildPanels(st) {
      const { qStar, pStar } = st;
      const r1Pts = [[0, 0], [0, qStar], [1, qStar], [1, 1]];
      const r2Pts = [[0, 0], [pStar, 0], [pStar, 1], [1, 1]];
      return [
        {
          id: 'br-2x2',
          title: 'Mejores Respuestas en [0,1]×[0,1]',
          domain: { xmin: 0, xmax: 1, ymin: 0, ymax: 1, xlabel: 'p = Prob(J1 elige F)', ylabel: 'q = Prob(J2 elige F)' },
          curves: [
            { id: 'r1', pts: r1Pts, color: C.macro, width: 2.6, label: 'R₁(q)' },
            { id: 'r2', pts: r2Pts, color: C.amber, width: 2.6, dash: '5,4', label: 'R₂(p)' },
          ],
          points: [
            { id: 'en-cc', x: 0, y: 0, color: C.secondary, r: 5.5, label: '(0,0) EN', priority: 9 },
            { id: 'en-ff', x: 1, y: 1, color: C.secondary, r: 5.5, label: '(1,1) EN', priority: 9 },
            { id: 'en-mix', x: pStar, y: qStar, color: C.primary, r: 6.5, label: `Mixto (${pStar.toFixed(2)}, ${qStar.toFixed(2)})`, priority: 10 },
          ],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Equilibrio Mixto (p*, q*)', val: `(${st.pStar.toFixed(2)}, ${st.qStar.toFixed(2)})`, delta: 'Cruce en el interior' },
        { k: 'Pago esperado J1', val: st.u1Mix.toFixed(2), delta: 'Menor que coordinar' },
        { k: 'Pago esperado J2', val: st.u2Mix.toFixed(2), delta: 'Indiferente entre F y C' },
      ];
    },
  };

  const TJ_COURNOT_STACKELBERG = {
    id: 'tj-cournot-stackelberg',
    title: 'Duopolio: Cournot (Simultáneo) vs. Stackelberg (Líder)',
    defaults: { a: 120, c: 20 },
    sliders: [
      { key: 'a', label: 'Intercepto demanda (a)', min: 60, max: 180, step: 10 },
      { key: 'c', label: 'Costo marginal (c)', min: 0, max: 50, step: 5 },
    ],
    presets: [
      { name: 'Estándar (a=120, c=20)', params: { a: 120, c: 20 } },
      { name: 'Costo alto (a=100, c=40)', params: { a: 100, c: 40 } },
      { name: 'Demanda alta (a=160, c=10)', params: { a: 160, c: 10 } },
    ],
    solve(p) {
      const m = Math.max(p.a - p.c, 1);
      const qC = m / 3;
      const piC = (m * m) / 9;
      const q1S = m / 2;
      const q2S = m / 4;
      const pi1S = (m * m) / 8;
      const pi2S = (m * m) / 16;
      return { p, m, qC, piC, q1S, q2S, pi1S, pi2S };
    },
    buildPanels(st) {
      const { m, qC, q1S, q2S } = st;
      const maxQ = m * 1.1;
      const r1Pts = [[0, m], [m / 2, 0]];
      const r2Pts = [[0, m / 2], [m, 0]];
      return [
        {
          id: 'cournot-stackelberg',
          title: 'Curvas de Mejor Respuesta: q₁ vs q₂',
          domain: { xmin: 0, xmax: maxQ, ymin: 0, ymax: maxQ, xlabel: 'Cantidad Firma 1 (q₁)', ylabel: 'Cantidad Firma 2 (q₂)' },
          curves: [
            { id: 'r1', pts: r1Pts, color: C.macro, width: 2.5, label: 'R₁(q₂)' },
            { id: 'r2', pts: r2Pts, color: C.amber, width: 2.5, dash: '5,4', label: 'R₂(q₁)' },
          ],
          points: [
            { id: 'cournot', x: qC, y: qC, color: C.secondary, r: 6, label: `Cournot (${qC.toFixed(1)}, ${qC.toFixed(1)})`, priority: 10 },
            { id: 'stack', x: q1S, y: q2S, color: C.primary, r: 6.5, label: `Stackelberg (${q1S.toFixed(1)}, ${q2S.toFixed(1)})`, priority: 10 },
          ],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Cournot (q₁*, q₂*)', val: `(${st.qC.toFixed(1)}, ${st.qC.toFixed(1)})`, delta: `π = ${st.piC.toFixed(0)} c/u` },
        { k: 'Stackelberg Líder q₁*', val: st.q1S.toFixed(1), delta: `π₁ = ${st.pi1S.toFixed(0)} (+12.5%)` },
        { k: 'Stackelberg Seguidor q₂*', val: st.q2S.toFixed(1), delta: `π₂ = ${st.pi2S.toFixed(0)} (-43.7%)` },
      ];
    },
  };

  const TJ_BERTRAND_DIF = {
    id: 'tj-bertrand-diferenciado',
    title: 'Bertrand con Productos Diferenciados',
    defaults: { a: 100, b: 0.5, c: 20 },
    sliders: [
      { key: 'a', label: 'Demanda base (a)', min: 60, max: 140, step: 10 },
      { key: 'b', label: 'Sustituibilidad (b)', min: 0.1, max: 0.9, step: 0.05 },
      { key: 'c', label: 'Costo marginal (c)', min: 5, max: 40, step: 5 },
    ],
    presets: [
      { name: 'Diferenciación moderada (b=0.5)', params: { a: 100, b: 0.5, c: 20 } },
      { name: 'Casi monopolios (b=0.15)', params: { a: 100, b: 0.15, c: 20 } },
      { name: 'Guerra de precios (b=0.85)', params: { a: 100, b: 0.85, c: 20 } },
    ],
    solve(p) {
      const pStar = (p.a + p.c) / (2 - p.b);
      const qStar = p.a - pStar + p.b * pStar;
      const piStar = (pStar - p.c) * qStar;
      return { p, pStar, qStar, piStar };
    },
    buildPanels(st) {
      const { p, pStar } = st;
      const maxP = Math.max(pStar * 1.6, p.a * 1.1);
      const br1 = [];
      const br2 = [];
      for (let i = 0; i <= 20; i++) {
        const v = (i / 20) * maxP;
        const resp = (p.a + p.c + p.b * v) / 2;
        if (resp <= maxP) {
          br1.push([resp, v]);
          br2.push([v, resp]);
        }
      }
      return [
        {
          id: 'bertrand-br',
          title: 'Precios de Mejor Respuesta (Complementos Estratégicos)',
          domain: { xmin: 0, xmax: maxP, ymin: 0, ymax: maxP, xlabel: 'Precio Firma 1 (p₁)', ylabel: 'Precio Firma 2 (p₂)' },
          curves: [
            { id: 'br1', pts: br1, color: C.macro, width: 2.5, label: 'p₁*(p₂)' },
            { id: 'br2', pts: br2, color: C.amber, width: 2.5, dash: '5,4', label: 'p₂*(p₁)' },
          ],
          points: [
            { id: 'eq', x: pStar, y: pStar, color: C.primary, r: 6.5, label: `EN (${pStar.toFixed(1)}, ${pStar.toFixed(1)})`, priority: 10 },
          ],
          labels: [],
        },
      ];
    },
    stats(st) {
      return [
        { k: 'Precio de equilibrio p*', val: st.pStar.toFixed(2), delta: `Margen (p*-c) = ${(st.pStar - st.p.c).toFixed(2)}` },
        { k: 'Cantidad por firma q*', val: st.qStar.toFixed(1), delta: `b = ${st.p.b.toFixed(2)}` },
        { k: 'Beneficio por firma π*', val: st.piStar.toFixed(0), delta: 'Escapa de la paradoja Bertrand' },
      ];
    },
  };

  return {
    'tj-mixtas-2x2': TJ_MIXTAS_2X2,
    'tj-cournot-stackelberg': TJ_COURNOT_STACKELBERG,
    'tj-bertrand-diferenciado': TJ_BERTRAND_DIF,
    'equilibrio-general': EQUILIBRIO_GENERAL,
    'mercado-laboral': MERCADO_LABORAL,
    'inversion-tobin': INVERSION_TOBIN,
    'fisher-intertemporal': FISHER,
    'deuda-sostenibilidad': DEUDA,
    'hipotesis-potencia': HIPOTESIS,
    'regresion-lineal': REGRESION_LINEAL,
    'transformaciones-funciones': TRANSFORMACIONES,
    'limites-epsilon-delta': LIMITES_ED,
    'derivada-optimizacion': DERIVADA_OPT,
    'newton-raphson': NEWTON_RAPHSON,
    'optimizacion-monopolio-impuesto': OPT_MONOPOLIO,
    'riemann-tfc-excedentes': RIEMANN_TFC,
    'edos-crecimiento-logistico': EDOS_LOGISTICO,
    'lagrange-curvas-nivel': LAGRANGE_NIVEL,
    'integrales-impropias-p': IMPROPIAS_P,
    'euler-edo-campo': EULER_EDO,
    'serie-geometrica-multiplicador': SERIE_GEOM,
    'taylor-maclaurin-aprox': TAYLOR_MACLAURIN,
    'integrales-dobles-regiones': INTEGRALES_DOBLES,
    'slutsky-consumidor': SLUTSKY,
    'equilibrio-impuestos': EQUILIBRIO_IMP,
    'flujo-partes-descuento': FLUJO_PARTES,
    'sraffa-mcp-frontera': SRAFFA_MCP,
    'gravitacion-boggio-torrens': GRAVITACION_BOGGIO,
    'micro2-edgeworth-walras': MICRO2_EDGEWORTH,
    'micro2-fpp-comercio': MICRO2_FPP,
    'micro2-externalidades': MICRO2_EXT,
    'micro2-redes-demanda': MICRO2_REDES,
    'micro2-riesgo-jensen': MICRO2_RIESGO,
    'micro2-spence-senalizacion': MICRO2_SPENCE,
  };
});
