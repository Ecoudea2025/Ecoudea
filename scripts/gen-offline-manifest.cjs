#!/usr/bin/env node
/**
 * Genera dist/offline-manifest.json post-build:
 * - core: shell, herramientas (glosario, millonario, tablero-latex, descargas), KaTeX/fuentes, pagefind.
 * - courses: por curso activo, todas sus clases + recursos (_astro, figuras, imágenes, js).
 * - classes: por clase individual, sus URLs exactas para descarga granular.
 */
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const ROOT = path.resolve(__dirname, '..');
const DIST = path.join(ROOT, 'dist');
const COURSES_DIR = path.join(ROOT, 'src/content/courses');
const CLASSES_DIR = path.join(ROOT, 'src/content/classes');
const ARCHIVE_MANIFEST = path.join(ROOT, 'archive/manifest.json');

const base = (process.env.BASE_PATH || '/Ecoudea').replace(/\/$/, '');

function parseFrontmatter(raw) {
  const m = raw.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!m) return {};
  const data = {};
  for (const line of m[1].split(/\r?\n/)) {
    const kv = line.match(/^([A-Za-z0-9_]+):\s*(.*)$/);
    if (!kv) continue;
    let val = kv[2].trim();
    if ((val.startsWith('"') && val.endsWith('"')) || (val.startsWith("'") && val.endsWith("'"))) {
      val = val.slice(1, -1);
    } else if (val === 'true') val = true;
    else if (val === 'false') val = false;
    else if (/^\d+(\.\d+)?$/.test(val)) val = Number(val);
    data[kv[1]] = val;
  }
  return data;
}

function urlToDistPath(u) {
  let clean = u.split('#')[0].split('?')[0];
  if (base && clean.startsWith(base)) clean = clean.slice(base.length);
  if (!clean.startsWith('/')) clean = '/' + clean;
  let rel = clean.slice(1);
  if (!rel || clean.endsWith('/')) rel = path.join(rel, 'index.html');
  const full = path.join(DIST, rel);
  if (fs.existsSync(full) && fs.statSync(full).isFile()) return full;
  const withIdx = path.join(DIST, rel, 'index.html');
  if (fs.existsSync(withIdx) && fs.statSync(withIdx).isFile()) return withIdx;
  return null;
}

function fileSize(u) {
  const p = urlToDistPath(u);
  return p ? fs.statSync(p).size : 0;
}

function extractAssetsFromCss(cssText) {
  const found = [];
  const re = /url\(["']?([^"')]+)["']?\)/gi;
  let m;
  while ((m = re.exec(cssText)) !== null) {
    const raw = m[1];
    if (!raw || raw.startsWith('http') || raw.startsWith('data:')) continue;
    const cleanNoHash = raw.split('#')[0].split('?')[0];
    if (!cleanNoHash.startsWith(base + '/') && !cleanNoHash.startsWith('/')) continue;
    const withBase = cleanNoHash.startsWith(base + '/') ? cleanNoHash : base + cleanNoHash;
    const afterBase = withBase.slice(base.length);
    if (afterBase.startsWith('/_astro/') || afterBase.startsWith('/assets/')) {
      if (urlToDistPath(withBase)) found.push(withBase);
    }
  }
  return found;
}

function extractAssetsFromHtml(html) {
  const found = new Set();
  const re = /(?:href|src)=["']([^"']+)["']/gi;
  let m;
  while ((m = re.exec(html)) !== null) {
    const raw = m[1];
    if (!raw || raw.startsWith('http') || raw.startsWith('data:') || raw.startsWith('mailto:') || raw.startsWith('#')) continue;
    const cleanNoHash = raw.split('#')[0];
    if (!cleanNoHash.startsWith(base + '/') && !cleanNoHash.startsWith('/')) continue;
    const withBase = cleanNoHash.startsWith(base + '/') ? cleanNoHash : base + cleanNoHash;
    // Sólo recursos estáticos (_astro, assets, favicon, manifest)
    const afterBase = withBase.slice(base.length);
    if (
      afterBase.startsWith('/_astro/') ||
      afterBase.startsWith('/assets/') ||
      afterBase === '/favicon.svg' ||
      afterBase === '/manifest.webmanifest'
    ) {
      const distPath = urlToDistPath(withBase);
      if (distPath) {
        found.add(withBase);
        if (withBase.endsWith('.css')) {
          const css = fs.readFileSync(distPath, 'utf8');
          for (const cssAsset of extractAssetsFromCss(css)) found.add(cssAsset);
        }
      }
    }
  }
  return [...found];
}

function walkDir(dir) {
  const out = [];
  if (!fs.existsSync(dir)) return out;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) out.push(...walkDir(full));
    else out.push(full);
  }
  return out;
}

