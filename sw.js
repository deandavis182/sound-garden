// Sound Garden service worker: lets the app open and play with no internet after one visit (ROADMAP #13, design rule 8).
//
// New versions ship often, so a tablet must never get stuck on an old one:
// - The page (index.html) is fetched from the network first, every time, and the saved copy is used only when the
//   network fails or is very slow. So the next visit after a release always gets the new page.
// - Sounds, icons, the manifest and the font are served from the saved copy and refreshed in the background,
//   so a replaced sound file arrives on the visit after next without anyone changing this file.
// - Every saved file lives in one cache named after VERSION. Bump VERSION when you change this file in a way that
//   should drop everything saved (an old cache is deleted once the new worker takes over; sounds are carried over
//   first so a tablet that goes offline right after an update still has them).
//
// The Phonicademy sound files are saved only inside this app's own cache, to play inside the app. Nothing here
// offers them for download or shares them on their own (their licence forbids that).
//
// Saved progress is not touched: it lives in localStorage (soundgarden.v1) and IndexedDB (soundgarden), not here.

const VERSION = 'sg-2026-12-18-learn-about-books-level8';
const CORE = ['./', 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png'];
const FONT_HOSTS = ['fonts.googleapis.com', 'fonts.gstatic.com'];
const PAGE_WAIT = 4000; // ms to wait for the network before showing the saved page (only when a saved page exists)

const scopeURL = new URL(self.registration.scope);
const PAGE = new URL('./', scopeURL).href;
const isPage = url => url.origin === scopeURL.origin && (url.pathname === scopeURL.pathname || url.pathname === scopeURL.pathname + 'index.html');
const isAsset = url => url.origin === scopeURL.origin && /^(sounds\/[\w-]+\.mp3|icons\/[\w-]+\.png|manifest\.webmanifest)$/.test(url.pathname.slice(scopeURL.pathname.length));

self.addEventListener('install', e => {
  self.skipWaiting();
  e.waitUntil((async () => {
    const c = await caches.open(VERSION);
    await c.addAll(CORE.map(u => new Request(u, {cache: 'reload'})));
    // carry sounds and the font over from an older version so an update never leaves the tablet without them
    for (const name of await caches.keys()) {
      if (name === VERSION || !name.startsWith('sg-')) continue;
      const old = await caches.open(name);
      for (const req of await old.keys()) {
        const u = new URL(req.url);
        if (isPage(u) || (await c.match(req))) continue;
        const r = await old.match(req);
        if (r) await c.put(req, r);
      }
    }
  })());
});

self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    for (const name of await caches.keys()) if (name.startsWith('sg-') && name !== VERSION) await caches.delete(name);
    await self.clients.claim();
  })());
});

// The page sends the list of sound files it uses (it knows which sounds exist), so this file never needs its own copy.
// It also sends the font files it loaded, so the first visit is enough to work offline.
self.addEventListener('message', e => {
  const d = e.data || {};
  if (d.type !== 'save-sounds' || !Array.isArray(d.urls)) return;
  e.waitUntil((async () => {
    const c = await caches.open(VERSION);
    let ok = 0;
    await Promise.all(d.urls.map(async u => {
      const url = new URL(u, scopeURL);
      if (!isAsset(url)) return;
      if (await c.match(url.href)) { ok++; return; }
      try { const r = await fetch(url.href); if (r.ok) { await c.put(url.href, r); ok++; } } catch (_) {}
    }));
    // the font files this browser picked (the page lists them); without them the app still works in a fallback font
    if (Array.isArray(d.fonts)) await Promise.all(d.fonts.map(async u => {
      try {
        const url = new URL(u);
        if (!FONT_HOSTS.includes(url.hostname) || (await c.match(url.href))) return;
        const r = await fetch(url.href, {mode: 'cors', credentials: 'omit'});
        if (r.ok) await c.put(url.href, r);
      } catch (_) {}
    }));
    const port = e.ports && e.ports[0];
    const msg = {type: 'sounds-saved', ok, of: d.urls.length};
    if (port) port.postMessage(msg); else if (e.source) e.source.postMessage(msg);
  })());
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (req.mode === 'navigate' && isPage(url)) { e.respondWith(page(e)); return; }
  if (isAsset(url) && !req.headers.has('range')) { e.respondWith(saved(e, req)); return; }
  if (FONT_HOSTS.includes(url.hostname)) { e.respondWith(saved(e, req)); return; }
  // anything else (tools pages, feedback links) goes straight to the network as usual
});

// Network first for the page, with the saved copy as the fallback.
async function page(e) {
  const c = await caches.open(VERSION);
  let putP = null;
  const net = (async () => {
    // no-cache: always ask the server whether the page changed (GitHub Pages lets browsers reuse it for 10 minutes otherwise)
    const r = await fetch(PAGE, {cache: 'no-cache', credentials: 'same-origin'});
    if (!r.ok) throw new Error('page ' + r.status);
    const copy = r.redirected ? new Response(await r.clone().blob(), {status: r.status, statusText: r.statusText, headers: r.headers}) : r;
    putP = c.put(PAGE, copy.clone());
    return copy;
  })();
  // keep the worker alive until the fresh page is saved, even when the saved copy was shown first
  e.waitUntil(net.then(() => putP, () => {}).catch(() => {}));
  const have = await c.match(PAGE);
  if (!have) return net;
  return Promise.race([net, new Promise(res => setTimeout(() => res(null), PAGE_WAIT))])
    .then(r => r || have, () => have);
}

// Saved copy first, refreshed in the background (so a replaced file arrives on a later visit).
async function saved(e, req) {
  const c = await caches.open(VERSION);
  const have = await c.match(req);
  const net = fetch(req).then(r => {
    if (r && (r.ok || r.type === 'opaque')) e.waitUntil(c.put(req, r.clone()));
    return r;
  });
  if (have) { e.waitUntil(net.catch(() => {})); return have; }
  return net;
}
