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

  return {
    'equilibrio-general': EQUILIBRIO_GENERAL,
    'mercado-laboral': MERCADO_LABORAL,
    'inversion-tobin': INVERSION_TOBIN,
    'fisher-intertemporal': FISHER,
    'deuda-sostenibilidad': DEUDA,
    'hipotesis-potencia': HIPOTESIS,
    'transformaciones-funciones': TRANSFORMACIONES,
    'limites-epsilon-delta': LIMITES_ED,
    'derivada-optimizacion': DERIVADA_OPT,
    'newton-raphson': NEWTON_RAPHSON,
    'optimizacion-monopolio-impuesto': OPT_MONOPOLIO,
    'riemann-tfc-excedentes': RIEMANN_TFC,
    'edos-crecimiento-logistico': EDOS_LOGISTICO,
    'lagrange-curvas-nivel': LAGRANGE_NIVEL,
  };
});
