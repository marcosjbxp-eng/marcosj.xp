/**
 * NovaTech — Cache Manager
 * Gerencia cache local para performance otimizada
 */

(function() {
    'use strict';

    const CACHE_PREFIX = 'novatech_';
    const CACHE_VERSION = 'v1';

    const CacheManager = {

        /**
         * Salva dados no Local Storage com expiração
         */
        set(key, data, ttlMinutes = 60) {
            try {
                const item = {
                    data: data,
                    expiry: Date.now() + (ttlMinutes * 60 * 1000),
                    version: CACHE_VERSION
                };
                localStorage.setItem(CACHE_PREFIX + key, JSON.stringify(item));
            } catch (e) {
                // Storage cheio, limpar itens expirados
                this.cleanup();
            }
        },

        /**
         * Recupera dados do Local Storage (retorna null se expirado)
         */
        get(key) {
            try {
                const item = JSON.parse(localStorage.getItem(CACHE_PREFIX + key));
                if (!item) return null;

                // Verificar versão e expiração
                if (item.version !== CACHE_VERSION || Date.now() > item.expiry) {
                    localStorage.removeItem(CACHE_PREFIX + key);
                    return null;
                }

                return item.data;
            } catch (e) {
                return null;
            }
        },

        /**
         * Salva dados na Session Storage (dura até fechar o navegador)
         */
        setSession(key, data) {
            try {
                sessionStorage.setItem(CACHE_PREFIX + key, JSON.stringify(data));
            } catch (e) {
                // Ignorar erros silenciosamente
            }
        },

        /**
         * Recupera dados da Session Storage
         */
        getSession(key) {
            try {
                return JSON.parse(sessionStorage.getItem(CACHE_PREFIX + key));
            } catch (e) {
                return null;
            }
        },

        /**
         * Registra produto visualizado (para "Vistos Recentemente")
         */
        addViewedProduct(product) {
            let viewed = this.get('viewed_products') || [];

            // Remover duplicata
            viewed = viewed.filter(p => p.id !== product.id);

            // Adicionar no início
            viewed.unshift(product);

            // Manter no máximo 20
            viewed = viewed.slice(0, 20);

            this.set('viewed_products', viewed, 43200); // 30 dias
        },

        /**
         * Retorna produtos visualizados recentemente
         */
        getViewedProducts() {
            return this.get('viewed_products') || [];
        },

        /**
         * Salva filtros do catálogo na sessão
         */
        saveFilters(filters) {
            this.setSession('catalog_filters', filters);
        },

        /**
         * Recupera filtros salvos do catálogo
         */
        getFilters() {
            return this.getSession('catalog_filters') || {};
        },

        /**
         * Limpa itens expirados do Local Storage
         */
        cleanup() {
            const keys = Object.keys(localStorage);
            keys.forEach(key => {
                if (key.startsWith(CACHE_PREFIX)) {
                    try {
                        const item = JSON.parse(localStorage.getItem(key));
                        if (item && (item.version !== CACHE_VERSION || Date.now() > item.expiry)) {
                            localStorage.removeItem(key);
                        }
                    } catch (e) {
                        localStorage.removeItem(key);
                    }
                }
            });
        },

        /**
         * Limpa todo o cache da NovaTech
         */
        clearAll() {
            const keys = Object.keys(localStorage);
            keys.forEach(key => {
                if (key.startsWith(CACHE_PREFIX)) {
                    localStorage.removeItem(key);
                }
            });

            const sessionKeys = Object.keys(sessionStorage);
            sessionKeys.forEach(key => {
                if (key.startsWith(CACHE_PREFIX)) {
                    sessionStorage.removeItem(key);
                }
            });
        }
    };

    // Expor globalmente
    window.NovaTechCache = CacheManager;

    // Limpar cache expirado a cada carregamento
    CacheManager.cleanup();

})();
