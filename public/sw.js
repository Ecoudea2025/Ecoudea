// v5: Soporte offline granular por curso y por clase + núcleo completo + ClientRouter + slash-agnostic
const CORE_CACHE = 'ecoudea-core-v5';
const PAGES_CACHE = 'ecoudea-pages-v5';
const COURSE_PREFIX = 'ecoudea-course-';
const CLASS_PREFIX = 'ecoudea-class-';

function base() {
  try {
    return new URL(self.registration.scope).pathname.replace(/\/$/, '');
  } catch (e) {
    return '';
  }
}

const PRECACHE = [
  '/',
  '/offline/',
  '/descargas/',
  '/offline-manifest.json',
  '/favicon.svg',
  '/manifest.webmanifest',
  '/assets/images/logo-ecoudea.svg',
  '/assets/images/icon-192.png',
  '/assets/js/animations.js',
  '/assets/js/enhance.js',
  '/assets/js/offline-manager.js',
].map((p) => base() + p);

self.addEventListener('install', (e) => {
  e.waitUntil(
    caches
      .open(CORE_CACHE)
      .then((c) => Promise.allSettled(PRECACHE.map((u) => c.add(u))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(
          keys
            .filter((k) => {
              if (k === CORE_CACHE || k === PAGES_CACHE) return false;
              if (k.startsWith(COURSE_PREFIX) || k.startsWith(CLASS_PREFIX)) return false;
              return true;
            })
            .map((k) => caches.delete(k))
        )
      )
      .then(() => self.clients.claim())
  );
});

const MAX_PAGES = 100;
async function trimCache(cache, max) {
  const keys = await cache.keys();
  if (keys.length <= max) return;
  const del = keys.length - max;
  for (let i = 0; i < del; i++) await cache.delete(keys[i]);
}

async function matchUrlVariants(cache, req) {
  const direct = await cache.match(req, { ignoreSearch: true });
  if (direct) return direct;
  let url;
  try {
    url = new URL(typeof req === 'string' ? req : req.url);
  } catch (e) {
    return null;
  }
  const p = url.pathname;
  if (!/\.[a-zA-Z0-9]+$/.test(p)) {
    const altPath = p.endsWith('/') ? (p.slice(0, -1) || '/') : p + '/';
    const altHit = await cache.match(url.origin + altPath, { ignoreSearch: true });
    if (altHit) return altHit;
  }
  return null;
}

async function findInDownloadedCaches(req) {
  const keys = await caches.keys();
  const dlKeys = keys.filter((k) => k.startsWith(COURSE_PREFIX) || k.startsWith(CLASS_PREFIX));
  for (const k of dlKeys) {
    const cache = await caches.open(k);
    const hit = await matchUrlVariants(cache, req);
    if (hit) return hit;
  }
  return null;
}

async function broadcast(msg, source) {
  if (source && typeof source.postMessage === 'function') {
    source.postMessage(msg);
  }
  const clients = await self.clients.matchAll({ includeUncontrolled: true });
  for (const c of clients) {
    if (!source || c.id !== source.id) c.postMessage(msg);
  }
}

async function cacheUrlsInBatches({ cacheName, urls, id, force, refreshHtml }, source) {
  const cache = await caches.open(cacheName);
  const total = urls.length;
  let done = 0;
  let ok = 0;
  let failed = 0;
  const BATCH = 5;

  for (let i = 0; i < urls.length; i += BATCH) {
    const slice = urls.slice(i, i + BATCH);
    await Promise.all(
      slice.map(async (u) => {
        try {
          const isHtml = u.endsWith('/') || u.endsWith('.html');
          const isMutable = isHtml || u.indexOf('/assets/js/') !== -1 || u.endsWith('.json');
          if (!force && !(refreshHtml && isMutable)) {
            const existing = await cache.match(u);
            if (existing) {
              ok++;
              done++;
              return;
            }
          }
          const res = await fetch(u, { credentials: 'same-origin' });
          if (res && res.ok) {
            await cache.put(u, res);
            ok++;
          } else {
            failed++;
          }
        } catch (err) {
          failed++;
        }
        done++;
      })
    );
    await broadcast({ type: 'OFFLINE_PROGRESS', id, cacheName, done, total, ok, failed }, source);
  }

  await broadcast({ type: 'OFFLINE_DONE', id, cacheName, done, total, ok, failed }, source);
}

self.addEventListener('message', (e) => {
  const data = e.data || {};
  if (data.type === 'DOWNLOAD_URLS' && Array.isArray(data.urls) && data.cacheName) {
    e.waitUntil(
      cacheUrlsInBatches(
        {
          cacheName: data.cacheName,
          urls: data.urls,
          id: data.id || data.cacheName,
          force: !!data.force,
          refreshHtml: !!data.refreshHtml,
        },
        e.source
      )
    );
  } else if (data.type === 'CACHE_CORE' && Array.isArray(data.urls)) {
    e.waitUntil(
      cacheUrlsInBatches(
        { cacheName: CORE_CACHE, urls: data.urls, id: 'core', force: !!data.force, refreshHtml: true },
        e.source
      )
    );
  } else if (data.type === 'DELETE_CACHE' && data.cacheName) {
    e.waitUntil(
      caches.delete(data.cacheName).then(() => broadcast({ type: 'OFFLINE_DELETED', id: data.id, cacheName: data.cacheName }, e.source))
    );
  } else if (data.type === 'GET_OFFLINE_STATE') {
    e.waitUntil(
      (async () => {
        const keys = await caches.keys();
        const result = {};
        for (const k of keys) {
          if (k.startsWith(COURSE_PREFIX) || k.startsWith(CLASS_PREFIX)) {
            const c = await caches.open(k);
            const entries = await c.keys();
            result[k] = entries.length;
          }
        }
        if (e.source) e.source.postMessage({ type: 'OFFLINE_STATE', caches: result });
      })()
    );
  }
});

self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  let url;
  try {
    url = new URL(req.url);
  } catch (err) {
    return;
  }
  if (url.origin !== location.origin) return;

  const path = url.pathname;
  const b = base();

  // 1. Navegaciones y peticiones de página (incluye Astro ClientRouter fetch)
  const accept = req.headers.get('accept') || '';
  const isAssetPath =
    path.indexOf('/_astro/') !== -1 ||
    path.indexOf('/pagefind/') !== -1 ||
    path.endsWith('/offline-manifest.json') ||
    path.indexOf('/assets/') !== -1;
  const isPageReq =
    req.mode === 'navigate' ||
    req.destination === 'document' ||
    (!isAssetPath && (accept.indexOf('text/html') !== -1 || !/\.[a-zA-Z0-9]+$/.test(path)));

  if (isPageReq) {
    e.respondWith(
      (async () => {
        // Si la página fue descargada explícitamente para offline, sirve cache-first instantáneo
        const dlHit = await findInDownloadedCaches(req);
        if (dlHit) return dlHit;

        const pagesCache = await caches.open(PAGES_CACHE);
        try {
          const res = await Promise.race([
            fetch(req),
            new Promise((_, rej) => setTimeout(() => rej(new Error('timeout')), 2500)),
          ]);
          if (res && res.ok) {
            await pagesCache.put(req, res.clone());
            trimCache(pagesCache, MAX_PAGES);
          }
          return res;
        } catch (err) {
          const cachedPage = await matchUrlVariants(pagesCache, req);
          if (cachedPage) return cachedPage;
          const core = await caches.open(CORE_CACHE);
          const coreHit = await matchUrlVariants(core, req);
          if (coreHit) return coreHit;
          const offline = await core.match(b + '/offline/');
          if (offline) return offline;
          return fetch(b + '/offline/');
        }
      })()
    );
    return;
  }

  // 2. Recursos descargados explícitamente (cache-first)
  // 3. /_astro/* (inmutables con hash -> cache-first en CORE_CACHE)
  if (path.indexOf('/_astro/') !== -1) {
    e.respondWith(
      (async () => {
        const dlHit = await findInDownloadedCaches(req);
        if (dlHit) return dlHit;
        const core = await caches.open(CORE_CACHE);
        const cached = await core.match(req);
        if (cached) return cached;
        const res = await fetch(req);
        if (res && res.ok) core.put(req, res.clone());
        return res;
      })()
    );
    return;
  }

  // 4. offline-manifest.json -> network-first (detecta clases nuevas al instante)
  if (path.endsWith('/offline-manifest.json')) {
    e.respondWith(
      (async () => {
        const core = await caches.open(CORE_CACHE);
        try {
          const res = await Promise.race([
            fetch(req, { cache: 'no-cache' }),
            new Promise((_, rej) => setTimeout(() => rej(new Error('timeout')), 2000)),
          ]);
          if (res && res.ok) {
            core.put(req, res.clone());
            return res;
          }
        } catch (err) {}
        const cached = await core.match(req);
        return cached || fetch(req);
      })()
    );
    return;
  }

  // 5. /assets/js/* -> network-first (1.5s timeout) para evitar modelos/scripts obsoletos en móvil
  if (path.indexOf('/assets/js/') !== -1) {
    e.respondWith(
      (async () => {
        const core = await caches.open(CORE_CACHE);
        try {
          const res = await Promise.race([
            fetch(req),
            new Promise((_, rej) => setTimeout(() => rej(new Error('timeout')), 1500)),
          ]);
          if (res && res.ok) {
            core.put(req, res.clone());
            return res;
          }
        } catch (err) {}
        const coreCached = await core.match(req);
        if (coreCached) return coreCached;
        const dlHit = await findInDownloadedCaches(req);
        return dlHit || fetch(req);
      })()
    );
    return;
  }

  // 6. pagefind/*, resto de assets/* -> stale-while-revalidate
  if (
    path.indexOf('/pagefind/') !== -1 ||
    path.indexOf('/assets/') !== -1
  ) {
    e.respondWith(
      (async () => {
        const dlHit = await findInDownloadedCaches(req);
        if (dlHit) return dlHit;
        const core = await caches.open(CORE_CACHE);
        const cached = await core.match(req);
        const net = fetch(req)
          .then((res) => {
            if (res && res.ok) core.put(req, res.clone());
            return res;
          })
          .catch(() => cached);
        return cached || net;
      })()
    );
  }
});
