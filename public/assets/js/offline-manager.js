/**
 * Ecoudea Offline & Study Progress Manager
 * - Gestiona descarga/borrado por curso y por clase contra sw.js v3.
 * - Registra progreso liviano local ("última clase vista" y clases leídas).
 * - Compatible con Astro View Transitions (astro:page-load).
 */
(function () {
  'use strict';

  const PROGRESS_KEY = 'ecoudea-progress-v1';
  const OFFLINE_META_KEY = 'ecoudea-offline-meta-v1';
  const COURSE_PREFIX = 'ecoudea-course-';
  const CLASS_PREFIX = 'ecoudea-class-';

  function getBase() {
    const m = document.querySelector('meta[name="astro-base"]');
    return (m ? m.getAttribute('content') : '').replace(/\/$/, '');
  }

  function formatBytes(bytes) {
    if (!bytes || bytes < 1024) return `${bytes || 0} B`;
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(0)} KB`;
    return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
  }

  let manifestPromise = null;
  async function loadManifest(force = false) {
    if (!manifestPromise || force) {
      const url = `${getBase()}/offline-manifest.json`;
      manifestPromise = fetch(url)
        .then((r) => {
          if (!r.ok) {
            manifestPromise = null;
            return null;
          }
          return r.json();
        })
        .catch(() => {
          manifestPromise = null;
          return null;
        });
    }
    return manifestPromise;
  }

  function readJson(key, fallback) {
    try {
      const raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch {
      return fallback;
    }
  }

  function writeJson(key, val) {
    try {
      localStorage.setItem(key, JSON.stringify(val));
    } catch {}
  }

  // ── Progreso de estudio liviano ──────────────────────────────────
  function getProgress() {
    return readJson(PROGRESS_KEY, { courses: {}, last: null });
  }

  function markVisited(courseId, classId, title, url) {
    if (!courseId || !classId) return;
    const data = getProgress();
    data.last = { courseId, classId, title, url, ts: Date.now() };
    if (!data.courses[courseId]) data.courses[courseId] = { completed: [], lastClass: null };
    data.courses[courseId].lastClass = { classId, title, url, ts: Date.now() };
    writeJson(PROGRESS_KEY, data);
  }

  function isCompleted(courseId, classId) {
    const data = getProgress();
    const list = data.courses[courseId]?.completed || [];
    return list.includes(classId);
  }

  function toggleCompleted(courseId, classId) {
    const data = getProgress();
    if (!data.courses[courseId]) data.courses[courseId] = { completed: [], lastClass: null };
    const set = new Set(data.courses[courseId].completed || []);
    if (set.has(classId)) set.delete(classId);
    else set.add(classId);
    data.courses[courseId].completed = [...set];
    writeJson(PROGRESS_KEY, data);
    return set.has(classId);
  }

  // ── Estado offline en Cache API ──────────────────────────────────
  async function getCacheStatus() {
    if (!('caches' in window)) return { courses: {}, classes: {} };
    const keys = await caches.keys();
    const courses = {};
    const classes = {};
    for (const k of keys) {
      if (k.startsWith(COURSE_PREFIX)) courses[k.slice(COURSE_PREFIX.length)] = true;
      else if (k.startsWith(CLASS_PREFIX)) classes[k.slice(CLASS_PREFIX.length)] = true;
    }
    return { courses, classes };
  }

  async function requestPersist() {
    if (navigator.storage && typeof navigator.storage.persist === 'function') {
      try {
        await navigator.storage.persist();
      } catch {}
    }
  }

  async function getController() {
    if (!('serviceWorker' in navigator)) return null;
    const reg = await navigator.serviceWorker.ready;
    return navigator.serviceWorker.controller || reg.active;
  }

  const listeners = new Map();
  if ('serviceWorker' in navigator) {
    navigator.serviceWorker.addEventListener('message', (e) => {
      const msg = e.data || {};
      if (!msg.id) return;
      const cb = listeners.get(msg.id);
      if (cb) cb(msg);
      if (msg.type === 'OFFLINE_DONE' || msg.type === 'OFFLINE_DELETED') {
        listeners.delete(msg.id);
        window.dispatchEvent(new CustomEvent('ecoudea:offline-updated', { detail: msg }));
        if (msg.type === 'OFFLINE_DONE') {
          window.dispatchEvent(new CustomEvent('ecoudea:toast', { detail: { message: 'Disponible sin conexión' } }));
        }
      }
    });
  }

  async function downloadUrls(id, cacheName, urls, onProgress, force = false) {
    const sw = await getController();
    if (!sw) throw new Error('Service Worker no disponible');
    await requestPersist();
    return new Promise((resolve) => {
      listeners.set(id, (msg) => {
        if (onProgress) onProgress(msg);
        if (msg.type === 'OFFLINE_DONE') resolve(msg);
      });
      sw.postMessage({ type: 'DOWNLOAD_URLS', id, cacheName, urls, force });
    });
  }

  async function deleteCache(id, cacheName) {
    const sw = await getController();
    if (sw) {
      return new Promise((resolve) => {
        listeners.set(id, (msg) => {
          if (msg.type === 'OFFLINE_DELETED') resolve(msg);
        });
        sw.postMessage({ type: 'DELETE_CACHE', id, cacheName });
      });
    } else if ('caches' in window) {
      await caches.delete(cacheName);
      window.dispatchEvent(new CustomEvent('ecoudea:offline-updated', { detail: { id, cacheName } }));
    }
  }

  let coreSyncPromise = null;
  function isCoreCached(manifest) {
    if (!manifest) return false;
    const meta = readJson(OFFLINE_META_KEY, {});
    return meta.coreVersion === manifest.version;
  }

  async function ensureCoreCached(force = false) {
    if (!navigator.onLine) return null;
    if (coreSyncPromise && !force) return coreSyncPromise;
    coreSyncPromise = (async () => {
      const manifest = await loadManifest();
      if (!manifest || !manifest.core) return null;
      if (!force && isCoreCached(manifest)) return { ok: manifest.core.urls.length, failed: 0, skipped: true };
      const sw = await getController();
      if (!sw) return null;
      await requestPersist();
      const res = await new Promise((resolve) => {
        listeners.set('core', (msg) => {
          if (msg.type === 'OFFLINE_DONE') resolve(msg);
        });
        sw.postMessage({ type: 'CACHE_CORE', urls: manifest.core.urls, force });
      });
      if (res && res.failed === 0) {
        const meta = readJson(OFFLINE_META_KEY, {});
        meta.coreVersion = manifest.version;
        writeJson(OFFLINE_META_KEY, meta);
      }
      return res;
    })().finally(() => {
      coreSyncPromise = null;
    });
    return coreSyncPromise;
  }

  let coursesSyncPromise = null;
  async function ensureCoursesUpdated() {
    if (!navigator.onLine || !('caches' in window)) return;
    if (coursesSyncPromise) return coursesSyncPromise;
    coursesSyncPromise = (async () => {
      const manifest = await loadManifest(true);
      if (!manifest || !manifest.courses) return;
      const st = await getCacheStatus();
      const downloadedIds = Object.keys(st.courses);
      if (!downloadedIds.length) return;
      const sw = await getController();
      if (!sw) return;

      const meta = readJson(OFFLINE_META_KEY, { courses: {} });
      meta.courses = meta.courses || {};

      for (const courseId of downloadedIds) {
        const course = manifest.courses[courseId];
        if (!course) continue;
        const cacheName = COURSE_PREFIX + courseId;
        const c = await caches.open(cacheName);
        const existingKeys = await c.keys();
        const existingPaths = new Set(existingKeys.map((r) => new URL(r.url).pathname));
        const hasMissing = course.urls.some((u) => !existingPaths.has(u));
        const outdated = meta.courses[courseId]?.version !== manifest.version;
        if (!outdated && !hasMissing) continue;

        const id = `sync-course:${courseId}`;
        const res = await new Promise((resolve) => {
          listeners.set(id, (msg) => {
            if (msg.type === 'OFFLINE_DONE') resolve(msg);
          });
          sw.postMessage({
            type: 'DOWNLOAD_URLS',
            id,
            cacheName,
            urls: course.urls,
            force: false,
            refreshHtml: true,
          });
        });

        if (res && res.failed === 0) {
          meta.courses[courseId] = { version: manifest.version, ts: Date.now(), bytes: course.bytes };
          writeJson(OFFLINE_META_KEY, meta);
        }
      }
    })().finally(() => {
      coursesSyncPromise = null;
    });
    return coursesSyncPromise;
  }

  async function downloadCourse(courseId, onProgress) {
    const manifest = await loadManifest();
    const course = manifest?.courses?.[courseId];
    if (!course) throw new Error('Curso no encontrado en el manifiesto offline');
    await ensureCoreCached();
    const meta = readJson(OFFLINE_META_KEY, { courses: {} });
    const res = await downloadUrls(`course:${courseId}`, COURSE_PREFIX + courseId, course.urls, onProgress, true);
    meta.courses = meta.courses || {};
    meta.courses[courseId] = { version: manifest.version, ts: Date.now(), bytes: course.bytes };
    writeJson(OFFLINE_META_KEY, meta);
    return res;
  }

  async function removeCourse(courseId) {
    const meta = readJson(OFFLINE_META_KEY, { courses: {} });
    if (meta.courses) delete meta.courses[courseId];
    writeJson(OFFLINE_META_KEY, meta);
    return deleteCache(`course:${courseId}`, COURSE_PREFIX + courseId);
  }

  async function downloadClass(courseId, classId, onProgress) {
    const manifest = await loadManifest();
    const course = manifest?.courses?.[courseId];
    const cl = course?.classes?.find((x) => x.id === classId);
    if (!cl) throw new Error('Clase no encontrada en el manifiesto offline');
    await ensureCoreCached();
    return downloadUrls(`class:${classId}`, CLASS_PREFIX + classId, cl.urls, onProgress, true);
  }

  async function removeClass(classId) {
    return deleteCache(`class:${classId}`, CLASS_PREFIX + classId);
  }

  // ── Enlazado automático con botones declarativos en páginas ──────
  async function bindCourseButton() {
    const btn = document.querySelector('[data-offline-course]');
    if (!btn) return;
    const courseId = btn.getAttribute('data-offline-course');
    const labelEl = btn.querySelector('[data-offline-label]');
    const manifest = await loadManifest();
    const course = manifest?.courses?.[courseId];
    if (!course) return;

    const refresh = async () => {
      const st = await getCacheStatus();
      const saved = !!st.courses[courseId];
      btn.setAttribute('data-saved', saved ? 'true' : 'false');
      if (labelEl) {
        labelEl.textContent = saved
          ? `Disponible sin conexión (${formatBytes(course.bytes)}) · Quitar`
          : `Descargar curso offline (${formatBytes(course.bytes)})`;
      }
    };
    await refresh();

    if (btn.dataset.bound) return;
    btn.dataset.bound = '1';
    btn.addEventListener('click', async () => {
      const st = await getCacheStatus();
      btn.disabled = true;
      try {
        if (st.courses[courseId]) {
          await removeCourse(courseId);
        } else {
          await downloadCourse(courseId, (msg) => {
            if (labelEl && msg.total) {
              const pct = Math.round((msg.done / msg.total) * 100);
              labelEl.textContent = `Descargando ${pct}% (${msg.done}/${msg.total})…`;
            }
          });
        }
      } finally {
        btn.disabled = false;
        await refresh();
      }
    });
  }

  async function bindClassButtons() {
    const btn = document.querySelector('[data-offline-class]');
    if (btn) {
      const courseId = btn.getAttribute('data-offline-course-id');
      const classId = btn.getAttribute('data-offline-class');
      const labelEl = btn.querySelector('[data-offline-label]');
      const manifest = await loadManifest();
      const cl = manifest?.courses?.[courseId]?.classes?.find((x) => x.id === classId);

      const refresh = async () => {
        const st = await getCacheStatus();
        const saved = !!st.courses[courseId] || !!st.classes[classId];
        btn.setAttribute('data-saved', saved ? 'true' : 'false');
        if (labelEl) {
          if (st.courses[courseId]) labelEl.textContent = 'Guardado (curso completo)';
          else if (st.classes[classId]) labelEl.textContent = `Guardada offline (${formatBytes(cl?.bytes || 0)}) · Quitar`;
          else labelEl.textContent = `Guardar clase offline (${formatBytes(cl?.bytes || 0)})`;
        }
      };
      await refresh();

      if (!btn.dataset.bound) {
        btn.dataset.bound = '1';
        btn.addEventListener('click', async () => {
          const st = await getCacheStatus();
          if (st.courses[courseId]) return; // ya cubierto por el curso completo
          btn.disabled = true;
          try {
            if (st.classes[classId]) {
              await removeClass(classId);
            } else {
              await downloadClass(courseId, classId, (msg) => {
                if (labelEl && msg.total) labelEl.textContent = `Guardando ${msg.done}/${msg.total}…`;
              });
            }
          } finally {
            btn.disabled = false;
            await refresh();
          }
        });
      }
    }

    // Registrar última clase visitada + sincronizar #progress-btn
    const pBtn = document.getElementById('progress-btn');
    if (pBtn) {
      const cid = pBtn.getAttribute('data-course');
      const clid = pBtn.getAttribute('data-class');
      const title = document.querySelector('h1')?.textContent?.trim() || clid;
      markVisited(cid, clid, title, location.pathname);

      const syncCheck = () => {
        const done = isCompleted(cid, clid);
        pBtn.setAttribute('aria-pressed', done ? 'true' : 'false');
        pBtn.classList.toggle('border-accent', done);
        pBtn.classList.toggle('bg-accent-soft', done);
        pBtn.classList.toggle('text-accent', done);
      };
      syncCheck();
      if (!pBtn.dataset.offlineBound) {
        pBtn.dataset.offlineBound = '1';
        pBtn.addEventListener('click', () => {
          toggleCompleted(cid, clid);
          syncCheck();
        });
      }
    }

    // Banner "Continuar donde quedaste" en página de curso
    const contBox = document.getElementById('course-continue-banner');
    if (contBox) {
      const cid = contBox.getAttribute('data-course');
      const prog = getProgress();
      const cProg = prog.courses?.[cid];
      if (cProg?.lastClass?.url) {
        const link = contBox.querySelector('a');
        const name = contBox.querySelector('[data-continue-title]');
        const countEl = contBox.querySelector('[data-completed-count]');
        if (link) link.href = cProg.lastClass.url;
        if (name) name.textContent = cProg.lastClass.title;
        if (countEl) countEl.textContent = String((cProg.completed || []).length);
        contBox.classList.remove('hidden');
      }
    }
  }

  function updateOnlineIndicators() {
    const offline = !navigator.onLine;
    document.querySelectorAll('[data-offline-pill]').forEach((el) => {
      el.classList.toggle('is-offline', offline);
      const txt = el.querySelector('[data-pill-text]');
      if (txt) txt.textContent = offline ? 'Sin conexión' : 'Offline listo';
    });
  }

  window.EcoudeaOffline = {
    loadManifest,
    formatBytes,
    getCacheStatus,
    downloadCourse,
    removeCourse,
    downloadClass,
    removeClass,
    ensureCoreCached,
    ensureCoursesUpdated,
    isCoreCached,
    getProgress,
    isCompleted,
    toggleCompleted,
  };

  const LEGACY_SLUG_MAP = {
    'estadistica-ii-presentacion-24-curso': 'estadistica-ii-presentacion',
    'estadistica-ii-clase-23': 'estadistica-ii-clase-01',
    'estadistica-ii-clase-22': 'estadistica-ii-clase-02',
    'estadistica-ii-clase-21': 'estadistica-ii-clase-03',
    'estadistica-ii-clase-20': 'estadistica-ii-clase-04',
    'estadistica-ii-practica-19': 'estadistica-ii-practica-01',
    'estadistica-ii-clase-18': 'estadistica-ii-clase-05',
    'estadistica-ii-clase-17': 'estadistica-ii-clase-06',
    'estadistica-ii-clase-16': 'estadistica-ii-clase-07',
    'estadistica-ii-clase-15': 'estadistica-ii-clase-08',
    'estadistica-ii-practica-14': 'estadistica-ii-practica-02',
    'estadistica-ii-clase-13': 'estadistica-ii-clase-09',
    'estadistica-ii-clase-12': 'estadistica-ii-clase-10',
    'estadistica-ii-clase-10': 'estadistica-ii-clase-12',
    'estadistica-ii-clase-09': 'estadistica-ii-clase-13',
    'estadistica-ii-clase-08': 'estadistica-ii-clase-14',
    'estadistica-ii-clase-07': 'estadistica-ii-clase-15',
    'estadistica-ii-clase-06': 'estadistica-ii-clase-16',
    'estadistica-ii-practica-05': 'estadistica-ii-practica-03',
    'estadistica-ii-clase-04': 'estadistica-ii-clase-17',
    'estadistica-ii-clase-03': 'estadistica-ii-clase-18',
    'estadistica-ii-clase-02': 'estadistica-ii-clase-19',
    'estadistica-ii-clase-01': 'estadistica-ii-clase-20',
  };

  function migrateLegacySlugs() {
    const flag = 'ecoudea-slugs-migrated-v1';
    try {
      if (localStorage.getItem(flag)) return;
      const mapId = (id) => LEGACY_SLUG_MAP[id] || id;
      const mapUrl = (u) => {
        if (!u) return u;
        for (const [oldS, newS] of Object.entries(LEGACY_SLUG_MAP)) {
          if (u.includes('/' + oldS)) return u.replace('/' + oldS, '/' + newS);
        }
        return u;
      };
      const prog = getProgress();
      let changed = false;
      if (prog.last?.courseId === 'estadistica-ii') {
        prog.last.classId = mapId(prog.last.classId);
        prog.last.url = mapUrl(prog.last.url);
        changed = true;
      }
      const c = prog.courses?.['estadistica-ii'];
      if (c) {
        if (Array.isArray(c.completed)) c.completed = [...new Set(c.completed.map(mapId))];
        if (c.lastClass) {
          c.lastClass.classId = mapId(c.lastClass.classId);
          c.lastClass.url = mapUrl(c.lastClass.url);
        }
        changed = true;
      }
      if (changed) writeJson(PROGRESS_KEY, prog);

      const legacyArr = readJson('ecoudea-progress-estadistica-ii', null);
      if (Array.isArray(legacyArr)) {
        writeJson('ecoudea-progress-estadistica-ii', [...new Set(legacyArr.map(mapId))]);
      }
      localStorage.setItem(flag, '1');
    } catch {}
  }

  function init() {
    migrateLegacySlugs();
    bindCourseButton();
    bindClassButtons();
    updateOnlineIndicators();
    if (navigator.onLine) {
      ensureCoreCached(false)
        .then(() => ensureCoursesUpdated())
        .catch(() => {});
    }
  }

  document.addEventListener('astro:page-load', init);
  window.addEventListener('online', () => {
    updateOnlineIndicators();
    ensureCoreCached(false)
      .then(() => ensureCoursesUpdated())
      .catch(() => {});
  });
  window.addEventListener('offline', updateOnlineIndicators);
  if (document.readyState !== 'loading') init();
})();
