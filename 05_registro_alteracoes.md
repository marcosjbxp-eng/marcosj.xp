# 📝 Registro de Alterações

> Este arquivo funciona como o "segundo cérebro" do projeto.
> Toda alteração feita é registrada aqui para manter contexto entre sessões.

---

## [2026-05-11] — Criação Inicial do Projeto

### O que foi feito:

1. **Ambiente Virtual criado** (`venv/`)
   - Python 3.14.2
   - pip 26.0.1

2. **Dependências instaladas:**
   - `django==6.0.5` — Framework web principal
   - `python-decouple==3.8` — Gerenciamento de variáveis de ambiente
   - `django-cors-headers==4.9.0` — Headers CORS para frontends separados
   - `djangorestframework==3.17.1` — API REST

3. **Projeto Django criado:**
   - Nome do projeto: `core`
   - Comando: `django-admin startproject core .`

4. **Arquivo `.env` criado** com:
   - SECRET_KEY gerada automaticamente
   - DEBUG=True
   - ALLOWED_HOSTS configurado
   - Variáveis de banco de dados
   - CORS origins

5. **`settings.py` reescrito** com medidas de segurança:
   - Todas as variáveis sensíveis lidas do `.env`
   - Headers de segurança automáticos em produção (HSTS, SSL, cookies seguros)
   - CORS configurado
   - DRF com autenticação obrigatória
   - Logging para console e arquivo
   - Idioma pt-br e timezone São Paulo
   - Senha mínima de 10 caracteres

6. **`urls.py` atualizado** com:
   - Admin do Django
   - Autenticação DRF
   - Servir mídia em desenvolvimento

7. **Estrutura de diretórios criada:**
   - `apps/` — Para os apps Django
   - `templates/` — Templates globais
   - `static/css/`, `static/js/`, `static/img/` — Estáticos
   - `media/` — Uploads
   - `logs/` — Logs da aplicação

8. **Arquivos de suporte:**
   - `.gitignore` — Protege .env, venv, cache, db
   - `.env.example` — Template para outros devs
   - `requirements.txt` — Lista de dependências

9. **Migrações aplicadas** — Todas as tabelas do Django criadas

10. **Verificação do sistema** — `python manage.py check` sem erros

### Estado atual:
- ✅ Projeto funcionando
- ✅ Segurança configurada
- ✅ Pronto para começar a criar apps
- ⏳ Nenhum app de negócio criado ainda
- ⏳ Superusuário ainda não criado

### Próximo passo esperado:
Definir o propósito da aplicação e criar o primeiro app.

---

<!-- TEMPLATE PARA NOVAS ENTRADAS:

## [AAAA-MM-DD] — Descrição Breve

### O que foi feito:
1. ...
2. ...

### Estado atual:
- ...

### Próximo passo esperado:
- ...

-->
