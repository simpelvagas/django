"""
Initial migration for the pre-launch landing page app.

Captures the `Lead` model: name, e-mail, lead type (candidate/recruiter),
the consent timestamp and the creation timestamp.

Uniqueness of the e-mail is enforced at the application layer (case-
insensitive `get_or_create`) rather than via a database constraint, so
that duplicate submissions never surface as a form error that could be
used to enumerate registered e-mails.
"""

from __future__ import annotations

from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Lead",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120, verbose_name="nome")),
                ("email", models.EmailField(max_length=254, verbose_name="e-mail")),
                ("lead_type", models.CharField(max_length=20, choices=[("candidate", "Candidato"), ("recruiter", "Recrutador")], verbose_name="tipo")),
                ("consented_at", models.DateTimeField(verbose_name="consentimento em")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="cadastrado em")),
            ],
            options={
                "verbose_name": "lead",
                "verbose_name_plural": "leads",
                "ordering": ["-created_at"],
            },
        ),
    ]
