from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from agenda.forms import ContactForm
from agenda.models import Contact


@login_required
def contact_list(request):
    query = request.GET.get("q", "").strip()
    province_filter = request.GET.get("province", "").strip()
    municipality_filter = request.GET.get("municipality", "").strip()
    sort_by = request.GET.get("sort", "last_name")
    visibility_filter = request.GET.get("visibility", "").strip()

    base_qs = Contact.objects.select_related("owner").prefetch_related("phones")

    if visibility_filter == "public":
        contacts = base_qs.filter(is_public=True)
    elif visibility_filter == "private":
        contacts = base_qs.filter(owner=request.user, is_public=False)
    else:
        contacts = base_qs.filter(Q(owner=request.user) | Q(is_public=True))

    if query:
        contacts = contacts.filter(
            Q(first_name__icontains=query)
            | Q(last_name__icontains=query)
            | Q(email__icontains=query)
            | Q(address__icontains=query)
        )

    if province_filter:
        contacts = contacts.filter(province__icontains=province_filter)

    if municipality_filter:
        contacts = contacts.filter(municipality__icontains=municipality_filter)

    valid_sort_fields = {
        "first_name": "first_name",
        "last_name": "last_name",
        "province": "province",
        "municipality": "municipality",
        "created_at": "created_at",
    }
    if sort_by in valid_sort_fields:
        contacts = contacts.order_by(valid_sort_fields[sort_by])

    paginator = Paginator(contacts, 15)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    provinces = (
        Contact.objects.filter(Q(owner=request.user) | Q(is_public=True))
        .values_list("province", flat=True)
        .distinct()
    )
    municipalities = (
        Contact.objects.filter(Q(owner=request.user) | Q(is_public=True))
        .values_list("municipality", flat=True)
        .distinct()
    )

    context = {
        "page_obj": page_obj,
        "contacto_list": page_obj,
        "query": query,
        "province_filter": province_filter,
        "municipality_filter": municipality_filter,
        "sort_by": sort_by,
        "visibility_filter": visibility_filter,
        "provinces": provinces,
        "municipalities": municipalities,
    }
    return render(request, "agenda/agenda.html", context)


@login_required
def user_list(request):
    query = request.GET.get("q", "").strip()

    users = User.objects.filter(is_active=True)

    if query:
        users = users.filter(
            Q(username__icontains=query)
            | Q(first_name__icontains=query)
            | Q(last_name__icontains=query)
            | Q(email__icontains=query)
        )

    paginator = Paginator(users, 15)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "page_obj": page_obj,
        "user_list": page_obj,
        "query": query,
    }
    return render(request, "agenda/users.html", context)


@login_required
def contact_create(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save(commit=False)
            contact.owner = request.user
            try:
                contact.save()
                messages.success(
                    request, f"Contacto '{contact.full_name}' creado exitosamente."
                )
                return redirect("agenda:contact_list")
            except ValidationError as e:
                for error in e.messages:
                    form.add_error(None, error)
    else:
        form = ContactForm()
    return render(
        request, "agenda/contact_form.html", {"form": form, "title": "Crear Contacto"}
    )


@login_required
def contact_edit(request, pk):
    contact = get_object_or_404(Contact, pk=pk, owner=request.user)
    if request.method == "POST":
        form = ContactForm(request.POST, instance=contact)
        if form.is_valid():
            try:
                form.save()
                messages.success(
                    request, f"Contacto '{contact.full_name}' actualizado exitosamente."
                )
                return redirect("agenda:contact_list")
            except ValidationError as e:
                for error in e.messages:
                    form.add_error(None, error)
    else:
        form = ContactForm(instance=contact)
    return render(
        request, "agenda/contact_form.html", {"form": form, "title": "Editar Contacto"}
    )


@login_required
def contact_delete(request, pk):
    contact = get_object_or_404(Contact, pk=pk, owner=request.user)
    if request.method == "POST":
        contact_name = contact.full_name
        contact.delete()
        messages.success(request, f"Contacto '{contact_name}' eliminado exitosamente.")
        return redirect("agenda:contact_list")
    return render(request, "agenda/contact_confirm_delete.html", {"contact": contact})
