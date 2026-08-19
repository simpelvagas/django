"""Forms for the pre-launch landing page."""

from django import forms

from apps.landing_page.models import Lead


class LeadForm(forms.ModelForm):
    lead_type = forms.ChoiceField(
        label="Você é…",
        choices=[("", "Selecione uma opção")] + Lead._meta.get_field("lead_type").choices,
        required=True,
        widget=forms.RadioSelect(attrs={"class": "lead-type-input"}),
        error_messages={
            "required": "Selecione se você é recrutador ou candidato.",
        },
    )

    consent = forms.BooleanField(
        required=True,
        label="Concordo em receber um e-mail quando o Simpel estiver disponível.",
        widget=forms.CheckboxInput(
            attrs={
                "class": "h-4 w-4 text-(--color-brand) border-(--color-border) rounded focus:ring-(--color-focus)",
            }
        ),
        error_messages={
            "required": "É necessário concordar para receber o aviso de lançamento.",
        },
    )

    # Anti-spam decoy. Hidden from humans and assistive tech; bots that fill
    # every field trigger a silent, non-persisting success response.
    honeypot = forms.CharField(
        required=False,
        label="",
        widget=forms.TextInput(
            attrs={
                "tabindex": "-1",
                "autocomplete": "off",
                "aria-hidden": "true",
            }
        ),
    )

    class Meta:
        model = Lead
        fields = ["name", "email", "lead_type"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "type": "text",
                    "autocomplete": "name",
                    "maxlength": "120",
                    "required": "required",
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "type": "email",
                    "autocomplete": "email",
                    "maxlength": "254",
                    "required": "required",
                }
            ),
        }
        labels = {
            "name": "Nome",
            "email": "E-mail",
        }
        error_messages = {
            "name": {
                "required": "Informe seu nome.",
                "max_length": "Nome muito longo.",
            },
            "email": {
                "required": "Informe seu e-mail.",
                "invalid": "E-mail inválido. Verifique e tente novamente.",
            },
        }

    def clean_email(self):
        return self.cleaned_data["email"].strip().lower()
