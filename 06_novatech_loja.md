# 🛒 NovaTech — Site de Vendas

> Última atualização: 2026-05-13
> Status: ✅ **Funcional — v1.0**

---

## O que é?

**NovaTech** é um site de vendas de celulares seminovos com design premium, inspirado nos melhores elementos visuais de 5 referências de design:

| Referência | DNA Absorvido |
|---|---|
| **Spline.design** | Gradientes holográficos, orbs animadas, hero imersivo |
| **Raycast.com** | Dark mode sofisticado, busca estilo command palette (Ctrl+K) |
| **Linear.app** | Grid lines de fundo, glow neon nas bordas, performance |
| **Epic.net** | Tipografia serifada display (Playfair Display) |
| **Bottega53.com** | Minimalismo de luxo, foco editorial nos produtos |

---

## Funcionalidades Implementadas

### 🏠 Página Inicial (Home)
- Hero section com orbs animadas e grid de fundo
- Floating cards com benefícios
- Barra de categorias horizontal
- Grid de produtos em destaque (8 itens)
- Banner "Venda seu Aparelho" com CTA
- Seção de mais vendidos
- Logos de marcas parceiras
- Benefícios (garantia, entrega, parcelamento, troca)

### 📦 Catálogo
- Sidebar de filtros (marca, condição, armazenamento, preço)
- Grid responsivo de produtos
- Ordenação (relevância, preço, mais vendidos, recentes)
- Estado vazio quando nenhum produto é encontrado

### 📱 Detalhe do Produto
- Galeria com thumbnails clicáveis
- Badges (desconto, mais vendido, novo)
- Preço com parcelas e opção Pix
- Especificações técnicas em grid
- Produtos relacionados

### 🔍 Busca
- Modal de busca estilo Raycast (Ctrl+K)
- Busca por nome, marca, descrição, categoria

### 🧭 Navegação
- Navbar com glassmorphism (fica translúcida ao scrollar)
- Menu mobile com hamburger animado
- Footer com links organizados e redes sociais

### ⚡ Performance & Cache
- **Service Worker** com 3 estratégias:
  - Cache First (CSS, JS, fontes) — TTL 30 dias
  - Network First (HTML) — fallback offline
  - Stale While Revalidate (imagens) — TTL 7 dias
- **Local Storage** para produtos visualizados
- **Session Storage** para filtros do catálogo
- Lazy loading de imagens
- Prefetch de links de produtos
- Preload de CSS e JS críticos
- Page offline customizada

---

## Dados de Exemplo

O banco vem populado com **14 celulares** de 5 marcas:

| Marca | Modelos |
|---|---|
| Apple | iPhone 15 Pro Max, 15 Pro, 14, 13 |
| Samsung | Galaxy S24 Ultra, S24+, S23, A54 5G |
| Motorola | Edge 40 Pro, Moto G84 5G, Moto G54 5G |
| Xiaomi | 14 Ultra, Redmi Note 13 Pro |
| Google | Pixel 8 Pro |

---

## Stack Técnica

- **Backend**: Django 6.0 + Django REST Framework
- **Frontend**: HTML5 + CSS3 + JavaScript vanilla
- **Banco**: SQLite (dev) → PostgreSQL (prod)
- **Fontes**: Google Fonts (Inter + Playfair Display)
- **Cache**: Service Worker + Local/Session Storage
- **PWA**: Manifest + Service Worker (instalável)

---

## Como Rodar

```bash
# 1. Instalar dependências
pip install -r requirements.txt

# 2. Rodar migrations
python manage.py migrate

# 3. Popular banco (se necessário)
set PYTHONIOENCODING=utf-8
python apps/loja/populate_data.py

# 4. Iniciar servidor
python manage.py runserver

# 5. Acessar: http://127.0.0.1:8000/
```

---

## Estrutura de Arquivos (Loja)

```
apps/loja/
├── models.py          # Categoria, Marca, Produto, BannerHero
├── views.py           # home, catalogo, produto_detalhe, busca
├── urls.py            # Rotas da loja
├── admin.py           # Admin customizado
├── populate_data.py   # Script de dados de exemplo
└── templatetags/
    └── loja_tags.py   # Filtros: moeda, parcela

templates/
├── base.html          # Template base com SEO, PWA, SW
├── components/
│   ├── navbar.html    # Navbar glassmorphism
│   ├── footer.html    # Footer premium
│   ├── card_produto.html  # Card de produto
│   └── search_modal.html  # Modal de busca
└── loja/
    ├── home.html      # Homepage
    ├── catalogo.html  # Catálogo com filtros
    └── produto_detalhe.html  # Detalhe do produto

static/
├── css/
│   ├── design-system.css  # Variáveis, reset, tipografia, animações
│   ├── components.css     # Todos os componentes
│   └── pages/home.css     # Estilos das páginas
├── js/
│   ├── main.js           # Animações, navbar, lazy loading
│   └── cache-manager.js  # Gerenciador de cache
├── sw.js                 # Service Worker
└── manifest.json         # PWA manifest
```

---

## Próximos Passos Possíveis

- [ ] Adicionar imagens reais dos produtos
- [ ] Sistema de carrinho de compras
- [ ] Checkout e pagamento
- [ ] Sistema de avaliações
- [ ] Painel do usuário
- [ ] Notificações push (PWA)
- [ ] Integração com API de fretes
- [ ] Dashboard admin customizado
