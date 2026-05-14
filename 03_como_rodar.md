# 🚀 Como Rodar o Projeto

> Última atualização: 2026-05-11

---

## Pré-requisitos

- Python 3.14+ instalado
- pip (gerenciador de pacotes Python)

---

## Setup Inicial (Primeira Vez)

### 1. Criar Ambiente Virtual
```powershell
cd c:\Users\mj904\Desktop\projeto
python -m venv venv
```

### 2. Ativar Ambiente Virtual
```powershell
.\venv\Scripts\activate
```

### 3. Instalar Dependências
```powershell
pip install -r requirements.txt
```

### 4. Configurar Variáveis de Ambiente
```powershell
# Copiar o exemplo
copy .env.example .env

# Editar o .env com seus valores reais
# A SECRET_KEY já foi gerada, mas você pode gerar uma nova:
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 5. Aplicar Migrações
```powershell
python manage.py migrate
```

### 6. Criar Superusuário (Admin)
```powershell
python manage.py createsuperuser
```

### 7. Rodar o Servidor
```powershell
python manage.py runserver
```

---

## Uso Diário

```powershell
# 1. Ativar venv
.\venv\Scripts\activate

# 2. Rodar servidor
python manage.py runserver

# 3. Acessar
# Site: http://127.0.0.1:8000/
# Admin: http://127.0.0.1:8000/admin/
```

---

## Comandos Úteis

| Comando | Descrição |
|---------|-----------|
| `python manage.py runserver` | Rodar servidor de desenvolvimento |
| `python manage.py migrate` | Aplicar migrações pendentes |
| `python manage.py makemigrations` | Criar novas migrações |
| `python manage.py createsuperuser` | Criar admin |
| `python manage.py shell` | Shell interativo Django |
| `python manage.py check` | Verificar se há problemas |
| `python manage.py check --deploy` | Verificar se está pronto para produção |
| `python manage.py collectstatic` | Coletar arquivos estáticos (produção) |
| `python manage.py startapp nome apps/nome` | Criar novo app |

---

## Criar um Novo App

```powershell
# 1. Criar o app dentro do diretório apps/
python manage.py startapp nome_do_app apps/nome_do_app

# 2. Adicionar em settings.py > LOCAL_APPS
LOCAL_APPS = [
    'apps.nome_do_app',
]

# 3. Criar as URLs em apps/nome_do_app/urls.py
# 4. Incluir no core/urls.py
```

---

## Problemas Comuns

### "No module named 'decouple'"
Certifique-se de que o ambiente virtual está ativado:
```powershell
.\venv\Scripts\activate
```

### "SECRET_KEY not found"
Verifique se o arquivo `.env` existe na raiz do projeto e contém a variável `SECRET_KEY`.

### Erro de porta em uso
```powershell
python manage.py runserver 8080  # Usar porta alternativa
```
