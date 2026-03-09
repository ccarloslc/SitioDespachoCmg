from http import HTTPStatus


from ninja import Query, Router

from agenda.models import Contact, PhoneNumber, User
from agenda.schemas import ContactSchema, UserSchema

# Crear la instancia de la API
router = Router()


@router.get("/users", response={HTTPStatus.OK: list[UserSchema]})
def list_users(request) -> Query:  # 🎉 Response is type validated
    return User.objects.all()


@router.get("/contacts", response={HTTPStatus.OK: list[ContactSchema]})
def list_contacts(request) -> Query:  # 🎉 Response is type validated
    return Contact.objects.all()


@router.get("/contacts", response={HTTPStatus.OK: list[ContactSchema]})
def list_contacts(request) -> Query:  # 🎉 Response is type validated
    return PhoneNumber.objects.all()
