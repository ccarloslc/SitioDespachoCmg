from django.contrib.auth.models import User
from ninja import ModelSchema

from agenda.models import Contact, PhoneNumber


# Definir schemas (opcional, pero recomendado)
class UserSchema(ModelSchema):
    class Meta:
        model = User
        fields = ("username", "email")


class ContactSchema(ModelSchema):
    class Meta:
        model = Contact
        fields = (
            "first_name",
            "last_name",
            "address",
            "municipality",
            "province",
            "ueb",
            "fm_radio_freq",
            "trunking_id",
        )


class PhoneNumberSchema(ModelSchema):
    class Meta:
        model = PhoneNumber
        fields = ("number", "type", "is_primary", "notes")
