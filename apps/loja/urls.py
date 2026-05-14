"""
URLs da loja NovaTech.
"""

from django.urls import path
from . import views

app_name = 'loja'

urlpatterns = [
    path('', views.home, name='home'),
    path('catalogo/', views.catalogo, name='catalogo'),
    path('busca/', views.busca, name='busca'),
    path('produto/<slug:slug>/', views.produto_detalhe, name='produto_detalhe'),
]
