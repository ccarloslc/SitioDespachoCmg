from django.contrib.auth.models import User
from ninja import ModelSchema

from agenda.models import Contact, PhoneNumber


class UserSchema(ModelSchema):
    class Meta:
        model = User
        fields = ("id", "username", "email", "first_name", "last_name")


class PhoneNumberSchema(ModelSchema):
    class Meta:
        model = PhoneNumber
        fields = ("id", "number", "type", "is_primary", "notes")


class PhoneNumberCreateSchema(ModelSchema):
    class Meta:
        model = PhoneNumber
        fields = ("number", "type", "is_primary", "notes")


class ContactSchema(ModelSchema):
    phones: list[PhoneNumberSchema] = []
    owner_username: str = ""

    class Meta:
        model = Contact
        fields = (
            "id",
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
            "created_at",
            "updated_at",
        )

    @staticmethod
    def resolve_owner_username(obj):
        return obj.owner.username


class ContactCreateSchema(ModelSchema):
    class Meta:
        model = Contact
        fields = (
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
        )


class ContactUpdateSchema(ModelSchema):
    class Meta:
        model = Contact
        fields = (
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
        )
