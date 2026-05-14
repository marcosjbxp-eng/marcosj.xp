"""
Admin da loja NovaTech.
"""

from django.contrib import admin
from .models import Categoria, Marca, Produto, BannerHero


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'slug', 'icone', 'ordem', 'ativo']
    list_editable = ['ordem', 'ativo']
    prepopulated_fields = {'slug': ('nome',)}


@admin.register(Marca)
class MarcaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'slug', 'ativo']
    list_editable = ['ativo']
    prepopulated_fields = {'slug': ('nome',)}


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = [
        'nome', 'marca', 'categoria', 'preco_venda',
        'condicao', 'destaque', 'mais_vendido', 'estoque', 'ativo'
    ]
    list_filter = ['marca', 'categoria', 'condicao', 'destaque', 'mais_vendido', 'ativo']
    list_editable = ['destaque', 'mais_vendido', 'ativo', 'estoque']
    search_fields = ['nome', 'marca__nome', 'descricao']
    prepopulated_fields = {'slug': ('nome',)}
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('nome', 'slug', 'descricao', 'descricao_curta', 'categoria', 'marca')
        }),
        ('Preço', {
            'fields': ('preco_original', 'preco_venda')
        }),
        ('Especificações', {
            'fields': ('condicao', 'armazenamento', 'cor', 'tela', 'processador', 'ram', 'camera', 'bateria')
        }),
        ('Imagens', {
            'fields': ('imagem_principal', 'imagem_2', 'imagem_3')
        }),
        ('Status', {
            'fields': ('destaque', 'mais_vendido', 'novo', 'ativo', 'estoque')
        }),
    )


@admin.register(BannerHero)
class BannerHeroAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'texto_botao', 'ordem', 'ativo']
    list_editable = ['ordem', 'ativo']
