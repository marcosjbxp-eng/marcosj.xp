# 🗺️ Próximos Passos

> Última atualização: 2026-05-11

---

## Roadmap

O projeto está no **estado inicial** — esqueleto Django com segurança configurada. 
Abaixo estão os próximos passos sugeridos, organizados por prioridade.

---

### 🔴 Prioridade Alta (Fazer Primeiro)

- [ ] **Definir o propósito da aplicação** — O que exatamente o sistema vai fazer?
- [ ] **Criar o primeiro app** — Usando `python manage.py startapp nome apps/nome`
- [ ] **Criar o modelo de dados** — Definir os models principais
- [ ] **Criar o superusuário** — `python manage.py createsuperuser`

---

### 🟡 Prioridade Média

- [ ] **Criar templates base** — `base.html` com navbar, footer, layout responsivo
- [ ] **Configurar autenticação** — Login, logout, registro de usuários
- [ ] **Criar API REST** — Endpoints usando Django REST Framework
- [ ] **Adicionar testes** — Testes unitários e de integração

---

### 🟢 Prioridade Baixa (Futuro)

- [ ] **Configurar PostgreSQL** — Migrar de SQLite para banco de produção
- [ ] **Configurar Redis/Celery** — Para tarefas assíncronas
- [ ] **Deploy** — Configurar servidor de produção (VPS, Railway, etc.)
- [ ] **CI/CD** — Pipeline de deploy automático
- [ ] **Docker** — Containerizar a aplicação

---

## Decisões Pendentes

> Responda estas perguntas para direcionar o desenvolvimento:

1. **Qual é o objetivo principal da aplicação?**
   - [ ] API REST para frontend separado?
   - [ ] Aplicação web completa com templates?
   - [ ] Ambos?

2. **Qual banco de dados será usado em produção?**
   - [ ] SQLite (projetos pequenos)
   - [ ] PostgreSQL (recomendado)
   - [ ] MySQL

3. **Será necessário autenticação por token (JWT)?**
   - [ ] Sim — Instalar `djangorestframework-simplejwt`
   - [ ] Não — Usar Session Authentication

4. **Onde será feito o deploy?**
   - [ ] VPS (DigitalOcean, AWS EC2)
   - [ ] PaaS (Railway, Render, Heroku)
   - [ ] Servidor próprio
