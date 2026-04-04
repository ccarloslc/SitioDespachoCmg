from django import forms
from agenda.models import Contact, PhoneNumber


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = [
            "first_name",
            "last_name",
            "email",
            "address",
            "municipality",
            "province",
            "ueb",
            "fm_radio_freq",
            "trunking_id",
            "is_public",
        ]
        widgets = {
            "first_name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Nombre"}
            ),
            "last_name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Apellidos"}
            ),
            "email": forms.EmailInput(
                attrs={"class": "form-control", "placeholder": "correo@ejemplo.com"}
            ),
            "address": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Dirección"}
            ),
            "municipality": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Municipio"}
            ),
            "province": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Provincia"}
            ),
            "ueb": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "UEB"}
            ),
            "fm_radio_freq": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Frecuencia"}
            ),
            "trunking_id": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Talkgroup ID"}
            ),
            "is_public": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }


class PhoneNumberForm(forms.ModelForm):
    class Meta:
        model = PhoneNumber
        fields = ["number", "type", "is_primary", "notes"]
        widgets = {
            "number": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "+53 XXXXXXXX"}
            ),
            "type": forms.Select(attrs={"class": "form-control"}),
            "is_primary": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "notes": forms.Textarea(
                attrs={"class": "form-control", "rows": 2, "placeholder": "Notas"}
            ),
        }
