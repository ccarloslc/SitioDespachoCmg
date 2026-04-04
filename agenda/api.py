from http import HTTPStatus
from typing import Optional

from django.contrib.auth.models import User
from django.db import models
from django.shortcuts import get_object_or_404
from ninja import Router
from ninja.security import django_auth

from agenda.models import Contact, PhoneNumber
from agenda.schemas import (
    ContactCreateSchema,
    ContactSchema,
    ContactUpdateSchema,
    PhoneNumberCreateSchema,
    PhoneNumberSchema,
    UserSchema,
)

router = Router(auth=django_auth)


@router.get("/users", response={HTTPStatus.OK: list[UserSchema]})
def list_users(request):
    return User.objects.filter(is_active=True)


@router.get("/contacts", response={HTTPStatus.OK: list[ContactSchema]})
def list_contacts(request, q: Optional[str] = None, visibility: Optional[str] = None):
    if visibility == "public":
        qs = Contact.objects.filter(is_public=True)
    elif visibility == "private":
        qs = Contact.objects.filter(owner=request.user, is_public=False)
    else:
        qs = Contact.objects.filter(
            models.Q(owner=request.user) | models.Q(is_public=True)
        )
    qs = qs.prefetch_related("phones")
    if q:
        qs = qs.filter(
            models.Q(first_name__icontains=q) | models.Q(last_name__icontains=q)
        )
    return qs


@router.get("/contacts/{contact_id}", response=ContactSchema)
def get_contact(request, contact_id: int):
    contact = get_object_or_404(Contact, pk=contact_id, owner=request.user)
    return contact


@router.post("/contacts", response={HTTPStatus.CREATED: ContactSchema})
def create_contact(request, payload: ContactCreateSchema):
    contact = Contact.objects.create(owner=request.user, **payload.dict())
    return contact


@router.put("/contacts/{contact_id}", response=ContactSchema)
def update_contact(request, contact_id: int, payload: ContactUpdateSchema):
    contact = get_object_or_404(Contact, pk=contact_id, owner=request.user)
    for attr, value in payload.dict(exclude_unset=True).items():
        setattr(contact, attr, value)
    contact.save()
    return contact


@router.delete("/contacts/{contact_id}", response={HTTPStatus.NO_CONTENT: None})
def delete_contact(request, contact_id: int):
    contact = get_object_or_404(Contact, pk=contact_id, owner=request.user)
    contact.delete()
    return 204, None


@router.get("/phone-numbers", response={HTTPStatus.OK: list[PhoneNumberSchema]})
def list_phone_numbers(request):
    return PhoneNumber.objects.filter(contact__owner=request.user)


@router.post(
    "/contacts/{contact_id}/phones", response={HTTPStatus.CREATED: PhoneNumberSchema}
)
def create_phone_number(request, contact_id: int, payload: PhoneNumberCreateSchema):
    contact = get_object_or_404(Contact, pk=contact_id, owner=request.user)
    phone = PhoneNumber.objects.create(contact=contact, **payload.dict())
    return phone
