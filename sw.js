/* Peptide Mixing Helper service worker.
   Bump CACHE_NAME when cached files change so clients pick up a fresh set. */
const CACHE_NAME = "peptide-helper-v4";
const PRECACHE_URLS = [
  "./",
  "./index.html",
  "./manifest.webmanifest",
  "./icons/icon-192.png",
  "./icons/icon-512.png",
  "./icons/icon-512-maskable.png",
  "./icons/apple-touch-icon.png"
];

self.addEventListener("install", function (event) {
  event.waitUntil(
    caches.open(CACHE_NAME).then(function (cache) {
      return cache.addAll(PRECACHE_URLS);
    }).then(function () {
      return self.skipWaiting();
    })
  );
});

self.addEventListener("activate", function (event) {
  event.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.filter(function (key) {
        return key !== CACHE_NAME;
      }).map(function (key) {
        return caches.delete(key);
      }));
    }).then(function () {
      return self.clients.claim();
    })
  );
});

function isHtmlRequest(request) {
  if (request.mode === "navigate") return true;
  var url = new URL(request.url);
  var path = url.pathname;
  return path.endsWith("/index.html") || path.endsWith("/") || /\/peptide-calculator\/?$/.test(path);
}

function networkFirst(request) {
  return caches.open(CACHE_NAME).then(function (cache) {
    return fetch(request).then(function (response) {
      if (response && response.ok) {
        cache.put(request, response.clone());
        if (request.mode === "navigate") {
          cache.put("./index.html", response.clone());
          cache.put("./", response.clone());
        }
      }
      return response;
    }).catch(function () {
      return cache.match(request).then(function (cached) {
        return cached || cache.match("./index.html") || cache.match("./");
      }).then(function (cached) {
        if (cached) return cached;
        return Promise.reject(new Error("offline and uncached"));
      });
    });
  });
}

function cacheFirst(request) {
  return caches.open(CACHE_NAME).then(function (cache) {
    return cache.match(request).then(function (cached) {
      if (cached) return cached;
      return fetch(request).then(function (response) {
        if (response && response.ok) cache.put(request, response.clone());
        return response;
      });
    });
  });
}

self.addEventListener("fetch", function (event) {
  if (event.request.method !== "GET") return;
  var url = new URL(event.request.url);
  if (url.origin !== self.location.origin) return;

  if (isHtmlRequest(event.request)) {
    event.respondWith(networkFirst(event.request));
    return;
  }

  event.respondWith(cacheFirst(event.request));
});