function main() {
  if (!fs.existsSync(DIST)) {
    console.error('[offline] dist/ no existe. Ejecuta astro build primero.');
    process.exit(1);
  }

  let archivedCourses = new Set();
  if (fs.existsSync(ARCHIVE_MANIFEST)) {
    const arch = JSON.parse(fs.readFileSync(ARCHIVE_MANIFEST, 'utf8'));
    archivedCourses = new Set((arch.courses || []).map((c) => c.id));
  }

  // 1. Core URLs
  const corePages = ['/', '/offline/', '/descargas/', '/glosario/', '/millonario/', '/tablero-latex/', '/laboratorio/', '/acercade/']
    .map((p) => base + p)
    .filter((u) => urlToDistPath(u));

  const coreSet = new Set(corePages);
  for (const p of [
    '/favicon.svg',
    '/manifest.webmanifest',
    '/offline-manifest.json',
    '/assets/images/logo-ecoudea.svg',
    '/assets/images/icon-192.png',
    '/assets/images/icon-512.png',
    '/assets/js/animations.js',
    '/assets/js/enhance.js',
    '/assets/js/eco-plot.js',
    '/assets/js/eco-lab/labels.js',
    '/assets/js/eco-lab/models.js',
    '/assets/js/eco-lab/core.js',
    '/assets/js/offline-manager.js',
  ]) {
    const u = base + p;
    if (p === '/offline-manifest.json' || urlToDistPath(u)) coreSet.add(u);
  }

  // Datos JSON (millonario, etc.)
  for (const f of walkDir(path.join(DIST, 'assets/data'))) {
    const rel = '/' + path.relative(DIST, f).replace(/\\/g, '/');
    coreSet.add(base + rel);
  }

  // Pagefind completo para búsqueda offline
  for (const f of walkDir(path.join(DIST, 'pagefind'))) {
    const rel = '/' + path.relative(DIST, f).replace(/\\/g, '/');
    coreSet.add(base + rel);
  }

  // Assets referenciados por páginas core (CSS, JS, fuentes KaTeX/Inter/Fraunces)
  for (const pageUrl of corePages) {
    const fp = urlToDistPath(pageUrl);
    if (!fp) continue;
    const html = fs.readFileSync(fp, 'utf8');
    for (const asset of extractAssetsFromHtml(html)) coreSet.add(asset);
  }

  const coreUrls = [...coreSet].sort();
  const coreBytes = coreUrls.reduce((acc, u) => acc + fileSize(u), 0);

  // 2. Cursos y clases activas
  const courseMeta = {};
  for (const f of fs.readdirSync(COURSES_DIR).filter((x) => x.endsWith('.md'))) {
    const id = f.replace(/\.md$/, '');
    if (archivedCourses.has(id)) continue;
    const fm = parseFrontmatter(fs.readFileSync(path.join(COURSES_DIR, f), 'utf8'));
    courseMeta[id] = {
      id,
      title: fm.title || id,
      category: fm.category || 'Curso',
      order: typeof fm.order === 'number' ? fm.order : 99,
      image: fm.image ? base + fm.image : null,
    };
  }

  const classesByCourse = {};
  for (const f of fs.readdirSync(CLASSES_DIR).filter((x) => x.endsWith('.md'))) {
    const id = f.replace(/\.md$/, '');
    const fm = parseFrontmatter(fs.readFileSync(path.join(CLASSES_DIR, f), 'utf8'));
    if (fm.draft === true) continue;
    if (!fm.course || !courseMeta[fm.course]) continue;
    if (!classesByCourse[fm.course]) classesByCourse[fm.course] = [];
    classesByCourse[fm.course].push({
      id,
      title: fm.title || id,
      order: typeof fm.order === 'number' ? fm.order : 999,
      classType: fm.classType || 'clase',
    });
  }

  const courses = {};
  const sortedCourseIds = Object.keys(courseMeta).sort((a, b) => courseMeta[a].order - courseMeta[b].order);

  for (const cid of sortedCourseIds) {
    const meta = courseMeta[cid];
    const coursePageUrl = `${base}/cursos/${cid}/`;
    const courseSet = new Set();
    if (urlToDistPath(coursePageUrl)) {
      courseSet.add(coursePageUrl);
      const html = fs.readFileSync(urlToDistPath(coursePageUrl), 'utf8');
      for (const a of extractAssetsFromHtml(html)) {
        if (!coreSet.has(a)) courseSet.add(a);
      }
    }
    if (meta.image && urlToDistPath(meta.image) && !coreSet.has(meta.image)) {
      courseSet.add(meta.image);
    }

    const clsList = (classesByCourse[cid] || []).sort((a, b) => a.order - b.order);
    const classEntries = [];

    for (const cl of clsList) {
      const classUrl = `${base}/cursos/${cid}/${cl.id}/`;
      const fp = urlToDistPath(classUrl);
      if (!fp) continue;
      const html = fs.readFileSync(fp, 'utf8');
      const assets = extractAssetsFromHtml(html).filter((a) => !coreSet.has(a));
      const urls = [classUrl, ...assets];
      const bytes = urls.reduce((acc, u) => acc + fileSize(u), 0);

      for (const u of urls) courseSet.add(u);
      classEntries.push({
        id: cl.id,
        title: cl.title,
        order: cl.order,
        classType: cl.classType,
        url: classUrl,
        bytes,
        urls,
      });
    }

    const urls = [...courseSet].sort();
    const bytes = urls.reduce((acc, u) => acc + fileSize(u), 0);
    courses[cid] = {
      id: cid,
      title: meta.title,
      category: meta.category,
      order: meta.order,
      url: coursePageUrl,
      classCount: classEntries.length,
      bytes,
      urls,
      classes: classEntries,
    };
  }

  const hash = crypto.createHash('sha256');
  hash.update(JSON.stringify({ coreUrls, coreBytes, courses: Object.values(courses).map((c) => [c.id, c.bytes, c.urls.length]) }));
  const version = hash.digest('hex').slice(0, 12);

  const manifest = {
    version,
    generatedAt: new Date().toISOString(),
    base,
    core: {
      bytes: coreBytes,
      urls: coreUrls,
    },
    courses,
  };

  fs.writeFileSync(path.join(DIST, 'offline-manifest.json'), JSON.stringify(manifest));
  const totalCourseMB = (Object.values(courses).reduce((a, c) => a + c.bytes, 0) / (1024 * 1024)).toFixed(2);
  const coreMB = (coreBytes / (1024 * 1024)).toFixed(2);
  console.log(`[offline] Manifest v${version}: core ${coreUrls.length} archivos (${coreMB} MB), ${Object.keys(courses).length} cursos (${totalCourseMB} MB).`);
}

main();
