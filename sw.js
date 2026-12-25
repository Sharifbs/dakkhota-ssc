/* Dakkhota service worker
   - app files & chapter data: network-first (always newest when online, works offline from cache)
   - book page images & fonts: cache-first (fast, saved for offline reading)
   Bump VERSION whenever app.js / style.css / index.html change. */
const VERSION = 'dk-2026-12-24-364';
const DATA = Array.from({ length: 12 }, (_, i) => 'data/acc/ch' + String(i + 1).padStart(2, '0') + '.js').concat(['data/acc/mt.js', 'data/acc/mcq.js', 'data/acc/mcqb.js', 'data/hac1/ch01.js', 'data/hac1/ch02.js', 'data/hac1/ch03.js', 'data/hac1/ch04.js', 'data/hac1/ch05.js', 'data/hac1/ch06.js', 'data/hac1/ch07.js', 'data/hac1/ch08.js', 'data/hac1/ch09.js', 'data/hac1/ch10.js', 'data/hac1/ch11.js', 'data/hac1/ch12.js', 'data/hac1/ch13.js', 'data/hac1/ch14.js', 'data/hac1/ch15.js', 'data/hac2/ch01.js', 'data/hac2/ch02.js', 'data/hac2/ch03.js', 'data/hac2/ch04.js', 'data/hac2/ch05.js', 'data/hac2/ch06.js', 'data/hac2/ch07.js', 'data/hac2/ch08.js', 'data/hac2/ch09.js', 'data/hac2/ch10.js', 'data/hac2/ch11.js', 'data/hac2/ch12.js', 'data/hac2/ch13.js', 'data/hac2/ch14.js', 'data/hac2/ch15.js', 'data/ent/ch01.js', 'data/ent/ch02.js', 'data/ent/ch03.js', 'data/ent/ch04.js', 'data/ent/ch05.js', 'data/ent/ch06.js', 'data/ent/ch07.js', 'data/ent/ch08.js', 'data/ent/ch09.js', 'data/ent/ch10.js', 'data/ent/ch11.js', 'data/ent/ch12.js', 'data/ent/ch13.js', 'data/fin/ch01.js', 'data/fin/ch02.js', 'data/fin/ch03.js', 'data/fin/ch04.js', 'data/fin/ch05.js', 'data/fin/ch06.js', 'data/fin/ch07.js', 'data/fin/ch08.js', 'data/fin/ch09.js', 'data/fin/ch10.js', 'data/fin/ch11.js', 'data/fin/ch12.js', 'data/fin/ch13.js', 'data/eft/ch01.js', 'data/eft/ch02.js', 'data/eft/ch03.js', 'data/eft/ch04.js', 'data/eft/ch05.js', 'data/eft/ch06.js', 'data/eft/ch07.js', 'data/eft/ch08.js', 'data/eft/ch09.js', 'data/eft/ch10.js', 'data/eft/ch11.js', 'data/eft/ch12.js', 'data/eft/ch13.js', 'data/eft/ch14.js', 'data/eft/ch15.js', 'data/eft/ch16.js', 'data/egc/ch01.js', 'data/egc/ch02.js', 'data/egc/ch03.js', 'data/egc/ch04.js', 'data/egc/ch05.js', 'data/egc/ch06.js', 'data/egc/ch07.js', 'data/egc/ch08.js', 'data/egc/ch09.js', 'data/egc/ch10.js', 'data/egc/ch11.js', 'data/egc/ch12.js', 'data/egc/ch13.js', 'data/egc/ch14.js', 'data/egc/ch15.js', 'data/egc/ch16.js', 'data/egc/ch17.js', 'data/egc/ch18.js', 'data/egc/ch19.js', 'data/egc/ch20.js', 'data/egc/ch21.js', 'data/math/ch01.js', 'data/math/ch02.js', 'data/math/ch03.js', 'data/math/ch04.js', 'data/math/ch05.js', 'data/math/ch06.js', 'data/math/ch07.js', 'data/math/ch08.js', 'data/math/ch09.js', 'data/math/ch10.js', 'data/math/ch11.js', 'data/math/ch12.js', 'data/math/ch13.js', 'data/math/ch14.js', 'data/math/ch15.js', 'data/math/ch16.js', 'data/math/ch17.js', 'data/bsp/ch01.js', 'data/bsp/ch02.js', 'data/bsh/ch01.js', 'data/bsh/ch02.js', 'data/bsh/ch03.js', 'data/bsh/ch04.js', 'data/bsh/ch05.js', 'data/bsh/ch06.js', 'data/bsh/ch07.js', 'data/bsh/ch08.js', 'data/bsh/ch09.js', 'data/bsh/ch10.js', 'data/bsh/ch11.js', 'data/bsh/ch12.js', 'data/bsh/ch13.js', 'data/bsh/ch14.js', 'data/bsh/ch15.js', 'data/bsh/ch16.js', 'data/bsh/ch17.js', 'data/bsh/ch18.js', 'data/bsh/ch19.js', 'data/bsh/ch20.js', 'data/bsh/ch21.js', 'data/bsh/ch22.js', 'data/bsh/ch23.js', 'data/bsh/ch24.js', 'data/bsh/ch25.js', 'data/bsh/ch26.js', 'data/bsh/ch27.js', 'data/bsh/ch28.js', 'data/bsh/ch29.js', 'data/bsh/ch30.js', 'data/bsh/ch31.js', 'data/bsh/ch32.js', 'data/bsh/ch33.js', 'data/bsh/ch34.js', 'data/bsh/ch35.js', 'data/bsh/ch36.js', 'data/bsh/ch37.js', 'data/bsh/ch38.js', 'data/bsh/ch39.js', 'data/bsh/ch40.js', 'data/bsh/ch41.js', 'data/bsh/ch42.js', 'data/bsh/ch43.js', 'data/bsh/ch44.js', 'data/bsh/ch45.js', 'data/bsh/ch46.js', 'data/bsh/ch47.js', 'data/bsh/ch48.js', 'data/bsh/ch49.js', 'data/bsh/ch50.js', 'data/bsh/ch51.js', 'data/bsh/ch52.js', 'data/bsh/ch53.js', 'data/bgr/ch01.js', 'data/bgr/ch02.js', 'data/bgr/ch03.js', 'data/bgr/ch04.js', 'data/bgr/ch05.js', 'data/bgr/ch06.js', 'data/bgr/ch07.js', 'data/bgr/ch08.js', 'data/bgr/ch09.js', 'data/bgr/ch10.js', 'data/bgr/ch11.js', 'data/bgr/ch12.js', 'data/bgr/ch13.js', 'data/bgr/ch14.js', 'data/bgr/ch15.js', 'data/bgr/ch16.js', 'data/bgr/ch17.js', 'data/bgr/ch18.js', 'data/bgr/ch19.js', 'data/bgr/ch20.js', 'data/bgr/ch21.js', 'data/bgr/ch22.js', 'data/bgr/ch23.js', 'data/bgr/ch24.js', 'data/bgr/ch25.js', 'data/bgr/ch26.js', 'data/bgr/ch27.js', 'data/bgr/ch28.js', 'data/bgr/ch29.js', 'data/bgr/ch30.js', 'data/bgr/ch31.js', 'data/bgr/ch32.js', 'data/bgr/ch33.js', 'data/bgr/ch34.js', 'data/bgr/ch35.js', 'data/bgr/ch36.js', 'data/bgr/ch37.js', 'data/bgr/ch38.js', 'data/bgr/ch39.js', 'data/bgr/ch40.js', 'data/bgr/ch41.js', 'data/bgr/ch42.js', 'data/bgr/ch43.js', 'data/bgr/ch44.js', 'data/bgr/ch45.js', 'data/bgr/ch46.js', 'data/bgr/ch47.js', 'data/bgr/ch48.js', 'data/bgr/ch49.js', 'data/c6mat/ch01.js', 'data/c6mat/ch02.js', 'data/c6mat/ch03.js', 'data/c6mat/ch04.js', 'data/c6mat/ch05.js', 'data/c6mat/ch06.js', 'data/c6mat/ch07.js', 'data/c6mat/ch08.js', 'data/c6cha/ch01.js', 'data/c6bgr/ch01.js', 'data/c6bgr/ch02.js', 'data/c6bgr/ch03.js', 'data/c6bgr/ch04.js', 'data/c6bgr/ch05.js', 'data/c6bgr/ch06.js', 'data/c6bgr/ch07.js', 'data/c6bgr/ch08.js', 'data/c6bgr/ch09.js', 'data/c6bgr/ch10.js', 'data/c6bgr/ch11.js', 'data/c6bgr/ch12.js', 'data/c6bgr/ch13.js', 'data/c6bgr/ch14.js', 'data/c6anp/ch01.js', 'data/c6eng/ch01.js', 'data/c6eng/ch02.js', 'data/c6eng/ch03.js', 'data/c6eng/ch04.js', 'data/c6eng/ch05.js', 'data/c6eng/ch06.js', 'data/c6eng/ch07.js', 'data/c6eng/ch08.js', 'data/c6eng/ch09.js', 'data/c6eng/ch10.js', 'data/c6eng/ch11.js', 'data/c6eng/ch12.js', 'data/c6eng/ch13.js', 'data/c6eng/ch14.js', 'data/c6eng/ch15.js', 'data/c6eng/ch16.js', 'data/c6eng/ch17.js', 'data/c6eng/ch18.js', 'data/c6eng/ch19.js', 'data/c6eng/ch20.js', 'data/c6eng/ch21.js', 'data/c6eng/ch22.js', 'data/c6eng/ch23.js', 'data/c6eng/ch24.js', 'data/c6eng/ch25.js', 'data/c6eng/ch26.js', 'data/c6eng/ch27.js', 'data/c6eng/ch28.js', 'data/c6eng/ch29.js', 'data/c6eng/ch30.js', 'data/c6eng/ch31.js', 'data/c6eng/ch32.js', 'data/c6eng/ch33.js', 'data/c6egr/ch01.js', 'data/c6egr/ch02.js', 'data/c6egr/ch03.js', 'data/c6egr/ch04.js', 'data/c6egr/ch05.js', 'data/c6egr/ch06.js', 'data/c6egr/ch07.js', 'data/c6egr/ch08.js', 'data/c6egr/ch09.js', 'data/c6egr/ch10.js', 'data/c6sci/ch01.js', 'data/c6sci/ch02.js', 'data/c6sci/ch03.js', 'data/c6sci/ch04.js', 'data/c6sci/ch05.js', 'data/c6sci/ch06.js', 'data/c6sci/ch07.js', 'data/c6sci/ch08.js', 'data/c6sci/ch09.js', 'data/c6sci/ch10.js', 'data/c6sci/ch11.js', 'data/c6sci/ch12.js', 'data/c6sci/ch13.js', 'data/c6sci/ch14.js', 'data/c6ict/ch01.js', 'data/c6ict/ch02.js', 'data/c6ict/ch03.js', 'data/c6ict/ch04.js', 'data/c6ict/ch05.js', 'data/c6agr/ch01.js', 'data/c6agr/ch02.js', 'data/c6agr/ch03.js', 'data/c6agr/ch04.js', 'data/c6agr/ch05.js', 'data/c6agr/ch06.js', 'data/spk/ch01.js', 'data/spk/ch02.js', 'data/spk/ch03.js', 'data/spk/ch04.js', 'data/spk/ch05.js', 'data/spk/ch06.js', 'data/spk/ch07.js', 'data/spk/ch08.js', 'data/spk/ch09.js', 'data/spk/ch10.js', 'data/spk/ch11.js', 'data/spk/ch12.js', 'data/spk/ch13.js', 'data/spk/ch14.js', 'data/spk/ch15.js', 'data/spk/ch16.js', 'data/spk/ch17.js', 'data/spk/ch18.js', 'data/spk/ch19.js', 'data/spk/ch20.js', 'data/spk/ch21.js', 'data/spk/ch22.js', 'data/spk/ch23.js', 'data/spk/ch24.js', 'data/spk/ch25.js', 'data/spk/ch26.js', 'data/spk/ch27.js', 'data/spk/ch28.js', 'data/spk/ch29.js', 'data/spk/ch30.js', ]);
const SHELL = ['./', 'index.html', 'style.css', 'app.js', 'data/books.js', 'manifest.webmanifest',
  'img/brand/icon-192.png', 'img/brand/icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(SHELL).then(() =>
    // chapter text is small: save all chapters for offline reading (failures are ignored)
    Promise.all(DATA.map(u => c.add(u).catch(() => null))))).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k !== VERSION && k !== 'dk-media').map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

function networkFirst(req) {
  return fetch(req).then(res => {
    if (res && res.ok) { const copy = res.clone(); caches.open(VERSION).then(c => c.put(req, copy)); }
    return res;
  }).catch(() => caches.match(req, { ignoreSearch: true }).then(r => r || (req.mode === 'navigate' ? caches.match('index.html') : Response.error())));
}

function cacheFirst(req) {
  return caches.match(req).then(hit => hit || fetch(req).then(res => {
    if (res && (res.ok || res.type === 'opaque')) { const copy = res.clone(); caches.open('dk-media').then(c => c.put(req, copy)); }
    return res;
  }));
}

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.hostname.includes('fonts.g')) return e.respondWith(cacheFirst(req));
  if (url.origin !== location.origin) return;
  if (/\/img\//.test(url.pathname)) return e.respondWith(cacheFirst(req));
  e.respondWith(networkFirst(req));
});

self.addEventListener('message', e => { if (e.data === 'skipWaiting') self.skipWaiting(); });
