"""Lead model for the pre-launch landing page."""

from django.db import models


class LeadType(models.TextChoices):
    CANDIDATE = "candidate", "Candidato"
    RECRUITER = "recruiter", "Recrutador"


class Lead(models.Model):
    name = models.CharField("nome", max_length=120)
    email = models.EmailField("e-mail")
    lead_type = models.CharField("tipo", max_length=20, choices=LeadType.choices)
    consented_at = models.DateTimeField("consentimento em")
    created_at = models.DateTimeField("cadastrado em", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "lead"
        verbose_name_plural = "leads"
        # Uniqueness is enforced at the application layer (case-insensitive
        # get_or_create) rather than via a DB constraint, so that duplicate
        # submissions never surface as a form error that could enumerate
        # registered e-mails.

    def __str__(self) -> str:
        return self.email
