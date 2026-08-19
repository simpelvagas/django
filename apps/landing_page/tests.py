"""
Tests for the pre-launch landing page.

Focuses on observable behaviour (status codes, side effects, user-facing
copy) rather than on implementation details.
"""

from datetime import datetime, timezone

from django.contrib import admin
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from apps.landing_page.models import Lead


class LandingPageTests(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # The honeypot must be rendered but not interfere with tests.
        cls.valid_data = {
            "name": "Ana Silva",
            "email": "ana@example.com",
            "lead_type": "candidate",
            "consent": "on",
            "honeypot": "",
        }

    def test_get_returns_200_and_template(self):
        response = self.client.get(reverse("landing_page:home"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "landing_page/index.html")
        self.assertIn("form", response.context)

    def test_valid_submission_creates_lead(self):
        self.assertEqual(Lead.objects.count(), 0)
        response = self.client.post(
            reverse("landing_page:home"), data=self.valid_data, follow=True
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Lead.objects.count(), 1)
        lead = Lead.objects.get()
        self.assertEqual(lead.email, "ana@example.com")
        self.assertEqual(lead.name, "Ana Silva")
        self.assertEqual(lead.lead_type, "candidate")
        self.assertIsNotNone(lead.consented_at)
        self.assertGreaterEqual(lead.created_at, datetime(2020, 1, 1, tzinfo=timezone.utc))

    def test_invalid_email_is_rejected(self):
        data = {**self.valid_data, "email": "nao-e-um-email"}
        response = self.client.post(reverse("landing_page:home"), data=data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Lead.objects.count(), 0)
        form = response.context["form"]
        self.assertFalse(form.is_valid())
        self.assertIn("email", form.errors)

    def test_missing_required_fields_rejected(self):
        data = {**self.valid_data, "name": "", "email": "", "lead_type": ""}
        response = self.client.post(reverse("landing_page:home"), data=data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Lead.objects.count(), 0)
        form = response.context["form"]
        self.assertFalse(form.is_valid())
        for field in ("name", "email", "lead_type"):
            self.assertIn(field, form.errors)

    def test_consent_must_be_given(self):
        data = {**self.valid_data, "consent": ""}
        response = self.client.post(reverse("landing_page:home"), data=data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Lead.objects.count(), 0)
        form = response.context["form"]
        self.assertFalse(form.is_valid())
        self.assertIn("consent", form.errors)

    def test_submission_redirects_with_success_message(self):
        response = self.client.post(
            reverse("landing_page:home"), data=self.valid_data, follow=True
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Lead.objects.count(), 1)
        self.assertIn("messages", response.context)
        messages = [str(m) for m in response.context["messages"]]
        self.assertIn("Pronto! Você está na lista.", messages)

    def test_duplicate_email_is_idempotent_and_safe(self):
        Lead.objects.create(
            name="Ana Silva",
            email="ana@example.com",
            lead_type="candidate",
            consented_at=datetime.now(tz=timezone.utc),
        )
        # Submit the same e-mail, different case, different name/lead_type.
        data = {
            **self.valid_data,
            "email": "ANA@Example.COM",
            "name": "Outro Nome",
            "lead_type": "recruiter",
        }
        response = self.client.post(
            reverse("landing_page:home"), data=data, follow=True
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Lead.objects.count(), 1)
        lead = Lead.objects.get()
        # Existing record must NOT be overwritten (no enumeration / takeover).
        self.assertEqual(lead.name, "Ana Silva")
        self.assertEqual(lead.lead_type, "candidate")
        self.assertEqual(lead.email, "ana@example.com")
        self.assertIn("messages", response.context)
        self.assertIn(
            "Pronto! Você está na lista.",
            [str(m) for m in response.context["messages"]],
        )

    def test_honeypot_submission_does_not_persist(self):
        data = {**self.valid_data, "honeypot": "ignored"}
        response = self.client.post(
            reverse("landing_page:home"), data=data, follow=True
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Lead.objects.count(), 0)
        self.assertIn("messages", response.context)
        self.assertIn(
            "Pronto! Você está na lista.",
            [str(m) for m in response.context["messages"]],
        )

    def test_invalid_lead_type_rejected(self):
        data = {**self.valid_data, "lead_type": "bogus"}
        response = self.client.post(reverse("landing_page:home"), data=data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Lead.objects.count(), 0)
        form = response.context["form"]
        self.assertFalse(form.is_valid())
        self.assertIn("lead_type", form.errors)


class LeadModelTests(TestCase):
    def test_str_returns_email(self):
        lead = Lead(
            name="X",
            email="x@example.com",
            lead_type="candidate",
            consented_at=datetime.now(tz=timezone.utc),
        )
        self.assertEqual(str(lead), "x@example.com")

    def test_management_command_makemigrations_has_no_diff(self):
        # Ensures the committed migration matches the model.
        from io import StringIO

        out = StringIO()
        call_command("makemigrations", "--check", "--dry-run", "landing_page", stdout=out)
        self.assertNotIn("would be created", out.getvalue())


class LeadAdminTests(TestCase):
    def setUp(self):
        self.superuser = get_user_model().objects.create_superuser(
            username="admin", email="admin@example.com", password="pass"
        )
        self.client.force_login(self.superuser)
        self.lead = Lead.objects.create(
            name="Ana",
            email="ana@example.com",
            lead_type="candidate",
            consented_at=datetime.now(tz=timezone.utc),
        )

    def test_lead_is_registered_in_admin(self):
        self.assertTrue(admin.site.is_registered(Lead))

    def test_admin_changelist_renders(self):
        response = self.client.get(reverse("admin:landing_page_lead_changelist"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "ana@example.com")

    def test_admin_add_is_disabled(self):
        # has_add_permission=False blocks the add view entirely (403).
        response = self.client.post(
            reverse("admin:landing_page_lead_add"),
            {"name": "X", "email": "x@example.com", "lead_type": "candidate", "consented_at": "2020-01-01T00:00:00Z"},
        )
        self.assertEqual(response.status_code, 403)
        self.assertFalse(Lead.objects.filter(email="x@example.com").exists())
