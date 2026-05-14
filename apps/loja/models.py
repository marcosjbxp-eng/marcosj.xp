"""
Models da loja NovaTech.

Modelos para gerenciar categorias, marcas, produtos e banners.
"""

from django.db import models
from django.utils.text import slugify


class Categoria(models.Model):
    """Categoria de produto (ex: Smartphones, Tablets, Notebooks)."""
    nome = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    icone = models.CharField(
        max_length=50,
        blank=True,
        help_text="Nome do ícone (ex: smartphone, tablet, laptop)"
    )
    ordem = models.IntegerField(default=0)
    ativo = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        ordering = ['ordem', 'nome']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nome)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nome


class Marca(models.Model):
    """Marca de produto (ex: Apple, Samsung, Motorola)."""
    nome = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    logo = models.ImageField(upload_to='marcas/', blank=True, null=True)
    ativo = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Marca'
        verbose_name_plural = 'Marcas'
        ordering = ['nome']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nome)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nome


class Produto(models.Model):
    """Produto à venda na loja."""

    CONDICAO_CHOICES = [
        ('excelente', 'Excelente'),
        ('muito_bom', 'Muito Bom'),
        ('bom', 'Bom'),
    ]

    ARMAZENAMENTO_CHOICES = [
        ('32', '32 GB'),
        ('64', '64 GB'),
        ('128', '128 GB'),
        ('256', '256 GB'),
        ('512', '512 GB'),
        ('1024', '1 TB'),
    ]

    # Informações básicas
    nome = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    descricao = models.TextField(blank=True)
    descricao_curta = models.CharField(max_length=300, blank=True)

    # Relacionamentos
    categoria = models.ForeignKey(
        Categoria, on_delete=models.CASCADE, related_name='produtos'
    )
    marca = models.ForeignKey(
        Marca, on_delete=models.CASCADE, related_name='produtos'
    )

    # Preço
    preco_original = models.DecimalField(max_digits=10, decimal_places=2)
    preco_venda = models.DecimalField(max_digits=10, decimal_places=2)

    # Especificações
    condicao = models.CharField(max_length=20, choices=CONDICAO_CHOICES, default='muito_bom')
    armazenamento = models.CharField(max_length=10, choices=ARMAZENAMENTO_CHOICES, default='128')
    cor = models.CharField(max_length=50, blank=True)
    tela = models.CharField(max_length=50, blank=True, help_text="Ex: 6.1 polegadas")
    processador = models.CharField(max_length=100, blank=True)
    ram = models.CharField(max_length=20, blank=True, help_text="Ex: 6 GB")
    camera = models.CharField(max_length=100, blank=True, help_text="Ex: 48MP + 12MP")
    bateria = models.CharField(max_length=50, blank=True, help_text="Ex: 4500 mAh")

    # Imagens
    imagem_principal = models.ImageField(upload_to='produtos/', blank=True, null=True)
    imagem_2 = models.ImageField(upload_to='produtos/', blank=True, null=True)
    imagem_3 = models.ImageField(upload_to='produtos/', blank=True, null=True)

    # Status
    destaque = models.BooleanField(default=False)
    mais_vendido = models.BooleanField(default=False)
    novo = models.BooleanField(default=False)
    ativo = models.BooleanField(default=True)
    estoque = models.IntegerField(default=1)

    # Datas
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'
        ordering = ['-destaque', '-criado_em']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.marca.nome}-{self.nome}-{self.armazenamento}gb")
        super().save(*args, **kwargs)

    @property
    def desconto_percentual(self):
        """Retorna o percentual de desconto."""
        if self.preco_original > 0:
            return int(((self.preco_original - self.preco_venda) / self.preco_original) * 100)
        return 0

    @property
    def parcela_12x(self):
        """Retorna o valor de cada parcela em 12x sem juros."""
        return self.preco_venda / 12

    def __str__(self):
        return f"{self.marca.nome} {self.nome} ({self.armazenamento}GB)"


class BannerHero(models.Model):
    """Banner rotativo da página principal."""
    titulo = models.CharField(max_length=200)
    subtitulo = models.CharField(max_length=300, blank=True)
    texto_botao = models.CharField(max_length=50, default='Ver Ofertas')
    link = models.CharField(max_length=500, default='/')
    imagem = models.ImageField(upload_to='banners/', blank=True, null=True)
    ordem = models.IntegerField(default=0)
    ativo = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Banner Hero'
        verbose_name_plural = 'Banners Hero'
        ordering = ['ordem']

    def __str__(self):
        return self.titulo
