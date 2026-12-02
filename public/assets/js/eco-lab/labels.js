/**
 * Ecoudea Eco-Lab — Colisionador geométrico de etiquetas (UMD: navegador + Node ESM).
 * Evita solapamientos contra:
 *   1. Otras etiquetas ya ubicadas
 *   2. Puntos / marcadores (r + margen)
 *   3. Polilíneas de curvas activas (segmento-caja)
 *   4. Bordes del área de dibujo
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.EcoLabLabels = factory();
  }
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  function boxFromItem(it, cx, cy) {
    const fs = it.fontSize || 12;
    const w = Math.max(20, (it.text || '').length * (fs * 0.60) + 10);
    const h = fs + 6;
    let x = cx;
    if (it.anchor === 'middle') x = cx - w / 2;
    else if (it.anchor === 'end') x = cx - w;
    return { x, y: cy - h / 2, w, h, cx, cy };
  }

  function boxesOverlap(a, b, pad = 3) {
    const ox = Math.min(a.x + a.w + pad, b.x + b.w + pad) - Math.max(a.x - pad, b.x - pad);
    const oy = Math.min(a.y + a.h + pad, b.y + b.h + pad) - Math.max(a.y - pad, b.y - pad);
    return ox > 0 && oy > 0 ? ox * oy : 0;
  }

  function pointToBoxDist(px, py, box) {
    const dx = Math.max(box.x - px, 0, px - (box.x + box.w));
    const dy = Math.max(box.y - py, 0, py - (box.y + box.h));
    return Math.hypot(dx, dy);
  }

  function segToBoxDist(x1, y1, x2, y2, box) {
    // Muestreo rápido de 5 puntos + extremos; suficiente para curvas densas
    let best = Math.min(pointToBoxDist(x1, y1, box), pointToBoxDist(x2, y2, box));
    if (best === 0) return 0;
    for (let t = 0.25; t < 1; t += 0.25) {
      const d = pointToBoxDist(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, box);
      if (d < best) best = d;
      if (best === 0) return 0;
    }
    return best;
  }

  function penaltyForBox(box, placedBoxes, obstacles, bounds, anchorX, anchorY, allowCurveTouch) {
    let cost = 0;

    // 1. Fuera de límites
    const margin = 4;
    if (box.x < bounds.left + margin) cost += 25000 + (bounds.left + margin - box.x) * 200;
    if (box.x + box.w > bounds.right - margin) cost += 25000 + (box.x + box.w - (bounds.right - margin)) * 200;
    if (box.y < bounds.top + margin) cost += 25000 + (bounds.top + margin - box.y) * 200;
    if (box.y + box.h > bounds.bottom - margin) cost += 25000 + (box.y + box.h - (bounds.bottom - margin)) * 200;

    // 2. Contra etiquetas ya colocadas
    for (let i = 0; i < placedBoxes.length; i++) {
      const area = boxesOverlap(box, placedBoxes[i], 4);
      if (area > 0) cost += 15000 + area * 40;
    }

    // 3. Contra puntos marcados
    const pts = obstacles.points || [];
    for (let i = 0; i < pts.length; i++) {
      const p = pts[i];
      const d = pointToBoxDist(p.px, p.py, box);
      const minD = (p.r || 6) + 5;
      if (d < minD) cost += 9000 + (minD - d) * 300;
    }

    // 4. Contra curvas activas (polilíneas)
    if (!allowCurveTouch) {
      const lines = obstacles.polylines || [];
      const minLineDist = 6;
      for (let i = 0; i < lines.length; i++) {
        const poly = lines[i];
        if (!poly || poly.length < 2) continue;
        // Submuestreo paso 2 para velocidad manteniendo precisión
        const step = poly.length > 60 ? 2 : 1;
        for (let j = 0; j < poly.length - step; j += step) {
          const a = poly[j];
          const b = poly[Math.min(j + step, poly.length - 1)];
          // AABB rápido antes del cálculo de distancia
          const minX = Math.min(a.px, b.px) - minLineDist;
          const maxX = Math.max(a.px, b.px) + minLineDist;
          const minY = Math.min(a.py, b.py) - minLineDist;
          const maxY = Math.max(a.py, b.py) + minLineDist;
          if (box.x + box.w < minX || box.x > maxX || box.y + box.h < minY || box.y > maxY) continue;
          const d = segToBoxDist(a.px, a.py, b.px, b.py, box);
          if (d < minLineDist) {
            cost += 1800 + (minLineDist - d) * 260;
          }
        }
      }
    }

    // 5. Distancia al punto ancla (preferir cercanía)
    const distAnchor = Math.hypot(box.cx - anchorX, box.cy - anchorY);
    cost += distAnchor * 2.4;
    return cost;
  }

  /**
   * @param {Array} items - [{ px, py, text, anchor, fontSize, color, priority, allowCurveTouch, leader }]
   * @param {Object} bounds - { left, right, top, bottom }
   * @param {Object} obstacles - { points: [{px, py, r}], polylines: [[{px, py}, ...]] }
   */
  function resolveLabelCollisions(items, bounds, obstacles = {}) {
    const ordered = items
      .map((it, idx) => ({ ...it, _idx: idx, _prio: it.priority || 0 }))
      .sort((a, b) => b._prio - a._prio || a._idx - b._idx);

    const placedBoxes = [];
    const results = new Array(items.length);

    const dirs = [
      [0, -1], [1, -1], [1, 0], [1, 1],
      [0, 1], [-1, 1], [-1, 0], [-1, -1],
      [0.5, -1], [1, -0.4], [1, 0.4], [-0.5, -1],
      [-1, -0.4], [-1, 0.4], [0.5, 1], [-0.5, 1],
    ];
    const radii = [0, 12, 22, 34, 48, 64, 80, 98];

    for (const it of ordered) {
      const anchorX = it.anchorX !== undefined ? it.anchorX : it.px;
      const anchorY = it.anchorY !== undefined ? it.anchorY : it.py;
      let bestBox = null;
      let bestCost = Infinity;

      // Probar posición original primero
      const initialBox = boxFromItem(it, it.px, it.py);
      const initialCost = penaltyForBox(initialBox, placedBoxes, obstacles, bounds, anchorX, anchorY, it.allowCurveTouch);
      bestBox = initialBox;
      bestCost = initialCost;

      if (initialCost > 80) {
        for (const r of radii) {
          if (r === 0) continue;
          for (const [dx, dy] of dirs) {
            const norm = Math.hypot(dx, dy) || 1;
            const cx = it.px + (dx / norm) * r;
            const cy = it.py + (dy / norm) * r;
            const cand = boxFromItem(it, cx, cy);
            const c = penaltyForBox(cand, placedBoxes, obstacles, bounds, anchorX, anchorY, it.allowCurveTouch);
            if (c < bestCost) {
              bestCost = c;
              bestBox = cand;
              if (c < 40) break;
            }
          }
          if (bestCost < 40) break;
        }
      }

      // Clamp suave final
      if (bestBox.x < bounds.left + 3) {
        const dx = bounds.left + 3 - bestBox.x;
        bestBox.x += dx; bestBox.cx += dx;
      }
      if (bestBox.x + bestBox.w > bounds.right - 3) {
        const dx = bestBox.x + bestBox.w - (bounds.right - 3);
        bestBox.x -= dx; bestBox.cx -= dx;
      }
      if (bestBox.y < bounds.top + 3) {
        const dy = bounds.top + 3 - bestBox.y;
        bestBox.y += dy; bestBox.cy += dy;
      }
      if (bestBox.y + bestBox.h > bounds.bottom - 3) {
        const dy = bestBox.y + bestBox.h - (bounds.bottom - 3);
        bestBox.y -= dy; bestBox.cy -= dy;
      }

      placedBoxes.push(bestBox);
      const movedDist = Math.hypot(bestBox.cx - anchorX, bestBox.cy - anchorY);
      results[it._idx] = {
        ...it,
        px: bestBox.cx,
        py: bestBox.cy,
        anchorX,
        anchorY,
        hasLeader: it.leader !== false && movedDist > 22,
        _box: bestBox,
      };
    }

    return results;
  }

  function auditCollisions(resolved, obstacles = {}, bounds) {
    const issues = [];
    for (let i = 0; i < resolved.length; i++) {
      const a = resolved[i]._box;
      if (!a) continue;
      if (bounds) {
        if (a.x < bounds.left || a.x + a.w > bounds.right || a.y < bounds.top || a.y + a.h > bounds.bottom) {
          issues.push({ kind: 'out-of-bounds', text: resolved[i].text });
        }
      }
      for (let j = i + 1; j < resolved.length; j++) {
        const b = resolved[j]._box;
        if (b && boxesOverlap(a, b, 1) > 0) {
          issues.push({ kind: 'text-text', a: resolved[i].text, b: resolved[j].text });
        }
      }
      for (const p of obstacles.points || []) {
        if (pointToBoxDist(p.px, p.py, a) < (p.r || 5)) {
          issues.push({ kind: 'text-point', text: resolved[i].text });
        }
      }
    }
    return issues;
  }

  return { resolveLabelCollisions, auditCollisions, boxFromItem };
});
