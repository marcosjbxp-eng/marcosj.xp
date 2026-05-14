/**
 * NovaTech — Service Worker
 * Cache de assets estáticos para performance
 */

const CACHE_NAME = 'novatech-v1';
const STATIC_CACHE = 'novatech-static-v1';
const DYNAMIC_CACHE = 'novatech-dynamic-v1';

// Assets para cachear imediatamente
const STATIC_ASSETS = [
    '/',
    '/static/css/design-system.css',
    '/static/css/components.css',
    '/static/css/pages/home.css',
    '/static/js/main.js',
    '/static/js/cache-manager.js',
    '/static/manifest.json',
];

// Fontes do Google para cache
const FONT_URLS = [
    'https://fonts.googleapis.com',
    'https://fonts.gstatic.com',
];

// ===== INSTALL: Cachear assets estáticos =====
self.addEventListener('install', (event) => {
    event.waitUntil(
        caches.open(STATIC_CACHE).then((cache) => {
            console.log('[SW] Cacheando assets estáticos...');
            return cache.addAll(STATIC_ASSETS).catch(err => {
                console.log('[SW] Alguns assets falharam ao cachear:', err);
            });
        })
    );
    self.skipWaiting();
});

// ===== ACTIVATE: Limpar caches antigos =====
self.addEventListener('activate', (event) => {
    event.waitUntil(
        caches.keys().then((cacheNames) => {
            return Promise.all(
                cacheNames
                    .filter((name) => name !== STATIC_CACHE && name !== DYNAMIC_CACHE)
                    .map((name) => {
                        console.log('[SW] Removendo cache antigo:', name);
                        return caches.delete(name);
                    })
            );
        })
    );
    self.clients.claim();
});

// ===== FETCH: Estratégias de cache =====
self.addEventListener('fetch', (event) => {
    const { request } = event;
    const url = new URL(request.url);

    // Ignorar requests não-GET
    if (request.method !== 'GET') return;

    // Ignorar admin e API
    if (url.pathname.startsWith('/admin') || url.pathname.startsWith('/api')) return;

    // ---- ESTRATÉGIA 1: Cache First para assets estáticos ----
    if (isStaticAsset(url)) {
        event.respondWith(cacheFirst(request, STATIC_CACHE));
        return;
    }

    // ---- ESTRATÉGIA 2: Cache First para fontes ----
    if (isFont(url)) {
        event.respondWith(cacheFirst(request, STATIC_CACHE));
        return;
    }

    // ---- ESTRATÉGIA 3: Network First para páginas HTML ----
    if (request.headers.get('accept')?.includes('text/html')) {
        event.respondWith(networkFirst(request, DYNAMIC_CACHE));
        return;
    }

    // ---- ESTRATÉGIA 4: Stale While Revalidate para imagens ----
    if (isImage(url)) {
        event.respondWith(staleWhileRevalidate(request, DYNAMIC_CACHE));
        return;
    }
});


// ========== ESTRATÉGIAS ==========

/**
 * Cache First: Prioriza cache, busca rede se não encontrar
 */
async function cacheFirst(request, cacheName) {
    const cached = await caches.match(request);
    if (cached) return cached;

    try {
        const response = await fetch(request);
        if (response.ok) {
            const cache = await caches.open(cacheName);
            cache.put(request, response.clone());
        }
        return response;
    } catch (err) {
        return new Response('Offline', { status: 503 });
    }
}

/**
 * Network First: Prioriza rede, usa cache como fallback
 */
async function networkFirst(request, cacheName) {
    try {
        const response = await fetch(request);
        if (response.ok) {
            const cache = await caches.open(cacheName);
            cache.put(request, response.clone());
        }
        return response;
    } catch (err) {
        const cached = await caches.match(request);
        return cached || new Response(offlinePage(), {
            headers: { 'Content-Type': 'text/html' }
        });
    }
}

/**
 * Stale While Revalidate: Serve cache e atualiza em background
 */
async function staleWhileRevalidate(request, cacheName) {
    const cache = await caches.open(cacheName);
    const cached = await cache.match(request);

    const fetchPromise = fetch(request).then((response) => {
        if (response.ok) {
            cache.put(request, response.clone());
        }
        return response;
    }).catch(() => cached);

    return cached || fetchPromise;
}


// ========== HELPERS ==========

function isStaticAsset(url) {
    return url.pathname.match(/\.(css|js|json)$/);
}

function isFont(url) {
    return FONT_URLS.some(f => url.href.includes(f)) ||
           url.pathname.match(/\.(woff2?|ttf|eot)$/);
}

function isImage(url) {
    return url.pathname.match(/\.(png|jpg|jpeg|gif|webp|svg|ico)$/);
}

function offlinePage() {
    return `
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>NovaTech — Offline</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body {
                font-family: 'Inter', sans-serif;
                background: #0A0A0F;
                color: #F0F0F5;
                display: flex;
                align-items: center;
                justify-content: center;
                min-height: 100vh;
                text-align: center;
                padding: 2rem;
            }
            h1 { font-size: 2rem; margin-bottom: 1rem; }
            p { color: #6B7280; margin-bottom: 2rem; }
            a {
                display: inline-block;
                padding: 12px 32px;
                background: linear-gradient(135deg, #6C5CE7, #A29BFE);
                color: white;
                border-radius: 10px;
                text-decoration: none;
                font-weight: 600;
            }
        </style>
    </head>
    <body>
        <div>
            <div style="font-size:4rem;margin-bottom:1rem;">📡</div>
            <h1>Você está offline</h1>
            <p>Parece que sua conexão caiu. Verifique sua internet e tente novamente.</p>
            <a href="/" onclick="window.location.reload()">Tentar Novamente</a>
        </div>
    </body>
    </html>
    `;
}
