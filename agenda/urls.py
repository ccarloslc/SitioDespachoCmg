from django.contrib.auth.decorators import login_required
from django.urls import path

from agenda import views as v

app_name = "agenda"
urlpatterns = [
    path(
        "",
        login_required(v.contact_list),
        name="contact_list",
    ),
    path(
        "users_list/",
        login_required(v.user_list),
        name="user_list",
    ),
    path(
        "create/",
        login_required(v.contact_create),
        name="contact_create",
    ),
    path(
        "<int:pk>/edit/",
        login_required(v.contact_edit),
        name="contact_edit",
    ),
    path(
        "<int:pk>/delete/",
        login_required(v.contact_delete),
        name="contact_delete",
    ),
]
