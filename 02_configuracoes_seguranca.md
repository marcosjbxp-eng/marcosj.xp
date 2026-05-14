# 🔒 Configurações de Segurança

> Última atualização: 2026-05-11

---

## Resumo das Medidas

| Medida | Status | Ambiente |
|--------|--------|----------|
| SECRET_KEY via .env | ✅ Ativo | Todos |
| DEBUG via .env | ✅ Ativo | Todos |
| ALLOWED_HOSTS configurável | ✅ Ativo | Todos |
| CSRF Protection | ✅ Ativo | Todos |
| XSS Protection | ✅ Ativo | Todos |
| Clickjacking Protection | ✅ Ativo | Todos |
| CORS Headers | ✅ Ativo | Todos |
| HTTPS Redirect | ✅ Ativo | Produção |
| HSTS | ✅ Ativo | Produção |
| Cookies Seguros | ✅ Ativo | Produção |
| Content-Type Nosniff | ✅ Ativo | Produção |
| Referrer Policy | ✅ Ativo | Produção |
| Senha mínima 10 chars | ✅ Ativo | Todos |
| Logging estruturado | ✅ Ativo | Todos |
| .gitignore protegendo .env | ✅ Ativo | Todos |

---

## Detalhes

### 1. SECRET_KEY Protegida
```python
# settings.py
SECRET_KEY = config('SECRET_KEY')  # Lê do .env
```
A `SECRET_KEY` **nunca** fica no código-fonte. É lida do `.env` via `python-decouple`.

### 2. DEBUG Controlado
```python
DEBUG = config('DEBUG', default=False, cast=bool)
```
Por padrão é `False` (seguro). Só ativa se explicitamente configurado no `.env`.

### 3. Headers de Segurança (Produção)
Quando `DEBUG=False`, ativam-se automaticamente:

- **SECURE_SSL_REDIRECT**: Redireciona HTTP → HTTPS
- **HSTS**: Força HTTPS por 1 ano + subdomínios
- **SESSION_COOKIE_SECURE**: Cookies só via HTTPS
- **CSRF_COOKIE_SECURE**: Token CSRF só via HTTPS
- **X_FRAME_OPTIONS = 'DENY'**: Bloqueia iframes
- **SECURE_CONTENT_TYPE_NOSNIFF**: Previne MIME sniffing
- **SECURE_REFERRER_POLICY**: Controla o header Referer

### 4. CORS (Cross-Origin Resource Sharing)
```python
CORS_ALLOWED_ORIGINS = config('CORS_ALLOWED_ORIGINS', cast=Csv())
```
Origens permitidas configuráveis via `.env`. Padrão: `localhost:3000`.

### 5. Django REST Framework
```python
REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': ['rest_framework.permissions.IsAuthenticated'],
    ...
}
```
Por padrão, **todas as rotas API exigem autenticação**.

### 6. Validação de Senhas
- Mínimo de **10 caracteres** (padrão Django é 8)
- Não pode ser similar ao nome de usuário
- Não pode ser senha comum
- Não pode ser apenas numérica

### 7. Logging
Logs são gravados em:
- **Console**: Nível INFO
- **Arquivo**: `logs/django.log` com formato detalhado (timestamp, nível, módulo)
- **Segurança**: Logs de segurança do Django com nível WARNING

---

## Checklist de Produção

Antes de fazer deploy, verificar:

- [ ] `DEBUG=False` no `.env` de produção
- [ ] `SECRET_KEY` nova e única gerada
- [ ] `ALLOWED_HOSTS` com domínio real
- [ ] `CORS_ALLOWED_ORIGINS` com URLs reais do frontend
- [ ] Banco de dados PostgreSQL configurado
- [ ] `python manage.py check --deploy` sem warnings
- [ ] Servidor WSGI (gunicorn) configurado
- [ ] nginx servindo arquivos estáticos
- [ ] SSL/TLS certificado instalado
