"""Lightweight, dependency-free health endpoint.

Serves Fly.io's liveness/readiness probe. It intentionally performs no
database access, makes no external calls, and requires no authentication,
per AGENTS.md §46.3.
"""

from django.http import HttpResponse


def health(request):  # noqa: ARG001
    return HttpResponse("ok", content_type="text/plain")
