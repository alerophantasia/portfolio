const CACHE_NAME = 'alex-fantasia-portfolio-v41';
const APP_SHELL = [
  '/',
  '/manifest.webmanifest',
  '/icon.svg',
  '/photos/New%20photographs/photo-010.jpeg',
  '/photos/New%20photographs/photo-015.jpeg',
  '/photos/New%20photographs/photo-026.jpeg',
  '/photos/New%20photographs/photo-031.jpeg',
  '/photos/New%20photographs/photo-032.jpeg',
  '/photos/New%20photographs/photo-034.jpeg',
  '/photos/New%20photographs/photo-036.jpeg',
  '/photos/New%20photographs/photo-038.jpeg',
  '/photos/New%20photographs/photo-039.jpeg',
  '/photos/New%20photographs/photo-046.jpeg',
  '/photos/New%20photographs/photo-060.jpeg',
  '/photos/New%20photographs/photo-066.jpeg',
  '/photos/New%20photographs/photo-068.jpeg',
  '/photos/New%20photographs/photo-074.jpeg',
  '/photos/New%20photographs/photo-075.jpeg',
  '/photos/New%20photographs/photo-082.jpeg'
];

self.addEventListener('install', event => {
  event.waitUntil(caches.open(CACHE_NAME).then(cache => cache.addAll(APP_SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(key => key !== CACHE_NAME).map(key => caches.delete(key)))).then(() => self.clients.claim()));
});

self.addEventListener('fetch', event => {
  if (event.request.method !== 'GET' || new URL(event.request.url).origin !== self.location.origin) return;
  if (event.request.mode === 'navigate') {
    event.respondWith(fetch(event.request).catch(() => caches.match('/')));
    return;
  }
  if (event.request.url.includes('/photos/')) {
    event.respondWith(caches.match(event.request).then(cached => cached || fetch(event.request).then(response => {
      if (response.ok) caches.open(CACHE_NAME).then(cache => cache.put(event.request, response.clone()));
      return response;
    })));
  }
});
