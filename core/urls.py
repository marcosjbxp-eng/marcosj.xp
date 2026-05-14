"""
URL configuration for core project.

Para adicionar rotas:
1. Importe a view: from apps.nome_app import views
2. Adicione um path() na lista urlpatterns

Documentação: https://docs.djangoproject.com/en/6.0/topics/http/urls/
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # --- Admin ---
    path('admin/', admin.site.urls),

    # --- API (Django REST Framework) ---
    path('api-auth/', include('rest_framework.urls')),

    # --- Loja NovaTech ---
    path('', include('apps.loja.urls')),
]

# Servir arquivos de mídia em desenvolvimento
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
