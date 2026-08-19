# Simpel

> Estou construindo algo que pretende tornar o processo de recrutamento e seleção mais simples, inteligente e acessível.

Este repositório marca o início dessa jornada.

A documentação, a arquitetura e os detalhes do projeto serão publicados gradualmente, à medida que o Simpel evoluir.

Por enquanto, considere este apenas o primeiro passo.

---

## Desenvolvimento local (Windows)

Simpel usa Python 3.14, Django 5.2 e PostgreSQL 18.4. Siga os passos abaixo no PowerShell.

### 1. Crie e ative o ambiente virtual

```powershell
py -3.14 -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Instale as dependências

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configure as variáveis de ambiente

Copie o modelo e ajuste para o seu ambiente local:

```powershell
cp .env.example .env
```

Obrigatório no `.env`:

- `DJANGO_SECRET_KEY` — gere uma chave segura:

  ```powershell
  python -c "from django.core.management.utils import get_random_secret_key(); print(get_random_secret_key())"
  ```

- `DATABASE_URL` — padrão PostgreSQL, por exemplo:

  ```text
  postgres://simpel:change-me@localhost:5432/simpel
  ```

> A chave `django-insecure-…` que existiu no repositório foi removida; nunca mais é usada. O `SECRET_KEY` agora vem exclusivamente do ambiente.

### 4. Crie o banco de dados local (uma vez)

No PostgreSQL, crie o papel e o banco de dados de desenvolvimento:

```powershell
$env:PGPASSWORD = "<sua-senha-postgres>"
psql -U postgres -h localhost -c "CREATE ROLE simpel WITH CREATEDB LOGIN PASSWORD 'change-me';"
psql -U postgres -h localhost -c "CREATE DATABASE simpel OWNER simpel;"
```

`CREATEDB` é necessário porque o Django cria o banco de testes automaticamente com `python manage.py test`.

### 5. Aplique as migrações e inicie o servidor

```powershell
python manage.py migrate
python manage.py runserver
```

A página inicial responde em `http://127.0.0.1:8000/`.

### 6. Execute os testes

```powershell
python manage.py test
```

### 7. Verifique a configuração de produção

```powershell
$env:DJANGO_SETTINGS_MODULE = "config.settings.prd"
$env:DJANGO_SECRET_KEY = "verify-only-not-a-real-secret"
$env:DJANGO_ALLOWED_HOSTS = "localhost"
$env:DJANGO_CSRF_TRUSTED_ORIGINS = "https://localhost"
$env:DATABASE_URL = "postgres://build:build@localhost:5432/build"
python manage.py check --deploy
```

---

## Implantação em Fly.io

> Os arquivos `Dockerfile` e `fly.toml` já estão configurados. **Nenhum segredo está embutido neles.**

### 1. Instale a CLI do Fly.io

```powershell
curl -L https://fly.io/install.sh | sh
```

### 2. Crie o app (uma vez)

```powershell
fly apps create simpel --region gru
```

### 3. Configure os segredos de produção

```powershell
fly secrets set `
  DJANGO_SECRET_KEY="<chave-gerada-aleatoriamente>" `
  DJANGO_ALLOWED_HOSTS="seu-dominio.fly.dev" `
  DJANGO_CSRF_TRUSTED_ORIGINS="https://seu-dominio.fly.dev" `
  DATABASE_URL="postgres://..." `
  PRIVACY_CONTACT_EMAIL="contato@simpelvagas.com"
```

> O `DATABASE_URL` do Fly deve apontar para o Postgres gerenciado pelo Fly. O migrate de release usa essa variável.

### 4. Implantar

```powershell
fly deploy
```

O comando `fly deploy` executa `python manage.py migrate --noinput` automaticamente antes de receber tráfego.

### Health check

O endpoint `GET /health/` responde `ok` e é usado pelo Fly para liveness/readiness (sem acesso ao banco e sem autenticação).

