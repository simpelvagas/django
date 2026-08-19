"""
Production settings.

Loaded by Fly.io (DJANGO_SETTINGS_MODULE=config.settings.prd via fly.toml
[env] and by the Dockerfile build RUN). All sensitive values MUST come
from the environment / Fly secrets — never from committed configuration.
"""

from __future__ import annotations

from .base import *  # noqa: F401,F403


DEBUG = False

if not ALLOWED_HOSTS:
    raise RuntimeError(
        "Production requires DJANGO_ALLOWED_HOSTS to be configured."
    )
if not CSRF_TRUSTED_ORIGINS:
    raise RuntimeError(
        "Production requires DJANGO_CSRF_TRUSTED_ORIGINS to be configured."
    )

# HTTPS / secure transport (Fly terminates TLS at the edge).
CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SECURE = True
SECURE_SSL_REDIRECT = True
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
CSRF_COOKIE_HTTPONLY = True
CSRF_COOKIE_SAMESITE = "Lax"

# HSTS
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

X_FRAME_OPTIONS = "DENY"

# Static assets: hashed + compressed for immutable production delivery.
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
        "LOCATION": STATIC_ROOT,
    },
}
