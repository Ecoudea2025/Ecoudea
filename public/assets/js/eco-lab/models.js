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
        return Math.max(0.2, K2 - (1 - p.delta) * p.K1 * 0.65);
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
      const Ngrid = linspace(0.6, 8.9, 140);
      const rgrid = linspace(-0.02, 0.50, 70);

      const panelLabor = {
        id: 'labor',
        title: '1. Mercado de Trabajo (N, W)',
        domain: { xmin: 0, xmax: 10.5, ymin: 0, ymax: 5.5, xlabel: 'Trabajo (N)', ylabel: 'Salario real (W)' },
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
          { x: st.NStar, y: 0.28, text: `N*=${st.NStar.toFixed(1)}`, color: C.amber, anchor: 'middle', priority: 8 },
          { x: 0.55, y: st.WStar, text: `W*=${st.WStar.toFixed(2)}`, color: C.text, anchor: 'start', priority: 7 },
        ],
      };

      const panelProd = {
        id: 'prod',
        title: '2. Función de Producción Y = z₁F(K₁, N)',
        domain: { xmin: 0, xmax: 10.5, ymin: 0, ymax: 18, xlabel: 'Trabajo (N)', ylabel: 'Producto (Y₁)' },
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
          { x: st.NStar, y: 0.9, text: `N*=${st.NStar.toFixed(1)}`, color: C.amber, anchor: 'middle', priority: 8 },
          { x: 0.65, y: st.YStar, text: `Y*=${st.YStar.toFixed(1)}`, color: C.secondary, anchor: 'start', priority: 8 },
        ],
      };

      const panelGoods = {
        id: 'goods',
        title: '3. Mercado de Bienes (r, Y): Ys(r) vs Yd(r)',
        domain: { xmin: -0.02, xmax: 0.50, ymin: 0, ymax: 18, xlabel: 'Tasa real (r)', ylabel: 'Producto / Demanda (Y)', xfmt: (v) => (v * 100).toFixed(0) + '%' },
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
          { x: st.rStar, y: 0.9, text: `r*=${(st.rStar * 100).toFixed(1)}%`, color: C.macro, anchor: 'middle', priority: 9 },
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
      const Kgrid = linspace(0.8, 12, 120);
      const rgrid = linspace(0.01, 0.35, 70);
      const Igrid = linspace(-3, 5, 90);
      return [
        {
          id: 'kstar',
          title: '1. Capital Óptimo: PMgK = r + δ',
          domain: { xmin: 0, xmax: 12, ymin: 0, ymax: 0.70, xlabel: 'Capital (K₂)', ylabel: 'PMgK / Costo de uso' },
          curves: [
            { id: 'pmg0', pts: Kgrid.map((k) => [k, base.pmgk(k)]), color: C.muted, dashed: true, width: 1.6, ghost: true },
            { id: 'pmg', pts: Kgrid.map((k) => [k, st.pmgk(k)]), color: C.macro, width: 2.8, label: 'PMgK(A₂)' },
            { id: 'uc', pts: [[0, st.userCost], [12, st.userCost]], color: C.rose, width: 2.4 },
          ],
          guides: [{ x1: st.KStar, y1: 0, x2: st.KStar, y2: st.userCost, color: C.amber }],
          points: [
            { x: base.KStar, y: base.userCost, color: C.muted, label: 'K₀*', r: 5, ghost: true },
            { x: st.KStar, y: st.userCost, color: C.amber, label: 'K*', r: 6.5, priority: 10 },
          ],
          labels: [
            { x: 0.7, y: st.userCost + 0.035, text: 'r + δ', color: C.rose, anchor: 'start', priority: 6 },
            { x: st.KStar, y: 0.04, text: `K*=${st.KStar.toFixed(1)}`, color: C.amber, anchor: 'middle', priority: 8 },
          ],
        },
        {
          id: 'invr',
          title: '2. Demanda de Inversión I₁(r)',
          domain: { xmin: 0, xmax: 0.36, ymin: -3, ymax: 8, xlabel: 'Tasa real (r)', ylabel: 'Inversión (I₁)', xfmt: (v) => (v * 100).toFixed(0) + '%' },
          curves: [
            { id: 'i0', pts: rgrid.map((r) => [r, base.kStarFn(r) - (1 - base.p.delta) * base.p.K1]), color: C.muted, dashed: true, width: 1.6, ghost: true },
            { id: 'i1', pts: rgrid.map((r) => [r, st.kStarFn(r) - (1 - st.p.delta) * st.p.K1]), color: C.primary, width: 2.8, label: 'I₁(r)' },
          ],
          guides: [{ x1: st.p.r, y1: -3, x2: st.p.r, y2: st.Igap, color: C.macro }],
          points: [
            { x: base.p.r, y: base.Igap, color: C.muted, label: 'I₀', r: 5, ghost: true },
            { x: st.p.r, y: st.Igap, color: C.macro, label: 'I*', r: 6.5, priority: 10 },
          ],
          labels: [],
        },
        {
          id: 'qtobin',
          title: '3. q de Tobin: q = 1 + χ·I',
          domain: { xmin: -3, xmax: 5, ymin: 0.2, ymax: 2.6, xlabel: 'Inversión (I)', ylabel: 'q marginal' },
          curves: [
            { id: 'qone', pts: [[-3, 1], [5, 1]], color: C.muted, dashed: true, width: 1.4, label: 'q = 1' },
            { id: 'q0', pts: Igrid.map((I) => [I, 1 + base.p.chi * I]), color: C.muted, dashed: true, width: 1.6, ghost: true },
            { id: 'q1', pts: Igrid.map((I) => [I, 1 + st.p.chi * I]), color: C.violet, width: 2.8, label: 'q(I)' },
          ],
          guides: [{ x1: st.Iopt, y1: 0.2, x2: st.Iopt, y2: st.qStar, color: C.violet }],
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
      const cgrid = linspace(0.4, 17, 130);
      const rgrid = linspace(-0.05, 0.80, 75);
      return [
        {
          id: 'plano',
          title: '1. Plano (C₁, C₂) y Tangencia',
          domain: { xmin: 0, xmax: 18, ymin: 0, ymax: 18, xlabel: 'Consumo C₁', ylabel: 'Consumo C₂' },
          curves: [
            { id: 'bc0', pts: cgrid.map((c) => [c, (base.W - c) * (1 + base.p.r)]).filter(([, y]) => y >= 0 && y <= 18), color: C.muted, dashed: true, width: 1.6, ghost: true },
            { id: 'bc1', pts: cgrid.map((c) => [c, (st.W - c) * (1 + st.p.r)]).filter(([, y]) => y >= 0 && y <= 18), color: C.primary, width: 2.8, label: 'RP' },
            { id: 'u1', pts: cgrid.map((c) => [c, Math.exp((st.U - Math.log(c)) / st.p.beta)]).filter(([, y]) => y > 0 && y <= 18), color: C.macro, width: 2.4, label: 'U*' },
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
          domain: { xmin: -0.05, xmax: 0.80, ymin: 2, ymax: 12, xlabel: 'Tasa real (r)', ylabel: 'Consumo C₁', xfmt: (v) => (v * 100).toFixed(0) + '%' },
          curves: [
            { id: 'c0', pts: rgrid.map((r) => [r, base.c1At(r)]), color: C.muted, dashed: true, width: 1.6, ghost: true },
            { id: 'c1', pts: rgrid.map((r) => [r, st.c1At(r)]), color: C.macro, width: 2.8, label: 'C₁(r)' },
          ],
          guides: [{ x1: st.p.r, y1: 2, x2: st.p.r, y2: st.C1, color: C.macro }],
          points: [{ x: st.p.r, y: st.C1, color: C.macro, label: 'C₁*', r: 6, priority: 10 }],
          labels: [],
        },
        {
          id: 's1r',
          title: '3. Ahorro / Préstamo S₁(r)',
          domain: { xmin: -0.05, xmax: 0.80, ymin: -4, ymax: 5, xlabel: 'Tasa real (r)', ylabel: 'Ahorro S₁', xfmt: (v) => (v * 100).toFixed(0) + '%' },
          curves: [
            { id: 'zero', pts: [[-0.05, 0], [0.80, 0]], color: C.muted, dashed: true, width: 1.3 },
            { id: 's1', pts: rgrid.map((r) => [r, st.p.y1 - st.c1At(r)]), color: C.secondary, width: 2.8, label: 'S₁(r)' },
          ],
          guides: [{ x1: st.p.r, y1: -4, x2: st.p.r, y2: st.S1, color: C.secondary }],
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
      return [
        {
          id: 'traj',
          title: '1. Trayectoria Deuda/PIB (20 años)',
          domain: { xmin: 0, xmax: 20, ymin: 0, ymax: 2.2, xlabel: 'Años (t)', ylabel: 'Deuda / PIB (b_t)', yfmt: (v) => (v * 100).toFixed(0) + '%' },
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
          domain: { xmin: 0, xmax: 1.8, ymin: 0, ymax: 2.0, xlabel: 'b_t', ylabel: 'b_{t+1}', xfmt: (v) => (v * 100).toFixed(0) + '%', yfmt: (v) => (v * 100).toFixed(0) + '%' },
          curves: [
            { id: 'd45', pts: [[0, 0], [1.8, 1.8]], color: C.muted, dashed: true, width: 1.5, label: '45°' },
            { id: 'map', pts: bgrid.map((b) => [b, st.factor * b - st.p.s]).filter(([, y]) => y >= 0 && y <= 2.0), color: C.macro, width: 2.8, label: 'b_{t+1}' },
          ],
          guides: [],
          points: [{ x: st.p.b0, y: st.factor * st.p.b0 - st.p.s, color: C.amber, label: 'b₀', r: 6, priority: 10 }],
          labels: [],
        },
        {
          id: 'gap',
          title: '3. Carga (r−g)b₀ vs Superávit s',
          domain: { xmin: 0, xmax: 1.6, ymin: -0.06, ymax: 0.14, xlabel: 'Deuda (b)', ylabel: 'Flujo (% PIB)', xfmt: (v) => (v * 100).toFixed(0) + '%', yfmt: (v) => (v * 100).toFixed(1) + '%' },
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
      const xgrid = linspace(-0.6, 1.35, 160);
      const ngrid = linspace(10, 180, 60);
      const dgrid = linspace(0.05, 1.0, 60);
      return [
        {
          id: 'dist',
          title: '1. Distribuciones H₀ y H₁',
          domain: { xmin: -0.6, xmax: 1.35, ymin: 0, ymax: 4.5, xlabel: 'Media muestral', ylabel: 'Densidad' },
          curves: [
            { id: 'h0', pts: xgrid.map((x) => [x, normPdf(x, 0, st.se)]), color: C.muted, width: 2.4, label: 'H₀' },
            { id: 'h1', pts: xgrid.map((x) => [x, normPdf(x, st.p.diff, st.se)]), color: C.macro, width: 2.8, label: 'H₁' },
          ],
          guides: [{ x1: st.xCrit, y1: 0, x2: st.xCrit, y2: 4.2, color: C.rose }],
          points: [],
          labels: [{ x: st.xCrit + 0.03, y: 3.8, text: `x_c=${st.xCrit.toFixed(2)}`, color: C.rose, anchor: 'start', priority: 10 }],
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
      const Ngrid = linspace(0.5, Math.min(11.8, st.p.h - 0.45), 140);
      const Nbase = linspace(0.5, Math.min(11.8, base.p.h - 0.45), 120);
      const rgrid = linspace(-0.05, 0.60, 60);
      return [
        {
          id: 'labor',
          title: '1. Oferta y Demanda de Trabajo (N, W)',
          domain: { xmin: 0, xmax: 13, ymin: 0, ymax: 6.2, xlabel: 'Trabajo (N)', ylabel: 'Salario real (W)' },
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
            { x: st.NStar, y: 0.3, text: `N*=${st.NStar.toFixed(1)}`, color: C.amber, anchor: 'middle', priority: 8 },
          ],
        },
        {
          id: 'nr',
          title: '2. Sustitución Intertemporal N*(r)',
          domain: { xmin: -0.05, xmax: 0.60, ymin: 2, ymax: 10.5, xlabel: 'Tasa real (r)', ylabel: 'Empleo (N*)', xfmt: (v) => (v * 100).toFixed(0) + '%' },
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
          domain: { xmin: 0, xmax: 13, ymin: 0, ymax: 20, xlabel: 'Trabajo (N)', ylabel: 'Producto (Y₁)' },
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

  return {
    'equilibrio-general': EQUILIBRIO_GENERAL,
    'mercado-laboral': MERCADO_LABORAL,
    'inversion-tobin': INVERSION_TOBIN,
    'fisher-intertemporal': FISHER,
    'deuda-sostenibilidad': DEUDA,
    'hipotesis-potencia': HIPOTESIS,
  };
});
