from ninja import ModelSchema

from agenda.models import Contact, PhoneNumber, User


# Definir schemas (opcional, pero recomendado)
class UserSchema(ModelSchema):
    class Meta:
        model = User
        fields = ("username", "email")


class ContactSchema(ModelSchema):
    class Meta:
        model = Contact
        fields = ("first_name", "last_name")


class PhoneNumberSchema(ModelSchema):
    class Meta:
        model = PhoneNumber
        fields = ("number", "type")
