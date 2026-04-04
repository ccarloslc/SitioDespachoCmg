from django.shortcuts import render

from agenda.models import Contact


# Create your views here.
def contactos(request):
    contacto_list = Contact.objects.all()

    return render(request, "agenda/agenda.html", {"contacto_list": contacto_list})
