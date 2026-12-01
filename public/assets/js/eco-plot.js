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
      domain: { xmin: 0, xmax: 18, ymin: 0, ymax: 18, xlabel: 'Consumo presente (C₁)', ylabel: 'Consumo futuro (C₂)' },
      defaults: { r: 0.15, y1: 6.0, y2: 4.5, beta: 0.90 },
      sliders: [
        { key: 'r', label: 'Tasa interés real (r)', min: -0.20, max: 0.80, step: 0.01, fmt: (v) => (v * 100).toFixed(0) + '%' },
        { key: 'y1', label: 'Ingreso presente (Y₁)', min: 1.5, max: 10.0, step: 0.1, fmt: (v) => v.toFixed(1) },
        { key: 'y2', label: 'Ingreso futuro (Y₂)', min: 1.5, max: 10.0, step: 0.1, fmt: (v) => v.toFixed(1) },
        { key: 'beta', label: 'Paciencia (β)', min: 0.35, max: 0.99, step: 0.01, fmt: (v) => v.toFixed(2) },
      ],
      scenarios: [
        { label: 'Equilibrio Base', params: { r: 0.15, y1: 6.0, y2: 4.5, beta: 0.90 } },
        { label: 'Alza de tasa (+r)', params: { r: 0.60, y1: 6.0, y2: 4.5, beta: 0.90 } },
        { label: 'Choque ingreso futuro', params: { r: 0.15, y1: 3.0, y2: 9.5, beta: 0.90 } },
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
        ctx.curve((x) => sb.R * (sb.W0 - x), 0.02, Math.min(18, sb.W0), { color: 'var(--color-text-muted)', dashed: true, width: 1.4, opacity: 0.45 });

        // Mapa de 3 curvas de indiferencia simultaneas: U* - d, U*, U* + d
        const levels = [
          { u: s.uStar - 0.40, width: 1.5, opacity: 0.45 },
          { u: s.uStar, width: 2.6, opacity: 1.0, lbl: 'U*' },
          { u: s.uStar + 0.40, width: 1.5, opacity: 0.45 },
        ];
        levels.forEach((lv) => {
          const fn = (x) => Math.exp((lv.u - Math.log(x)) / p.beta);
          ctx.curve(fn, 0.25, 17.8, { color: 'var(--area-macro)', width: lv.width, opacity: lv.opacity });
          if (lv.lbl) {
            const lx = Math.min(16.2, s.c1 * 1.65);
            const ly = fn(lx);
            if (ly > 0.8 && ly < 17.0) ctx.label(lx, ly, 'U*', 'var(--area-macro)', 'start');
          }
        });

        // Recta presupuestaria actual
        ctx.curve((x) => s.R * (s.W0 - x), 0, Math.min(18, s.W0), { color: 'var(--area-estadistica)', width: 2.6 });
        ctx.label(Math.min(17.0, s.W0 * 0.85), Math.max(0.9, Math.min(16.5, s.R * s.W0 * 0.15)), 'RP', 'var(--area-estadistica)', 'start');

        // Proyecciones y puntos
        ctx.project(p.y1, p.y2, 'Y₁', 'Y₂', 'var(--area-micro)');
        ctx.project(s.c1, s.c2, 'C₁*', 'C₂*', 'var(--color-accent-ink)');

        ctx.point(p.y1, p.y2, 'var(--area-micro)', 5.5);
        ctx.label(p.y1 + 0.3, p.y2 + 0.4, 'W (Dotación)', 'var(--area-micro)', 'start');

        ctx.point(s.c1, s.c2, 'var(--color-accent-ink)', 6.5);
        ctx.label(s.c1 + 0.3, s.c2 + 0.5, 'E* (Óptimo)', 'var(--color-accent-ink)', 'start');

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
      domain: { xmin: 10, xmax: 180, ymin: -4, ymax: 22, xlabel: 'Producto / Ingreso (Y)', ylabel: 'Tasa de interés (r %)' },
      defaults: { G: 20, T: 15, MP: 40, b: 3.0 },
      sliders: [
        { key: 'G', label: 'Gasto público (G)', min: 8, max: 46, step: 0.5, fmt: (v) => v.toFixed(1) },
        { key: 'T', label: 'Impuestos (T)', min: 0, max: 35, step: 0.5, fmt: (v) => v.toFixed(1) },
        { key: 'MP', label: 'Oferta monetaria (M/P)', min: 15, max: 80, step: 0.5, fmt: (v) => v.toFixed(1) },
        { key: 'b', label: 'Sensibilidad inv. (b)', min: 1.0, max: 5.5, step: 0.1, fmt: (v) => v.toFixed(1) },
      ],
      scenarios: [
        { label: 'Equilibrio Base', params: { G: 20, T: 15, MP: 40, b: 3.0 } },
        { label: 'Expansión Fiscal (+G)', params: { G: 40, T: 15, MP: 40, b: 3.0 } },
        { label: 'Expansión Monetaria (+M/P)', params: { G: 20, T: 15, MP: 70, b: 3.0 } },
        { label: 'Mix Fiscal + Monetario', params: { G: 38, T: 15, MP: 68, b: 3.0 } },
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
        ctx.curve(sb.rIS, 12, 178, { color: 'var(--area-micro)', dashed: true, width: 1.3, opacity: 0.35 });
        ctx.curve(sb.rLM, 12, 178, { color: 'var(--area-macro)', dashed: true, width: 1.3, opacity: 0.35 });
        ctx.point(sb.Y, sb.r, 'var(--color-text-muted)', 4.5);

        // Curvas actuales simultaneas
        ctx.curve(s.rIS, 12, 178, { color: 'var(--area-micro)', width: 2.7 });
        ctx.curve(s.rLM, 12, 178, { color: 'var(--area-macro)', width: 2.7 });

        const yIso = Math.min(170, Math.max(25, s.Y + 32));
        ctx.label(yIso, Math.max(1.2, Math.min(20.5, s.rIS(yIso))), 'IS', 'var(--area-micro)', 'start');
        ctx.label(yIso, Math.max(1.2, Math.min(20.5, s.rLM(yIso))), 'LM', 'var(--area-macro)', 'start');

        // Equilibrio actual con proyecciones
        ctx.project(s.Y, s.r, 'Y*', 'r*', 'var(--color-accent-ink)');
        ctx.point(s.Y, s.r, 'var(--color-accent-ink)', 6.5);
        ctx.label(s.Y, s.r + 1.2, 'E*', 'var(--color-accent-ink)', 'middle');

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

    'mercado-trabajo': {
      title: 'Equilibrio del Mercado Laboral y Rigideces Salariales',
      caption: 'Ajusta PTF (z₁), capital (K₁), tasa real (r) o fija un salario mínimo (w̄ > w*) para observar el desempleo involuntario frente al voluntario.',
      domain: { xmin: 0, xmax: 11.4, ymin: 0, ymax: 10.5, xlabel: 'Horas de trabajo (N)', ylabel: 'Salario real (w)' },
      defaults: { z1: 1.0, K1: 1.0, r: 0.15, wbar: 0.0 },
      sliders: [
        { key: 'z1', label: 'PTF presente (z₁)', min: 0.45, max: 1.85, step: 0.05, fmt: (v) => v.toFixed(2) },
        { key: 'K1', label: 'Capital inicial (K₁)', min: 0.40, max: 1.95, step: 0.05, fmt: (v) => v.toFixed(2) },
        { key: 'r', label: 'Tasa interés real (r)', min: -0.10, max: 0.65, step: 0.01, fmt: (v) => (v * 100).toFixed(0) + '%' },
        { key: 'wbar', label: 'Salario mínimo (w̄)', min: 0.0, max: 8.5, step: 0.1, fmt: (v) => (v < 0.5 ? 'Flexible' : v.toFixed(1)) },
      ],
      scenarios: [
        { label: 'Equilibrio Base', params: { z1: 1.0, K1: 1.0, r: 0.15, wbar: 0.0 } },
        { label: 'Rigidez (w̄ > w*)', params: { z1: 1.0, K1: 1.0, r: 0.15, wbar: 5.8 } },
        { label: 'Choque PTF (+z₁)', params: { z1: 1.55, K1: 1.0, r: 0.15, wbar: 0.0 } },
        { label: 'Alza de tasa (+r)', params: { z1: 1.0, K1: 1.0, r: 0.55, wbar: 0.0 } },
      ],
      solve(p) {
        const h = 10.0;
        const wNd = (n) => 3.2 * p.z1 * Math.pow(p.K1, 0.35) * Math.pow(Math.max(0.25, n / 5.0), -0.45);
        const wNs = (n) => 1.65 * Math.pow(Math.max(0.35, 1 + p.r), -1.15) * n / (h - n + 1.8);
        let lo = 0.25, hi = 9.7;
        for (let i = 0; i < 24; i++) {
          const mid = 0.5 * (lo + hi);
          if (wNd(mid) > wNs(mid)) lo = mid; else hi = mid;
        }
        const Nstar = 0.5 * (lo + hi);
        const wStar = wNd(Nstar);

        // Resolver Nbar y NsBar si hay salario minimo vinculante
        const rigid = p.wbar > wStar + 0.08;
        let Nbar = Nstar, NsBar = Nstar;
        if (rigid) {
          let a = 0.2, b = 9.8;
          for (let i = 0; i < 24; i++) {
            const m = 0.5 * (a + b);
            if (wNd(m) > p.wbar) a = m; else b = m;
          }
          Nbar = 0.5 * (a + b);
          a = 0.2; b = 9.8;
          for (let i = 0; i < 24; i++) {
            const m = 0.5 * (a + b);
            if (wNs(m) < p.wbar) a = m; else b = m;
          }
          NsBar = 0.5 * (a + b);
        }
        return { h, wNd, wNs, Nstar, wStar, rigid, Nbar, NsBar };
      },
      render(ctx, p, baseP) {
        const s = this.solve(p);
        const sb = this.solve(baseP);

        // Curvas base fantasma
        ctx.curve(sb.wNd, 0.2, 10.0, { color: 'var(--area-macro)', dashed: true, width: 1.3, opacity: 0.35 });
        ctx.curve(sb.wNs, 0.05, 9.95, { color: 'var(--area-estadistica)', dashed: true, width: 1.3, opacity: 0.35 });

        // Asintota h
        ctx.vline(s.h, 0, 10.2, 'var(--color-text-muted)');
        ctx.label(s.h + 0.15, 9.5, 'h (Total)', 'var(--color-text-muted)', 'start');

        // Curvas actuales
        ctx.curve(s.wNd, 0.2, 10.0, { color: 'var(--area-macro)', width: 2.7 });
        ctx.curve(s.wNs, 0.05, 9.95, { color: 'var(--area-estadistica)', width: 2.7 });
        ctx.label(9.2, Math.max(0.8, Math.min(9.5, s.wNd(9.2))), 'Nᵈ', 'var(--area-macro)', 'start');
        ctx.label(8.8, Math.max(0.8, Math.min(9.5, s.wNs(8.8))), 'Nˢ(r)', 'var(--area-estadistica)', 'end');

        if (s.rigid) {
          ctx.hline(p.wbar, 0, s.h, 'var(--area-matematicas)');
          ctx.label(0.3, p.wbar + 0.4, 'w̄ (Rígido)', 'var(--area-matematicas)', 'start');
          ctx.project(s.Nbar, p.wbar, 'N̄', '', 'var(--area-matematicas)');
          ctx.project(s.NsBar, p.wbar, 'Nˢ(w̄)', '', 'var(--area-micro)');
          ctx.point(s.Nbar, p.wbar, 'var(--area-matematicas)', 6);
          ctx.point(s.NsBar, p.wbar, 'var(--area-micro)', 6);
          ctx.point(s.Nstar, s.wStar, 'var(--color-text-muted)', 4.5);
        } else {
          ctx.project(s.Nstar, s.wStar, 'N*', 'w*', 'var(--color-accent-ink)');
          ctx.point(s.Nstar, s.wStar, 'var(--color-accent-ink)', 6.5);
          ctx.label(s.Nstar, s.wStar + 0.6, 'E*', 'var(--color-accent-ink)', 'middle');
        }

        const emp = s.rigid ? s.Nbar : s.Nstar;
        const wage = s.rigid ? p.wbar : s.wStar;
        const invol = s.rigid ? Math.max(0, s.NsBar - s.Nbar) : 0;
        const vol = s.h - (s.rigid ? s.NsBar : s.Nstar);
        return [
          { k: 'Empleo (N)', v: emp.toFixed(2) },
          { k: 'Salario real (w)', v: wage.toFixed(2) },
          { k: 'Desemp. Involuntario', v: invol.toFixed(2) },
          { k: 'Desemp. Voluntario', v: vol.toFixed(2) },
        ];
      },
    },

    'modelo-intertemporal-real': {
      title: 'Equilibrio General Intertemporal Real: Trabajo (N₁, w₁), Producción (N₁, Y₁) y Bienes (Y₁, r)',
      caption: 'Sistema completo de tres paneles: mueve gasto (G₁), PTF presente (z₁), capital (K₁) o expectativas futuras (E[z₂]) para ver la transmisión simultánea entre trabajo, producto y tasa real.',
      panels: [
        { title: '1. Mercado de Trabajo (w₁ vs N₁)', domain: { xmin: 1.0, xmax: 9.5, ymin: 1.0, ymax: 8.5, xlabel: 'Trabajo (N₁)', ylabel: 'Salario real (w₁)' } },
        { title: '2. Función de Producción (Y₁ vs N₁)', domain: { xmin: 1.0, xmax: 9.5, ymin: 2.0, ymax: 18.0, xlabel: 'Trabajo (N₁)', ylabel: 'Producto (Y₁)' } },
        { title: '3. Mercado de Bienes (r vs Y₁)', domain: { xmin: 3.0, xmax: 18.0, ymin: -1.0, ymax: 13.0, xlabel: 'Producto (Y₁)', ylabel: 'Tasa real (r %)' } },
      ],
      defaults: { G1: 2.0, z1: 1.0, K1: 1.0, Ez2: 1.0 },
      sliders: [
        { key: 'G1', label: 'Gasto público (G₁)', min: 0.5, max: 6.0, step: 0.1, fmt: (v) => v.toFixed(1) },
        { key: 'z1', label: 'PTF presente (z₁)', min: 0.55, max: 1.55, step: 0.01, fmt: (v) => v.toFixed(2) },
        { key: 'K1', label: 'Capital inicial (K₁)', min: 0.45, max: 1.65, step: 0.01, fmt: (v) => v.toFixed(2) },
        { key: 'Ez2', label: 'PTF futura E[z₂]', min: 0.50, max: 1.60, step: 0.01, fmt: (v) => v.toFixed(2) },
      ],
      scenarios: [
        { label: 'Equilibrio Base', params: { G1: 2.0, z1: 1.0, K1: 1.0, Ez2: 1.0 } },
        { label: 'Expansión Fiscal (+G₁)', params: { G1: 5.2, z1: 1.0, K1: 1.0, Ez2: 1.0 } },
        { label: 'Caída Capital (-K₁)', params: { G1: 2.0, z1: 1.0, K1: 0.55, Ez2: 1.0 } },
        { label: 'Choque PTF (+z₁, RBC)', params: { G1: 2.0, z1: 1.45, K1: 1.0, Ez2: 1.0 } },
        { label: 'Expectativa (+E[z₂])', params: { G1: 2.0, z1: 1.0, K1: 1.0, Ez2: 1.50 } },
      ],
      solve(p) {
        const wNd = (n) => 4.4 * p.z1 * Math.pow(p.K1, 0.35) * Math.pow(Math.max(0.4, n / 5.0), -0.35);
        const wNs = (n, r) => 4.4 * Math.pow(Math.max(0.4, n / 5.0), 0.75) * Math.exp(-0.055 * (r - 5.0)) * Math.exp(-0.075 * (p.G1 - 2.0));
        const NofR = (r) => 5.0 * Math.pow(p.z1 * Math.pow(p.K1, 0.35) * Math.exp(0.055 * (r - 5.0) + 0.075 * (p.G1 - 2.0)), 1 / 1.10);
        const YofN = (n) => 10.0 * p.z1 * Math.pow(p.K1, 0.35) * Math.pow(Math.max(0.2, n / 5.0), 0.65);
        const Ys = (r) => YofN(NofR(r));
        const Yd = (r) => 10.0 + 1.15 * (p.G1 - 2.0) - 0.85 * (r - 5.0) - 3.60 * (p.K1 - 1.0) + 5.70 * (p.Ez2 - 1.0);

        // Bisect r in [-2.0, 16.0] such that Ys(r) = Yd(r)
        let lo = -2.0, hi = 16.0;
        for (let i = 0; i < 28; i++) {
          const mid = 0.5 * (lo + hi);
          if (Ys(mid) < Yd(mid)) lo = mid; else hi = mid;
        }
        const rStar = 0.5 * (lo + hi);
        const Ystar = Ys(rStar);
        const Nstar = NofR(rStar);
        const wStar = wNd(Nstar);
        const Cstar = 0.50 * Ystar - 0.14 * (rStar - 5.0) - 0.35 * (p.G1 - 2.0) + 0.65 * (p.Ez2 - 1.0);
        const Istar = 3.0 - 0.26 * (rStar - 5.0) - 1.80 * (p.K1 - 1.0) + 2.20 * (p.Ez2 - 1.0);
        return { wNd, wNs, YofN, Ys, Yd, rStar, Ystar, Nstar, wStar, Cstar, Istar };
      },
      render(ctxs, p, baseP) {
        const s = this.solve(p);
        const sb = this.solve(baseP);
        const [cL, cP, cB] = ctxs;

        // Panel 1: Mercado de Trabajo (w1 vs N1)
        cL.curve(sb.wNd, 1.0, 9.5, { color: 'var(--area-macro)', dashed: true, width: 1.3, opacity: 0.35 });
        cL.curve((n) => sb.wNs(n, sb.rStar), 1.0, 9.5, { color: 'var(--area-estadistica)', dashed: true, width: 1.3, opacity: 0.35 });
        cL.point(sb.Nstar, sb.wStar, 'var(--color-text-muted)', 4.5);

        cL.curve(s.wNd, 1.0, 9.5, { color: 'var(--area-macro)', width: 2.6 });
        cL.curve((n) => s.wNs(n, s.rStar), 1.0, 9.5, { color: 'var(--area-estadistica)', width: 2.6 });
        cL.label(8.9, Math.max(1.4, Math.min(8.0, s.wNd(8.9))), 'Nᵈ', 'var(--area-macro)', 'end');
        cL.label(8.6, Math.max(1.4, Math.min(8.0, s.wNs(8.6, s.rStar))), 'Nˢ(r*)', 'var(--area-estadistica)', 'end');
        cL.project(s.Nstar, s.wStar, 'N*', 'w*', 'var(--color-accent-ink)');
        cL.point(s.Nstar, s.wStar, 'var(--color-accent-ink)', 6.5);
        cL.label(s.Nstar, s.wStar + 0.5, 'E*', 'var(--color-accent-ink)', 'middle');

        // Panel 2: Funcion de Produccion (Y1 vs N1)
        cP.curve(sb.YofN, 1.0, 9.5, { color: 'var(--area-macro)', dashed: true, width: 1.3, opacity: 0.35 });
        cP.point(sb.Nstar, sb.Ystar, 'var(--color-text-muted)', 4.5);

        cP.curve(s.YofN, 1.0, 9.5, { color: 'var(--area-macro)', width: 2.6 });
        cP.label(8.8, Math.max(3.0, Math.min(17.2, s.YofN(8.8))), 'z₁F(K₁,N₁)', 'var(--area-macro)', 'end');
        cP.project(s.Nstar, s.Ystar, 'N*', 'Y*', 'var(--color-accent-ink)');
        cP.point(s.Nstar, s.Ystar, 'var(--color-accent-ink)', 6.5);
        cP.label(s.Nstar + 0.3, s.Ystar - 0.8, 'P*', 'var(--color-accent-ink)', 'start');

        // Panel 3: Mercado de Bienes (r vs Y1)
        const rOfYs = (y, prm) => {
          const ratio = y / (10.0 * prm.z1 * Math.pow(prm.K1, 0.35));
          if (ratio <= 0) return -10;
          const nRatio = Math.pow(ratio, 1 / 0.65);
          const rhs = Math.pow(nRatio, 1.10) / (prm.z1 * Math.pow(prm.K1, 0.35));
          return 5.0 + (Math.log(rhs) - 0.075 * (prm.G1 - 2.0)) / 0.055;
        };
        const rOfYd = (y, prm) => 5.0 + (10.0 + 1.15 * (prm.G1 - 2.0) - 3.60 * (prm.K1 - 1.0) + 5.70 * (prm.Ez2 - 1.0) - y) / 0.85;

        cB.curve((y) => rOfYs(y, baseP), 3.0, 18.0, { color: 'var(--area-macro)', dashed: true, width: 1.3, opacity: 0.35 });
        cB.curve((y) => rOfYd(y, baseP), 3.0, 18.0, { color: 'var(--area-micro)', dashed: true, width: 1.3, opacity: 0.35 });
        cB.point(sb.Ystar, sb.rStar, 'var(--color-text-muted)', 4.5);

        cB.curve((y) => rOfYs(y, p), 3.0, 18.0, { color: 'var(--area-macro)', width: 2.6 });
        cB.curve((y) => rOfYd(y, p), 3.0, 18.0, { color: 'var(--area-micro)', width: 2.6 });

        const yLabelS = Math.min(17.2, Math.max(4.5, s.Ystar + 2.4));
        const yLabelD = Math.min(17.2, Math.max(4.5, s.Ystar + 2.4));
        cB.label(yLabelS, Math.min(12.2, Math.max(-0.2, rOfYs(yLabelS, p))), 'Yˢ', 'var(--area-macro)', 'start');
        cB.label(yLabelD, Math.min(12.2, Math.max(-0.2, rOfYd(yLabelD, p))), 'Yᵈ', 'var(--area-micro)', 'start');
        cB.project(s.Ystar, s.rStar, 'Y*', 'r*', 'var(--color-accent-ink)');
        cB.point(s.Ystar, s.rStar, 'var(--color-accent-ink)', 6.5);
        cB.label(s.Ystar, s.rStar + 0.85, 'E*', 'var(--color-accent-ink)', 'middle');

        const fmtD = (val, base) => {
          const d = val - base;
          if (Math.abs(d) < 0.005) return val.toFixed(2);
          return `${val.toFixed(2)} (${d > 0 ? '+' : ''}${d.toFixed(2)})`;
        };
        return [
          { k: 'Producto (Y*)', v: fmtD(s.Ystar, sb.Ystar) },
          { k: 'Tasa real (r*)', v: fmtD(s.rStar, sb.rStar) + '%' },
          { k: 'Empleo (N*)', v: fmtD(s.Nstar, sb.Nstar) },
          { k: 'Salario (w*)', v: fmtD(s.wStar, sb.wStar) },
          { k: 'Consumo (C*)', v: fmtD(s.Cstar, sb.Cstar) },
          { k: 'Inversión (I*)', v: fmtD(s.Istar, sb.Istar) },
        ];
      },
    },

    'modelo-cia-monetario': {
      title: 'Equilibrio Monetario Cash-in-Advance (Mˢ = Mᵈ)',
      caption: 'Explora la homogeneidad de grado 1 en precios (neutralidad ante ΔMˢ), el efecto de la tasa nominal R sobre el crédito Xᵈ y la estanflación (ΔMˢ > 0 con ΔY < 0).',
      domain: { xmin: 0, xmax: 145, ymin: 0, ymax: 8.5, xlabel: 'Dinero nominal (M)', ylabel: 'Nivel de precios (P)' },
      defaults: { Ms: 60, Y: 100, R: 0.08 },
      sliders: [
        { key: 'Ms', label: 'Oferta monetaria (Mˢ)', min: 20, max: 130, step: 1, fmt: (v) => v.toFixed(0) },
        { key: 'Y', label: 'Producto real (Y)', min: 60, max: 160, step: 1, fmt: (v) => v.toFixed(0) },
        { key: 'R', label: 'Tasa nominal (R)', min: 0.01, max: 0.35, step: 0.01, fmt: (v) => (v * 100).toFixed(0) + '%' },
      ],
      scenarios: [
        { label: 'Equilibrio Base', params: { Ms: 60, Y: 100, R: 0.08 } },
        { label: 'Expansión (+Mˢ)', params: { Ms: 110, Y: 100, R: 0.08 } },
        { label: 'Estanflación (+Mˢ, -Y)', params: { Ms: 110, Y: 65, R: 0.08 } },
        { label: 'Alza Tasa (+R)', params: { Ms: 60, Y: 100, R: 0.32 } },
      ],
      solve(p) {
        const Xd = 8.0 + 60.0 * p.R;
        const L = 0.65 * Math.max(25.0, p.Y - (1 + p.R) * Xd);
        const Pstar = p.Ms / L;
        const realBalances = p.Ms / Pstar;
        const pOfM = (m) => m / L;
        return { Xd, L, Pstar, realBalances, pOfM };
      },
      render(ctx, p, baseP) {
        const s = this.solve(p);
        const sb = this.solve(baseP);

        // Curvas base fantasma
        ctx.curve(sb.pOfM, 0, 145, { color: 'var(--area-macro)', dashed: true, width: 1.3, opacity: 0.35 });
        ctx.vline(baseP.Ms, 0, 8.5, 'var(--color-text-muted)');
        ctx.point(baseP.Ms, sb.Pstar, 'var(--color-text-muted)', 4.5);

        // Curvas actuales
        ctx.curve(s.pOfM, 0, 145, { color: 'var(--area-macro)', width: 2.7 });
        ctx.vline(p.Ms, 0, 8.5, 'var(--area-micro)');

        const mLbl = Math.min(132, Math.max(25, s.L * 6.8));
        ctx.label(mLbl, Math.min(7.8, s.pOfM(mLbl)), 'Mᵈ(Y, R)', 'var(--area-macro)', 'end');
        ctx.label(p.Ms + 2.5, 7.9, 'Mˢ', 'var(--area-micro)', 'start');

        ctx.project(p.Ms, s.Pstar, 'M*', 'P*', 'var(--color-accent-ink)');
        ctx.point(p.Ms, s.Pstar, 'var(--color-accent-ink)', 6.5);
        ctx.label(p.Ms + 3.0, Math.min(7.8, s.Pstar + 0.45), 'E*', 'var(--color-accent-ink)', 'start');

        const dP = ((s.Pstar - sb.Pstar) / sb.Pstar) * 100;
        return [
          { k: 'Nivel de precios (P*)', v: s.Pstar.toFixed(2) },
          { k: 'Inflación (ΔP%)', v: (dP >= 0 ? '+' : '') + dP.toFixed(1) + '%' },
          { k: 'Saldos reales (M/P)', v: s.realBalances.toFixed(1) },
          { k: 'Crédito trans. (Xᵈ)', v: s.Xd.toFixed(1) },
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
      this.classList.toggle('ep-multipanel', Boolean(this.spec.panels && this.spec.panels.length >= 2));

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

    drawPanel(defs, dom, box, panelTitle) {
      const pad = { left: 56, right: 20, top: panelTitle ? 32 : 24, bottom: 46 };
      const pw = box.w - pad.left - pad.right;
      const ph = box.h - pad.top - pad.bottom;
      const ox = box.x;
      const oy = box.y;

      const toX = (x) => ox + pad.left + ((x - dom.xmin) / (dom.xmax - dom.xmin)) * pw;
      const toY = (y) => oy + pad.top + ph - ((y - dom.ymin) / (dom.ymax - dom.ymin)) * ph;

      const clipId = 'ep-clip-' + Math.random().toString(36).slice(2, 8);
      const cp = el('clipPath', { id: clipId });
      cp.appendChild(el('rect', { x: ox + pad.left, y: oy + pad.top, width: pw, height: ph }));
      defs.appendChild(cp);

      const gGrid = el('g');
      const gFills = el('g', { 'clip-path': `url(#${clipId})` });
      const gGuides = el('g', { 'clip-path': `url(#${clipId})` });
      const gCurves = el('g', { 'clip-path': `url(#${clipId})` });
      const gPoints = el('g');
      const gAxes = el('g');
      const gLabels = el('g');

      for (let i = 1; i <= 4; i++) {
        const gx = ox + pad.left + (pw * i) / 5;
        const gy = oy + pad.top + (ph * i) / 5;
        gGrid.appendChild(el('line', { x1: gx, y1: oy + pad.top, x2: gx, y2: oy + pad.top + ph, stroke: 'var(--color-border-subtle)', 'stroke-dasharray': '3 4', opacity: 0.55 }));
        gGrid.appendChild(el('line', { x1: ox + pad.left, y1: gy, x2: ox + pad.left + pw, y2: gy, stroke: 'var(--color-border-subtle)', 'stroke-dasharray': '3 4', opacity: 0.55 }));
      }

      if (panelTitle) {
        gAxes.appendChild(el('text', { x: ox + pad.left + pw / 2, y: oy + 16, 'text-anchor': 'middle', fill: 'var(--color-text)', 'font-size': 12.5, 'font-weight': 700 }, panelTitle));
      }

      gAxes.appendChild(el('line', { x1: ox + pad.left, y1: oy + pad.top + ph, x2: ox + pad.left + pw, y2: oy + pad.top + ph, stroke: 'var(--color-text-muted)', 'stroke-width': 1.5 }));
      gAxes.appendChild(el('line', { x1: ox + pad.left, y1: oy + pad.top, x2: ox + pad.left, y2: oy + pad.top + ph, stroke: 'var(--color-text-muted)', 'stroke-width': 1.5 }));
      gAxes.appendChild(el('text', { x: ox + pad.left + pw / 2, y: oy + box.h - 8, 'text-anchor': 'middle', fill: 'var(--color-text)', 'font-size': 12, 'font-weight': 700 }, dom.xlabel));
      gAxes.appendChild(el('text', { x: ox + 15, y: oy + pad.top + ph / 2, 'text-anchor': 'middle', fill: 'var(--color-text)', 'font-size': 12, 'font-weight': 700, transform: `rotate(-90 ${ox + 15} ${oy + pad.top + ph / 2})` }, dom.ylabel));

      const labelQueue = [];

      const ctx = {
        curve(fn, x0, x1, opts = {}) {
          const steps = opts.steps || 160;
          const spanY = dom.ymax - dom.ymin;
          const yLo = dom.ymin - spanY * 1.5;
          const yHi = dom.ymax + spanY * 1.5;
          let d = '';
          let penUp = true;
          for (let i = 0; i <= steps; i++) {
            const x = x0 + ((x1 - x0) * i) / steps;
            const y = fn(x);
            if (!Number.isFinite(y) || y < yLo || y > yHi) {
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
        hline(y, x0, x1, color) {
          gGuides.appendChild(el('line', {
            x1: toX(x0), y1: toY(y), x2: toX(x1), y2: toY(y),
            stroke: color, 'stroke-width': 1.8, 'stroke-dasharray': '5 4',
          }));
        },
        project(x, y, lx, ly, color) {
          const px = toX(x), py = toY(y);
          gGuides.appendChild(el('line', { x1: px, y1: py, x2: px, y2: oy + pad.top + ph, stroke: color, 'stroke-width': 1.2, 'stroke-dasharray': '3 3', opacity: 0.75 }));
          gGuides.appendChild(el('line', { x1: ox + pad.left, y1: py, x2: px, y2: py, stroke: color, 'stroke-width': 1.2, 'stroke-dasharray': '3 3', opacity: 0.75 }));
          if (lx) gAxes.appendChild(el('text', { x: px, y: oy + pad.top + ph + 15, 'text-anchor': 'middle', fill: color, 'font-size': 11, 'font-weight': 700, class: 'ep-label-halo' }, lx));
          if (ly) gAxes.appendChild(el('text', { x: ox + pad.left - 8, y: py + 4, 'text-anchor': 'end', fill: color, 'font-size': 11, 'font-weight': 700, class: 'ep-label-halo' }, ly));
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

      const flush = () => {
        const placed = resolveLabelCollisions(labelQueue, {
          left: ox + pad.left,
          right: ox + pad.left + pw,
          top: oy + pad.top,
          bottom: oy + pad.top + ph,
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
      };

      return { ctx, flush };
    }

    draw() {
      this.svg.innerHTML = '';
      const defs = el('defs');
      this.svg.appendChild(defs);

      let readouts = [];
      if (this.spec.panels && this.spec.panels.length === 3) {
        const W = 880, H = 640;
        this.svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
        const p0 = this.drawPanel(defs, this.spec.panels[0].domain, { x: 0, y: 0, w: 432, h: 312 }, this.spec.panels[0].title);
        const p1 = this.drawPanel(defs, this.spec.panels[1].domain, { x: 0, y: 326, w: 432, h: 312 }, this.spec.panels[1].title);
        const p2 = this.drawPanel(defs, this.spec.panels[2].domain, { x: 448, y: 163, w: 432, h: 312 }, this.spec.panels[2].title);
        readouts = this.spec.render([p0.ctx, p1.ctx, p2.ctx], this.params, this.baseParams) || [];
        p0.flush();
        p1.flush();
        p2.flush();
      } else if (this.spec.panels && this.spec.panels.length === 2) {
        const W = 880, H = 390;
        this.svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
        const p0 = this.drawPanel(defs, this.spec.panels[0].domain, { x: 0, y: 0, w: 432, h: H }, this.spec.panels[0].title);
        const p1 = this.drawPanel(defs, this.spec.panels[1].domain, { x: 448, y: 0, w: 432, h: H }, this.spec.panels[1].title);
        readouts = this.spec.render([p0.ctx, p1.ctx], this.params, this.baseParams) || [];
        p0.flush();
        p1.flush();
      } else {
        const W = 680, H = 410;
        this.svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
        const p0 = this.drawPanel(defs, this.spec.domain, { x: 0, y: 0, w: W, h: H }, null);
        readouts = this.spec.render(p0.ctx, this.params, this.baseParams) || [];
        p0.flush();
      }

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
