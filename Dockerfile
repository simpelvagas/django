# syntax=docker/dockerfile:1

FROM python:3.14-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_WARNING=1

WORKDIR /app

RUN addgroup --system django && adduser --system --ingroup django django

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

FROM base AS build

# Collect static assets with build-time-only placeholders. No production
# secret, database, or host is required at build time.
ENV DJANGO_SETTINGS_MODULE=config.settings.prd \
    DJANGO_SECRET_KEY=build-only-not-a-real-secret \
    DJANGO_DEBUG=False \
    DJANGO_ALLOWED_HOSTS=localhost \
    DJANGO_CSRF_TRUSTED_ORIGINS=https://localhost \
    DATABASE_URL=postgres://build:build@localhost:5432/build \
    PRIVACY_CONTACT_EMAIL=dev@example.com

COPY . .
RUN python manage.py collectstatic --noinput --verbosity 0

FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

    WORKDIR /app

    COPY --from=base /usr/local/lib/python3.14/site-packages /usr/local/lib/python3.14/site-packages
    COPY --from=base /usr/local/bin /usr/local/bin
    COPY --from=build /app /app

    USER django

EXPOSE 8080

# gunicorn binds to the port Fly.io forwards to (8080) over HTTP. TLS is
# terminated at the Fly edge.
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8080", "--workers", "2", "--timeout", "60"]
