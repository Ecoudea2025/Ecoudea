#!/usr/bin/env node
/**
 * Gate de Eco-Lab: barre todos los modelos y layouts en extremos de sliders
 * (min, mid, max) y presets, verificando 0 solapamientos de etiquetas.
 */
import '../public/assets/js/eco-lab/labels.js';
import '../public/assets/js/eco-lab/models.js';

const { resolveLabelCollisions, auditCollisions } = globalThis.EcoLabLabels;
const models = globalThis.EcoLabModels;

const VB_W = 540;
const VB_H = 380;
const PAD = { left: 56, right: 24, top: 26, bottom: 44 };
const bounds = { left: PAD.left + 4, right: VB_W - PAD.right - 4, top: PAD.top + 4, bottom: VB_H - PAD.bottom - 4 };

function checkPanels(modelId, layout, state, base) {
  const spec = models[modelId];
  const panels = spec.buildPanels(state, base, layout);
  const issues = [];

  for (const panel of panels) {
    const { domain, curves = [], points = [], labels = [] } = panel;
    const { xmin, xmax, ymin, ymax } = domain;
    const plotW = VB_W - PAD.left - PAD.right;
    const plotH = VB_H - PAD.top - PAD.bottom;
    const px = (x) => PAD.left + ((x - xmin) / (xmax - xmin)) * plotW;
    const py = (y) => PAD.top + plotH - ((y - ymin) / (ymax - ymin)) * plotH;

    const polyObstacles = [];
    const pointObstacles = [];
    const labelQueue = [];

    for (const c of curves) {
      if (!c.pts || c.pts.length < 2) continue;
      const mapped = c.pts
        .filter(([x, y]) => Number.isFinite(x) && Number.isFinite(y) && x >= xmin - 1e-6 && x <= xmax + 1e-6 && y >= ymin - 1e-6 && y <= ymax + 1e-6)
        .map(([x, y]) => ({ px: px(x), py: py(y) }));
      if (mapped.length < 2) continue;
      if (!c.ghost) polyObstacles.push(mapped);
      if (c.label) {
        const tip = mapped[Math.max(0, Math.min(mapped.length - 1, Math.floor(mapped.length * 0.86)))];
        labelQueue.push({ px: tip.px + 6, py: tip.py - 12, anchorX: tip.px, anchorY: tip.py, text: c.label, anchor: 'middle', fontSize: 12, priority: 5, leader: false });
      }
    }
    for (const pt of points) {
      const cx = px(pt.x), cy = py(pt.y);
      if (cx < PAD.left - 4 || cx > VB_W - PAD.right + 4 || cy < PAD.top - 4 || cy > VB_H - PAD.bottom + 4) continue;
      const r = pt.r || 6;
      pointObstacles.push({ px: cx, py: cy, r });
      if (pt.label) {
        labelQueue.push({ px: cx + 12, py: cy - 14, anchorX: cx, anchorY: cy, text: pt.label, anchor: 'start', fontSize: 12.5, priority: pt.priority || 8 });
      }
    }
    for (const lb of labels) {
      const lx = px(lb.x), ly = py(lb.y);
      labelQueue.push({ px: lx, py: ly, anchorX: lx, anchorY: ly, text: lb.text, anchor: lb.anchor || 'middle', fontSize: 11.5, priority: lb.priority || 7, allowCurveTouch: lb.allowCurveTouch });
    }

    const placed = resolveLabelCollisions(labelQueue, bounds, { points: pointObstacles, polylines: polyObstacles });
    const found = auditCollisions(placed, { points: pointObstacles, polylines: polyObstacles }, bounds);
    for (const f of found) {
      issues.push({ modelId, layout, panel: panel.id, ...f });
    }
  }
  return issues;
}

let totalChecks = 0;
const allIssues = [];

for (const [id, spec] of Object.entries(models)) {
  const base = spec.solve(spec.defaults);
  const layouts = spec.supportedLayouts || [spec.defaultLayout || '3'];

  for (const layout of layouts) {
    // 1. Default
    totalChecks++;
    allIssues.push(...checkPanels(id, layout, base, base));

    // 2. Presets
    for (const pr of spec.presets || []) {
      totalChecks++;
      allIssues.push(...checkPanels(id, layout, spec.solve(pr.params), base));
    }

    // 3. Extremos de cada slider
    for (const s of spec.sliders) {
      for (const val of [s.min, (s.min + s.max) / 2, s.max]) {
        totalChecks++;
        const p = { ...spec.defaults, [s.key]: val };
        allIssues.push(...checkPanels(id, layout, spec.solve(p), base));
      }
    }
  }
}

if (allIssues.length > 0) {
  console.error(`[eco-lab] ${allIssues.length} solapamientos detectados en ${totalChecks} escenarios:`);
  for (const is of allIssues.slice(0, 20)) console.error(' -', is);
  process.exit(1);
}
console.log(`[eco-lab] ${totalChecks} escenarios verificados: 0 solapamientos.`);
