"""Views for the pre-launch landing page."""

from __future__ import annotations

from datetime import datetime, timezone

from django.db import transaction
from django.shortcuts import redirect, render
from django.urls import reverse
from django.contrib import messages
from django.conf import settings

from apps.landing_page.forms import LeadForm
from apps.landing_page.models import Lead

SUCCESS_MESSAGE = "Pronto! Você está na lista."


def landing_page(request):
    """Serve the single pre-launch page and process its lead form.

    Duplicate e-mails are handled idempotently: re-submitting an e-mail
    that is already registered yields the exact same success message and
    never overwrites the existing record, so the page cannot be used to
    enumerate or hijack leads.
    """

    form = LeadForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        # A filled honeypot means an automated submission: acknowledge it
        # with the same success response but persist nothing.
        if not form.cleaned_data.get("honeypot"):
            _persist_lead(form)

        messages.success(request, SUCCESS_MESSAGE)
        return redirect(reverse("landing_page:home"))

    return render(
        request,
        "landing_page/index.html",
        {"form": form, "privacy_contact_email": settings.PRIVACY_CONTACT_EMAIL},
    )


def _persist_lead(form: LeadForm) -> None:
    """Create the lead if it does not already exist (case-insensitive).

    A database constraint is intentionally absent so that a duplicate
    submission is never surfaced as a form error. We still wrap the
    creation in a transaction to survive a rare race condition between
    two concurrent submissions of the same e-mail.
    """

    commit = {
        "name": form.cleaned_data["name"],
        "lead_type": form.cleaned_data["lead_type"],
        "consented_at": datetime.now(tz=timezone.utc),
    }
    try:
        with transaction.atomic():
            Lead.objects.get_or_create(
                email=form.cleaned_data["email"],
                defaults=commit,
            )
    except transaction.IntegrityError:
        # Another request created the lead concurrently; treat as a
        # no-op duplicate. The e-mail is already registered.
        pass
