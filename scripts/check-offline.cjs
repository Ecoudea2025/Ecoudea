#!/usr/bin/env node
/**
 * Valida que dist/offline-manifest.json exista y que todas sus URLs
 * correspondan a archivos reales dentro de dist/.
 */
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const DIST = path.join(ROOT, 'dist');
const MANIFEST_PATH = path.join(DIST, 'offline-manifest.json');

if (!fs.existsSync(MANIFEST_PATH)) {
  console.error('[check:offline] Falta dist/offline-manifest.json');
  process.exit(1);
}

const manifest = JSON.parse(fs.readFileSync(MANIFEST_PATH, 'utf8'));
const base = (manifest.base || '').replace(/\/$/, '');

function existsInDist(u) {
  let clean = u.split('#')[0].split('?')[0];
  if (base && clean.startsWith(base)) clean = clean.slice(base.length);
  if (!clean.startsWith('/')) clean = '/' + clean;
  let rel = clean.slice(1);
  if (!rel || clean.endsWith('/')) rel = path.join(rel, 'index.html');
  const full = path.join(DIST, rel);
  if (fs.existsSync(full) && fs.statSync(full).isFile()) return true;
  const withIdx = path.join(DIST, rel, 'index.html');
  return fs.existsSync(withIdx) && fs.statSync(withIdx).isFile();
}

let missing = 0;
const allUrls = new Set(manifest.core?.urls || []);
for (const c of Object.values(manifest.courses || {})) {
  for (const u of c.urls || []) allUrls.add(u);
}

for (const u of allUrls) {
  if (!existsInDist(u)) {
    console.error(`[check:offline] URL faltante en dist/: ${u}`);
    missing++;
  }
}

if (missing > 0) {
  console.error(`[check:offline] ERROR: ${missing} URLs rotas en offline-manifest.json`);
  process.exit(1);
}

console.log(`[check:offline] OK: ${allUrls.size} URLs verificadas en dist/ (v${manifest.version}).`);
