# 📂 Estrutura do Projeto

> Última atualização: 2026-05-11

---

## Árvore de Diretórios

```
projeto/
├── .env                    # ⛔ Variáveis sensíveis (NÃO vai pro git)
├── .env.example            # ✅ Template do .env (vai pro git)
├── .gitignore              # ✅ Arquivos ignorados pelo git
├── requirements.txt        # ✅ Dependências do projeto
├── manage.py               # ✅ CLI do Django
├── README.md               # ✅ Documentação principal
│
├── core/                   # 🏠 Configurações do projeto Django
│   ├── __init__.py
│   ├── settings.py         # ⚙️ Configurações (usa .env)
│   ├── urls.py             # 🔗 Rotas principais
│   ├── wsgi.py             # 🌐 WSGI (deploy)
│   └── asgi.py             # 🌐 ASGI (deploy assíncrono)
│
├── apps/                   # 📦 Pacote para todos os apps
│   └── __init__.py
│
├── templates/              # 🎨 Templates HTML globais
│   └── .gitkeep
│
├── static/                 # 📁 Arquivos estáticos (dev)
│   ├── css/
│   ├── js/
│   └── img/
│
├── media/                  # 📸 Uploads de usuários
│   └── .gitkeep
│
├── logs/                   # 📋 Logs da aplicação
│   └── .gitkeep
│
├── venv/                   # 🐍 Ambiente virtual (NÃO vai pro git)
│
└── docs/                   # 📚 Documentação Obsidian
    ├── README.md
    ├── 01_estrutura_do_projeto.md
    ├── 02_configuracoes_seguranca.md
    ├── 03_como_rodar.md
    ├── 04_proximos_passos.md
    └── 05_registro_alteracoes.md
```

---

## Propósito de Cada Componente

### `core/` - Núcleo do Projeto
O pacote `core` contém toda a configuração do Django. O `settings.py` foi configurado para ler variáveis sensíveis do arquivo `.env` usando a biblioteca `python-decouple`.

### `apps/` - Aplicações
Diretório centralizado para todos os apps Django. Cada app é um subpacote:
```
apps/
├── __init__.py
├── usuarios/        # Exemplo futuro
├── produtos/        # Exemplo futuro
└── ...
```

### `templates/` - Templates Globais
Templates HTML compartilhados entre apps (base.html, navbar, footer, etc.)

### `static/` - Estáticos de Desenvolvimento
CSS, JS e imagens servidos pelo Django em desenvolvimento. Em produção, usar nginx ou CDN.

### `media/` - Uploads
Arquivos enviados por usuários (fotos de perfil, documentos, etc.)

### `logs/` - Logs
Arquivo `django.log` gerado automaticamente pelo sistema de logging configurado no `settings.py`.
