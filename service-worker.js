// Pugh Scores service worker: network-first app shell, falls back to cache offline.
// Live score data comes from ESPN (other origin) and is never cached here.
const CACHE_NAME = 'pugh-scores-v2';
const APP_SHELL = ['./', './index.html', './manifest.webmanifest', './icon-180.png', './icon-192.png'];

self.addEventListener('install', (event) => {
  self.skipWaiting();
  event.waitUntil(caches.open(CACHE_NAME).then(cache => cache.addAll(APP_SHELL)));
});
self.addEventListener('activate', (event) => {
  event.waitUntil(Promise.all([
    clients.claim(),
    caches.keys().then(names => Promise.all(names.filter(n => n !== CACHE_NAME).map(n => caches.delete(n)))),
  ]));
});
self.addEventListener('fetch', (event) => {
  const url = new URL(event.request.url);
  if (url.origin !== self.location.origin || url.pathname.includes('/data/')) return;
  event.respondWith(
    fetch(event.request)
      .then(response => { const clone = response.clone(); caches.open(CACHE_NAME).then(c => c.put(event.request, clone)); return response; })
      .catch(() => caches.match(event.request).then(cached => cached || caches.match('./index.html')))
  );
});
