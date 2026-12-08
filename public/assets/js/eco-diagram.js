/**
 * Ecoudea Eco-Diagram (<eco-diagram>)
 * Tercer sistema gráfico: diagramas conceptuales y flujos vectoriales desde especificaciones en texto.
 * Diseñado específicamente para esquemas sin plano cartesiano (flujos circulares, biosfera, ciclos, líneas de tiempo).
 */
(function () {
  'use strict';

  const SVG_NS = 'http://www.w3.org/2000/svg';

  const ICONS = {
    home: 'M3 10.5L12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1v-9.5z',
    factory: 'M3 21V9l6 4V9l6 4V4h6v17H3z',
    bank: 'M3 10h18M5 10v8M9 10v8M15 10v8M19 10v8M2 20h20M12 3l10 5H2l10-5z',
    gov: 'M4 20h16M6 17V9M10 17V9M14 17V9M18 17V9M3 9h18L12 4 3 9z',
    leaf: 'M5 21c7 0 14-5 14-14V3h-4C8 3 3 10 3 17l2 4z',
    globe: 'M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm0 0v20M2 12h20',
  };

  const DIAGRAMS = {
    'flujo-williamson': {
      title: 'Flujo Circular en Economía Cerrada (Modelo de Williamson)',
      caption: 'Las familias venden trabajo y compran bienes; las firmas pagan salarios y producen; el gobierno recauda T y compra G. El resto del mundo queda fuera sin flujos.',
      width: 820,
      height: 430,
      zones: [
        { x: 24, y: 24, w: 590, h: 382, title: 'Economía Cerrada (Equilibrio General)', color: 'var(--color-accent)' },
        { x: 636, y: 80, w: 162, h: 270, title: 'Resto del Mundo', sub: 'Sin flujos (X = M = 0)', color: 'var(--color-text-muted)', dashed: true },
      ],
      nodes: [
        { id: 'fam', x: 60, y: 155, w: 155, h: 92, label: 'Familias', sub: 'Consumo C · Ocio ℓ · Trabajo N', icon: 'home', color: '#0284c7' },
        { id: 'mkt', x: 255, y: 155, w: 140, h: 92, label: 'Mercados', sub: 'Bienes (P=1) · Trabajo (W)', icon: 'bank', color: 'var(--color-accent-ink)' },
        { id: 'firm', x: 435, y: 155, w: 155, h: 92, label: 'Firmas', sub: 'Producción Y = zF(K,N) · Π', icon: 'factory', color: '#d97706' },
        { id: 'gov', x: 245, y: 300, w: 160, h: 82, label: 'Gobierno', sub: 'Impuestos T · Gasto G', icon: 'gov', color: '#7c3aed' },
      ],
      edges: [
        { from: [138, 155], to: [512, 155], c1: [210, 62], c2: [440, 62], label: 'Trabajo N^s y N^d →', color: '#0284c7', lpos: [325, 82] },
        { from: [512, 155], to: [138, 155], c1: [440, 108], c2: [210, 108], label: '← Salarios W·N + Beneficios Π', color: '#d97706', lpos: [325, 128] },
        { from: [215, 200], to: [255, 200], label: 'C', color: 'var(--color-accent-ink)', lpos: [235, 188] },
        { from: [395, 200], to: [435, 200], label: 'Y', color: 'var(--color-accent-ink)', lpos: [415, 188] },
        { from: [138, 247], to: [245, 340], c1: [148, 315], c2: [195, 340], label: 'Impuestos T', color: '#7c3aed', lpos: [172, 314] },
        { from: [405, 340], to: [512, 247], c1: [460, 340], c2: [500, 315], label: 'Gasto público G', color: '#7c3aed', lpos: [478, 314] },
      ],
    },
    'biosfera': {
      title: 'Sistema Económico Inserto en la Biosfera y Entorno Físico',
      caption: 'La economía recibe energía y materiales de la biosfera y devuelve residuos y contaminación.',
      width: 820,
      height: 440,
      zones: [
        { x: 24, y: 24, w: 772, h: 392, title: 'Biosfera y Entorno Físico', sub: 'Energía · Minerales · Aire · Agua · Plantas · Animales · Tierra · Suelo', color: 'var(--color-accent)' },
      ],
      nodes: [
        { id: 'hog', x: 90, y: 155, w: 175, h: 86, label: 'Hogares', sub: 'Consumo · Trabajo', icon: 'home', color: '#0284c7' },
        { id: 'emp', x: 555, y: 155, w: 175, h: 86, label: 'Empresas', sub: 'Producción · Inversión', icon: 'factory', color: '#0284c7' },
        { id: 'gob', x: 322, y: 292, w: 176, h: 82, label: 'Gobierno', sub: 'Regulación · Bienes públicos', icon: 'gov', color: '#7c3aed' },
      ],
      edges: [
        { from: [178, 86], to: [178, 155], label: 'Recursos naturales', color: 'var(--color-accent-ink)', lpos: [178, 118] },
        { from: [642, 86], to: [642, 155], label: 'Insumos y energía', color: 'var(--color-accent-ink)', lpos: [642, 118] },
        { from: [265, 180], to: [555, 180], label: 'Trabajo →', color: '#0284c7', lpos: [410, 168] },
        { from: [555, 215], to: [265, 215], label: '← Bienes y servicios', color: '#d97706', lpos: [410, 232] },
        { from: [195, 241], to: [322, 326], label: 'Impuestos', color: 'var(--color-accent-ink)', lpos: [236, 294] },
        { from: [322, 348], to: [165, 241], label: 'Servicios', color: 'var(--color-text-muted)', lpos: [215, 336] },
        { from: [498, 332], to: [625, 241], label: 'Leyes y subsidios', color: 'var(--color-text-muted)', lpos: [576, 304] },
        { from: [130, 241], to: [130, 392], label: 'Residuos', color: '#e11d48', lpos: [130, 355] },
        { from: [680, 241], to: [680, 392], label: 'Contaminación', color: '#e11d48', lpos: [680, 355] },
      ],
    },
    'condorcet-ciclo': {
      title: 'Paradoja de Condorcet: Ciclo Mayoritario Intransitivo',
      caption: 'Aunque cada votante tiene preferencias individuales transitivas, la regla de mayoría simple produce el ciclo A ≻ B ≻ C ≻ A.',
      width: 780,
      height: 410,
      zones: [
        { x: 24, y: 24, w: 732, h: 362, title: 'Regla de Mayoría por Pares (3 votantes)', sub: 'V1: A ≻ B ≻ C · V2: B ≻ C ≻ A · V3: C ≻ A ≻ B', color: 'var(--color-accent)' },
      ],
      nodes: [
        { id: 'opA', x: 300, y: 78, w: 180, h: 74, label: 'Opción A', sub: 'Parque metropolitano', icon: 'leaf', color: '#0284c7' },
        { id: 'opB', x: 85, y: 274, w: 180, h: 74, label: 'Opción B', sub: 'Biblioteca pública', icon: 'bank', color: '#d97706' },
        { id: 'opC', x: 515, y: 274, w: 180, h: 74, label: 'Opción C', sub: 'Línea de metro', icon: 'globe', color: '#7c3aed' },
      ],
      edges: [
        { from: [300, 128], to: [175, 274], c1: [215, 160], c2: [185, 215], label: 'A vence a B (2 a 1)', color: '#e11d48', lpos: [148, 192] },
        { from: [265, 311], to: [515, 311], label: 'B vence a C (2 a 1) →', color: '#e11d48', lpos: [390, 294] },
        { from: [605, 274], to: [480, 128], c1: [595, 215], c2: [565, 160], label: 'C vence a A (2 a 1)', color: '#e11d48', lpos: [632, 192] },
      ],
    },
  };

  function el(tag, attrs, text) {
    const n = document.createElementNS(SVG_NS, tag);
    if (attrs) for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, String(v));
    if (text !== undefined) n.textContent = text;
    return n;
  }

  function renderDiagramSVG(spec) {
    const svg = el('svg', {
      class: 'ep-svg',
      viewBox: `0 0 ${spec.width} ${spec.height}`,
      role: 'img',
      'aria-label': spec.title,
    });

    const defs = el('defs');
    const mkArrow = (id, color) => {
      const m = el('marker', { id, viewBox: '0 0 10 10', refX: 8, refY: 5, markerWidth: 7, markerHeight: 7, orient: 'auto-start-reverse' });
      m.appendChild(el('path', { d: 'M 0 1.5 L 8.5 5 L 0 8.5 z', fill: color }));
      return m;
    };
    defs.appendChild(mkArrow('eco-arr-default', 'var(--color-text)'));

    const colorIds = new Map();
    let idx = 0;
    const arrowFor = (c) => {
      if (!colorIds.has(c)) {
        const id = `eco-arr-${idx++}`;
        defs.appendChild(mkArrow(id, c));
        colorIds.set(c, id);
      }
      return `url(#${colorIds.get(c)})`;
    };
    svg.appendChild(defs);

    // Zonas / contenedores
    for (const z of spec.zones || []) {
      const rect = el('rect', {
        x: z.x, y: z.y, width: z.w, height: z.h, rx: 16,
        fill: 'var(--color-elevated)', 'fill-opacity': z.dashed ? 0.25 : 0.45,
        stroke: z.color, 'stroke-width': 2,
      });
      if (z.dashed) rect.setAttribute('stroke-dasharray', '7 5');
      svg.appendChild(rect);

      svg.appendChild(el('text', {
        x: z.x + z.w / 2, y: z.y + 24, 'text-anchor': 'middle',
        fill: z.color, 'font-size': 14, 'font-weight': 800,
      }, z.title));

      if (z.sub) {
        svg.appendChild(el('text', {
          x: z.x + z.w / 2, y: z.y + 44, 'text-anchor': 'middle',
          fill: 'var(--color-text-muted)', 'font-size': 11.5, 'font-weight': 500,
        }, z.sub));
      }
    }

    // Aristas vectoriales
    for (const e of spec.edges || []) {
      const [x1, y1] = e.from;
      const [x2, y2] = e.to;
      const d = e.c1 && e.c2
        ? `M ${x1} ${y1} C ${e.c1[0]} ${e.c1[1]}, ${e.c2[0]} ${e.c2[1]}, ${x2} ${y2}`
        : `M ${x1} ${y1} L ${x2} ${y2}`;
      svg.appendChild(el('path', {
        d, fill: 'none', stroke: e.color, 'stroke-width': 2.4,
        'stroke-linecap': 'round', 'marker-end': arrowFor(e.color),
      }));

      if (e.label) {
        const lx = e.lpos ? e.lpos[0] : (x1 + x2) / 2;
        const ly = e.lpos ? e.lpos[1] : (y1 + y2) / 2;
        const w = Math.max(40, e.label.length * 6.8 + 16);
        svg.appendChild(el('rect', {
          x: lx - w / 2, y: ly - 11, width: w, height: 22, rx: 11,
          fill: 'var(--color-surface)', stroke: e.color, 'stroke-width': 1, 'stroke-opacity': 0.5,
        }));
        svg.appendChild(el('text', {
          x: lx, y: ly + 4, 'text-anchor': 'middle',
          fill: e.color, 'font-size': 11.5, 'font-weight': 700,
        }, e.label));
      }
    }

    // Nodos con icono vectorial
    for (const n of spec.nodes || []) {
      const g = el('g');
      g.appendChild(el('rect', {
        x: n.x, y: n.y, width: n.w, height: n.h, rx: 14,
        fill: 'var(--color-card)', stroke: n.color, 'stroke-width': 2.2,
      }));
      if (n.icon && ICONS[n.icon]) {
        const ig = el('g', { transform: `translate(${n.x + 12}, ${n.y + 12}) scale(0.85)` });
        ig.appendChild(el('path', { d: ICONS[n.icon], fill: 'none', stroke: n.color, 'stroke-width': 2, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }));
        g.appendChild(ig);
      }
      g.appendChild(el('text', {
        x: n.x + n.w / 2 + 6, y: n.y + 29, 'text-anchor': 'middle',
        fill: 'var(--color-text)', 'font-size': 14.5, 'font-weight': 800,
      }, n.label));
      if (n.sub) {
        g.appendChild(el('text', {
          x: n.x + n.w / 2, y: n.y + 58, 'text-anchor': 'middle',
          fill: 'var(--color-text-muted)', 'font-size': 11, 'font-weight': 500,
        }, n.sub));
      }
      svg.appendChild(g);
    }

    return svg;
  }

  class EcoDiagramElement extends HTMLElement {
    connectedCallback() {
      if (this._mounted) return;
      this._mounted = true;
      const id = this.getAttribute('diagram');
      const spec = DIAGRAMS[id];
      if (!spec) {
        this.innerHTML = `<div class="p-4 text-sm border border-rose-500/40 rounded-xl">Diagrama no encontrado: <code>${id}</code></div>`;
        return;
      }
      this.className = 'eco-figure eco-diagram-root not-prose block my-8 rounded-2xl border border-border-subtle bg-elevated/50 p-4';
      const svg = renderDiagramSVG(spec);
      const fig = document.createElement('figure');
      fig.className = 'eco-figure m-0';
      fig.appendChild(svg);
      if (spec.caption) {
        const cap = document.createElement('figcaption');
        cap.textContent = spec.caption;
        fig.appendChild(cap);
      }
      this.appendChild(fig);
    }
  }

  if (!customElements.get('eco-diagram')) {
    customElements.define('eco-diagram', EcoDiagramElement);
  }
})();
