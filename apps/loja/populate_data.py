"""
Script para popular o banco com dados de exemplo.
Execute: python manage.py shell < apps/loja/populate_data.py
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
django.setup()

from apps.loja.models import Categoria, Marca, Produto, BannerHero

print("🔄 Populando banco de dados...")

# ===== CATEGORIAS =====
categorias_data = [
    {'nome': 'Smartphones', 'icone': 'smartphone', 'ordem': 1},
    {'nome': 'Tablets', 'icone': 'tablet', 'ordem': 2},
    {'nome': 'Notebooks', 'icone': 'laptop', 'ordem': 3},
    {'nome': 'Smartwatches', 'icone': 'watch', 'ordem': 4},
    {'nome': 'Fones de Ouvido', 'icone': 'headphone', 'ordem': 5},
    {'nome': 'Acessórios', 'icone': 'accessory', 'ordem': 6},
]

for data in categorias_data:
    cat, created = Categoria.objects.get_or_create(nome=data['nome'], defaults=data)
    if created:
        print(f"  ✅ Categoria: {cat.nome}")

# ===== MARCAS =====
marcas_data = ['Apple', 'Samsung', 'Motorola', 'Xiaomi', 'Google']

for nome in marcas_data:
    marca, created = Marca.objects.get_or_create(nome=nome)
    if created:
        print(f"  ✅ Marca: {marca.nome}")

# ===== PRODUTOS =====
cat_smart = Categoria.objects.get(nome='Smartphones')
apple = Marca.objects.get(nome='Apple')
samsung = Marca.objects.get(nome='Samsung')
motorola = Marca.objects.get(nome='Motorola')
xiaomi = Marca.objects.get(nome='Xiaomi')
google = Marca.objects.get(nome='Google')

produtos_data = [
    # --- Apple ---
    {
        'nome': 'iPhone 15 Pro Max',
        'descricao_curta': 'O mais avançado iPhone com chip A17 Pro e câmera de 48MP',
        'descricao': 'O iPhone 15 Pro Max representa o ápice da inovação da Apple. Com o poderoso chip A17 Pro, display Super Retina XDR de 6.7 polegadas e sistema de câmera Pro de 48MP, oferece uma experiência incomparável. Corpo em titânio, Dynamic Island e botão de Ação.',
        'categoria': cat_smart, 'marca': apple,
        'preco_original': 9499.00, 'preco_venda': 5999.00,
        'condicao': 'excelente', 'armazenamento': '256',
        'cor': 'Titânio Natural', 'tela': '6.7 polegadas',
        'processador': 'A17 Pro', 'ram': '8 GB',
        'camera': '48MP + 12MP + 12MP', 'bateria': '4441 mAh',
        'destaque': True, 'mais_vendido': True,
    },
    {
        'nome': 'iPhone 15 Pro',
        'descricao_curta': 'Chip A17 Pro, câmera de 48MP e corpo em titânio',
        'descricao': 'Design premium em titânio com chip A17 Pro. Câmera principal de 48MP, display Super Retina XDR de 6.1" e Dynamic Island.',
        'categoria': cat_smart, 'marca': apple,
        'preco_original': 8499.00, 'preco_venda': 4999.00,
        'condicao': 'excelente', 'armazenamento': '128',
        'cor': 'Titânio Preto', 'tela': '6.1 polegadas',
        'processador': 'A17 Pro', 'ram': '8 GB',
        'camera': '48MP + 12MP + 12MP', 'bateria': '3274 mAh',
        'destaque': True, 'mais_vendido': True,
    },
    {
        'nome': 'iPhone 14',
        'descricao_curta': 'Chip A15 Bionic, câmera de 12MP e design clássico',
        'descricao': 'iPhone 14 com chip A15 Bionic, câmera dupla de 12MP e display Super Retina XDR de 6.1 polegadas. Detecção de acidentes e SOS por satélite.',
        'categoria': cat_smart, 'marca': apple,
        'preco_original': 6499.00, 'preco_venda': 3499.00,
        'condicao': 'muito_bom', 'armazenamento': '128',
        'cor': 'Azul', 'tela': '6.1 polegadas',
        'processador': 'A15 Bionic', 'ram': '6 GB',
        'camera': '12MP + 12MP', 'bateria': '3279 mAh',
        'destaque': True,
    },
    {
        'nome': 'iPhone 13',
        'descricao_curta': 'Chip A15 Bionic, câmera diagonal e bateria durável',
        'descricao': 'iPhone 13 com A15 Bionic, sistema de câmera dupla diagonal, modo Cinema em vídeo e até 19h de reprodução de vídeo.',
        'categoria': cat_smart, 'marca': apple,
        'preco_original': 4999.00, 'preco_venda': 2399.00,
        'condicao': 'muito_bom', 'armazenamento': '128',
        'cor': 'Meia-noite', 'tela': '6.1 polegadas',
        'processador': 'A15 Bionic', 'ram': '4 GB',
        'camera': '12MP + 12MP', 'bateria': '3240 mAh',
        'mais_vendido': True,
    },
    # --- Samsung ---
    {
        'nome': 'Galaxy S24 Ultra',
        'descricao_curta': 'Galaxy AI, câmera de 200MP e S Pen integrada',
        'descricao': 'Galaxy S24 Ultra com inteligência artificial Galaxy AI, câmera de 200MP, display Dynamic AMOLED 2X de 6.8" QHD+ e S Pen integrada. Corpo em titânio.',
        'categoria': cat_smart, 'marca': samsung,
        'preco_original': 9999.00, 'preco_venda': 5499.00,
        'condicao': 'excelente', 'armazenamento': '256',
        'cor': 'Titânio Preto', 'tela': '6.8 polegadas',
        'processador': 'Snapdragon 8 Gen 3', 'ram': '12 GB',
        'camera': '200MP + 50MP + 12MP + 10MP', 'bateria': '5000 mAh',
        'destaque': True, 'mais_vendido': True,
    },
    {
        'nome': 'Galaxy S24+',
        'descricao_curta': 'Galaxy AI, câmera de 50MP e tela FHD+ de 6.7"',
        'descricao': 'Samsung Galaxy S24+ com Galaxy AI integrada, câmera de 50MP, display Dynamic AMOLED 2X de 6.7" e bateria de 4900 mAh.',
        'categoria': cat_smart, 'marca': samsung,
        'preco_original': 7499.00, 'preco_venda': 4299.00,
        'condicao': 'excelente', 'armazenamento': '256',
        'cor': 'Violeta', 'tela': '6.7 polegadas',
        'processador': 'Exynos 2400', 'ram': '12 GB',
        'camera': '50MP + 12MP + 10MP', 'bateria': '4900 mAh',
        'destaque': True,
    },
    {
        'nome': 'Galaxy S23',
        'descricao_curta': 'Snapdragon 8 Gen 2, câmera de 50MP',
        'descricao': 'Galaxy S23 com Snapdragon 8 Gen 2, display Dynamic AMOLED 2X de 6.1", câmera tripla de 50MP e bateria de 3900 mAh.',
        'categoria': cat_smart, 'marca': samsung,
        'preco_original': 5499.00, 'preco_venda': 2899.00,
        'condicao': 'muito_bom', 'armazenamento': '128',
        'cor': 'Preto', 'tela': '6.1 polegadas',
        'processador': 'Snapdragon 8 Gen 2', 'ram': '8 GB',
        'camera': '50MP + 12MP + 10MP', 'bateria': '3900 mAh',
        'mais_vendido': True,
    },
    {
        'nome': 'Galaxy A54 5G',
        'descricao_curta': 'Super AMOLED, câmera de 50MP e 5G acessível',
        'descricao': 'Galaxy A54 5G com display Super AMOLED de 6.4", câmera OIS de 50MP, resistência IP67 e bateria de 5000 mAh.',
        'categoria': cat_smart, 'marca': samsung,
        'preco_original': 3299.00, 'preco_venda': 1799.00,
        'condicao': 'bom', 'armazenamento': '128',
        'cor': 'Verde', 'tela': '6.4 polegadas',
        'processador': 'Exynos 1380', 'ram': '8 GB',
        'camera': '50MP + 12MP + 5MP', 'bateria': '5000 mAh',
    },
    # --- Motorola ---
    {
        'nome': 'Edge 40 Pro',
        'descricao_curta': 'Snapdragon 8 Gen 2, tela pOLED 165Hz curva',
        'descricao': 'Motorola Edge 40 Pro com Snapdragon 8 Gen 2, display pOLED de 6.67" 165Hz, câmera de 50MP com OIS e carregamento TurboPower de 125W.',
        'categoria': cat_smart, 'marca': motorola,
        'preco_original': 5499.00, 'preco_venda': 2999.00,
        'condicao': 'excelente', 'armazenamento': '256',
        'cor': 'Preto Eclipse', 'tela': '6.67 polegadas',
        'processador': 'Snapdragon 8 Gen 2', 'ram': '12 GB',
        'camera': '50MP + 50MP + 12MP', 'bateria': '4600 mAh',
        'destaque': True,
    },
    {
        'nome': 'Moto G84 5G',
        'descricao_curta': 'pOLED 120Hz, câmera de 50MP e 5G',
        'descricao': 'Moto G84 5G com display pOLED de 6.55" 120Hz, câmera de 50MP com OIS e estabilização. Bateria de 5000 mAh com TurboPower 30W.',
        'categoria': cat_smart, 'marca': motorola,
        'preco_original': 2299.00, 'preco_venda': 1299.00,
        'condicao': 'muito_bom', 'armazenamento': '128',
        'cor': 'Azul Marinho', 'tela': '6.55 polegadas',
        'processador': 'Snapdragon 695', 'ram': '8 GB',
        'camera': '50MP + 8MP', 'bateria': '5000 mAh',
        'mais_vendido': True,
    },
    {
        'nome': 'Moto G54 5G',
        'descricao_curta': 'Tela de 120Hz, 5000 mAh e câmera de 50MP',
        'descricao': 'Moto G54 5G com display IPS de 6.5" 120Hz, câmera de 50MP e bateria de 5000 mAh. O melhor custo-benefício da Motorola.',
        'categoria': cat_smart, 'marca': motorola,
        'preco_original': 1699.00, 'preco_venda': 899.00,
        'condicao': 'bom', 'armazenamento': '128',
        'cor': 'Grafite', 'tela': '6.5 polegadas',
        'processador': 'Dimensity 7020', 'ram': '4 GB',
        'camera': '50MP + 2MP', 'bateria': '5000 mAh',
    },
    # --- Xiaomi ---
    {
        'nome': 'Xiaomi 14 Ultra',
        'descricao_curta': 'Leica câmera, Snapdragon 8 Gen 3',
        'descricao': 'Xiaomi 14 Ultra com câmeras Leica Summilux profissionais, Snapdragon 8 Gen 3, display LTPO AMOLED de 6.73" e carregamento de 90W.',
        'categoria': cat_smart, 'marca': xiaomi,
        'preco_original': 7999.00, 'preco_venda': 4599.00,
        'condicao': 'excelente', 'armazenamento': '512',
        'cor': 'Preto', 'tela': '6.73 polegadas',
        'processador': 'Snapdragon 8 Gen 3', 'ram': '16 GB',
        'camera': '50MP Leica x4', 'bateria': '5300 mAh',
        'destaque': True,
    },
    {
        'nome': 'Redmi Note 13 Pro',
        'descricao_curta': 'Câmera de 200MP, AMOLED 120Hz e preço acessível',
        'descricao': 'Redmi Note 13 Pro com câmera de 200MP Samsung ISOCELL, display AMOLED de 6.67" 120Hz e carregamento de 67W. Melhor custo-benefício.',
        'categoria': cat_smart, 'marca': xiaomi,
        'preco_original': 2499.00, 'preco_venda': 1399.00,
        'condicao': 'muito_bom', 'armazenamento': '256',
        'cor': 'Roxo Aurora', 'tela': '6.67 polegadas',
        'processador': 'Dimensity 7200-Ultra', 'ram': '8 GB',
        'camera': '200MP + 8MP + 2MP', 'bateria': '5100 mAh',
        'mais_vendido': True,
    },
    # --- Google ---
    {
        'nome': 'Pixel 8 Pro',
        'descricao_curta': 'Google Tensor G3, câmera de 50MP com IA',
        'descricao': 'Google Pixel 8 Pro com chip Tensor G3, câmera de 50MP com processamento de IA avançado, display LTPO OLED de 6.7" 120Hz e 7 anos de atualizações.',
        'categoria': cat_smart, 'marca': google,
        'preco_original': 6999.00, 'preco_venda': 3999.00,
        'condicao': 'excelente', 'armazenamento': '128',
        'cor': 'Porcelana', 'tela': '6.7 polegadas',
        'processador': 'Tensor G3', 'ram': '12 GB',
        'camera': '50MP + 48MP + 48MP', 'bateria': '5050 mAh',
        'destaque': True,
    },
]

for data in produtos_data:
    produto, created = Produto.objects.get_or_create(
        nome=data['nome'],
        marca=data['marca'],
        defaults=data
    )
    if created:
        print(f"  ✅ Produto: {produto}")

# ===== BANNERS =====
banner_data = [
    {
        'titulo': 'iPhone 15 Pro Max',
        'subtitulo': 'Até 37% OFF — Titânio. Poder. Performance.',
        'texto_botao': 'Conferir Oferta',
        'link': '/catalogo/?marca=apple',
        'ordem': 1,
    },
    {
        'titulo': 'Galaxy S24 Ultra',
        'subtitulo': 'Galaxy AI. O futuro chegou com até 45% OFF.',
        'texto_botao': 'Ver Mais',
        'link': '/catalogo/?marca=samsung',
        'ordem': 2,
    },
]

for data in banner_data:
    banner, created = BannerHero.objects.get_or_create(
        titulo=data['titulo'], defaults=data
    )
    if created:
        print(f"  ✅ Banner: {banner.titulo}")

total_produtos = Produto.objects.count()
total_categorias = Categoria.objects.count()
total_marcas = Marca.objects.count()

print(f"\n🎉 Banco populado com sucesso!")
print(f"   📦 {total_produtos} produtos")
print(f"   📂 {total_categorias} categorias")
print(f"   🏷️  {total_marcas} marcas")
