"""
Development settings.

Intentionally permissive for local work on native Windows.
DO NOT reuse this configuration in production.
"""

from __future__ import annotations

from .base import *  # noqa: F401,F403


DEBUG = env.bool("DJANGO_DEBUG", default=True)

ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {
        "console": {
            "level": "DEBUG",
            "class": "logging.StreamHandler",
        },
    },
    "root": {
        "handlers": ["console"],
        "level": "DEBUG",
    },
}
