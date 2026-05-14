"""
Views da loja NovaTech.
"""

from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Categoria, Marca, Produto, BannerHero


def home(request):
    """Página principal da loja."""
    context = {
        'banners': BannerHero.objects.filter(ativo=True),
        'categorias': Categoria.objects.filter(ativo=True),
        'destaques': Produto.objects.filter(ativo=True, destaque=True, estoque__gt=0)[:8],
        'mais_vendidos': Produto.objects.filter(ativo=True, mais_vendido=True, estoque__gt=0)[:8],
        'marcas': Marca.objects.filter(ativo=True),
    }
    return render(request, 'loja/home.html', context)


def catalogo(request):
    """Página de catálogo com filtros."""
    produtos = Produto.objects.filter(ativo=True, estoque__gt=0)

    # Filtros
    categoria_slug = request.GET.get('categoria')
    marca_slug = request.GET.get('marca')
    condicao = request.GET.get('condicao')
    armazenamento = request.GET.get('armazenamento')
    preco_min = request.GET.get('preco_min')
    preco_max = request.GET.get('preco_max')
    busca = request.GET.get('q')
    ordenar = request.GET.get('ordenar', '-destaque')

    if categoria_slug:
        produtos = produtos.filter(categoria__slug=categoria_slug)
    if marca_slug:
        produtos = produtos.filter(marca__slug=marca_slug)
    if condicao:
        produtos = produtos.filter(condicao=condicao)
    if armazenamento:
        produtos = produtos.filter(armazenamento=armazenamento)
    if preco_min:
        produtos = produtos.filter(preco_venda__gte=preco_min)
    if preco_max:
        produtos = produtos.filter(preco_venda__lte=preco_max)
    if busca:
        produtos = produtos.filter(
            Q(nome__icontains=busca) |
            Q(marca__nome__icontains=busca) |
            Q(descricao__icontains=busca)
        )

    # Ordenação
    ordenacoes = {
        'menor_preco': 'preco_venda',
        'maior_preco': '-preco_venda',
        'mais_vendidos': '-mais_vendido',
        'mais_recentes': '-criado_em',
        '-destaque': '-destaque',
    }
    produtos = produtos.order_by(ordenacoes.get(ordenar, '-destaque'))

    context = {
        'produtos': produtos,
        'categorias': Categoria.objects.filter(ativo=True),
        'marcas': Marca.objects.filter(ativo=True),
        'filtros_ativos': {
            'categoria': categoria_slug,
            'marca': marca_slug,
            'condicao': condicao,
            'armazenamento': armazenamento,
            'preco_min': preco_min,
            'preco_max': preco_max,
            'busca': busca,
            'ordenar': ordenar,
        },
    }
    return render(request, 'loja/catalogo.html', context)


def produto_detalhe(request, slug):
    """Página de detalhe do produto."""
    produto = get_object_or_404(Produto, slug=slug, ativo=True)
    relacionados = Produto.objects.filter(
        ativo=True,
        categoria=produto.categoria,
        estoque__gt=0
    ).exclude(pk=produto.pk)[:4]

    context = {
        'produto': produto,
        'relacionados': relacionados,
    }
    return render(request, 'loja/produto_detalhe.html', context)


def busca(request):
    """Busca de produtos."""
    query = request.GET.get('q', '')
    produtos = Produto.objects.filter(ativo=True, estoque__gt=0)

    if query:
        produtos = produtos.filter(
            Q(nome__icontains=query) |
            Q(marca__nome__icontains=query) |
            Q(descricao__icontains=query) |
            Q(categoria__nome__icontains=query)
        )

    context = {
        'produtos': produtos,
        'query': query,
    }
    return render(request, 'loja/catalogo.html', context)
