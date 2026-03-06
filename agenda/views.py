from django.shortcuts import render


# Create your views here.
def contactos(request):
    contacto_list = {
        "contacto1": "Contacto1",
        "contacto2": "Contacto2",
    }
    return render(request, "agenda/agenda.html", {"contacto_list": contacto_list})
