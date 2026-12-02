/* Service worker for "Math for ML".
   - Pages (the home page and each module): network first, so you always get the latest version when online;
     the saved copy when offline. Each page is cached under its own address.
   - Icons, manifest, banners: cache first.
   - Pyodide (the in-browser Python, a pinned and never-changing version on jsDelivr): cached the first time
     you run code, so coding problems also work offline afterwards.
   Bump VERSION whenever the list of core files changes. */
const VERSION = 'mfml-core-v2';
const PY_CACHE = 'la-pyodide-v0.26.4';
const PY_PREFIX = 'https://cdn.jsdelivr.net/pyodide/v0.26.4/';
const PAGES = ['./', 'linear-algebra/'];
const CORE = PAGES.concat([
  'manifest.webmanifest',
  'icons/icon-192.png',
  'icons/icon-512.png',
  'icons/maskable-192.png',
  'icons/maskable-512.png',
  'icons/apple-touch-icon.png'
]);

self.addEventListener('install', (event) => {
  event.waitUntil(caches.open(VERSION).then((c) => c.addAll(CORE)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== VERSION && k !== PY_CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

/* "/linear-algebra", "/linear-algebra/" and "/linear-algebra/index.html" are the same page */
function pageKey(url) {
  let p = url.pathname.replace(/index\.html$/, '');
  if (!p.endsWith('/')) p += '/';
  return url.origin + p;
}

function isPage(req, url) {
  return req.mode === 'navigate' ||
    (url.origin === self.location.origin && (/\/$/.test(url.pathname) || /\.html$/.test(url.pathname)));
}

async function networkFirstPage(req, url) {
  const cache = await caches.open(VERSION);
  const key = pageKey(url);
  try {
    const res = await fetch(req);
    if (res && res.ok && !res.redirected) cache.put(key, res.clone());
    return res;
  } catch (err) {
    return (await cache.match(key)) || (await cache.match(new URL('./', self.location).href)) || Response.error();
  }
}

async function cacheFirst(req, cacheName) {
  const cache = await caches.open(cacheName);
  const hit = await cache.match(req);
  if (hit) return hit;
  const res = await fetch(req);
  if (res && (res.ok || res.type === 'opaque')) cache.put(req, res.clone());
  return res;
}

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (isPage(req, url)) { event.respondWith(networkFirstPage(req, url)); return; }
  if (url.origin === self.location.origin) { event.respondWith(cacheFirst(req, VERSION)); return; }
  if (url.href.startsWith(PY_PREFIX)) { event.respondWith(cacheFirst(req, PY_CACHE)); return; }
});
