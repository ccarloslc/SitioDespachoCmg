from django.contrib.auth.decorators import login_required
from django.urls import path

from agenda import views as v

app_name = "agenda"
urlpatterns = [
    path(
        "users_list/",
        login_required(v.contactos),
        name="listausuarios",
    ),
]
