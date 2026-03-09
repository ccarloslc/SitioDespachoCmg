from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from rest_framework import routers

from ajaxapp.views import (
    AveriaCanceladaDatosAjax,
    AveriaPendienteDatosAjax,
    AveriaSolucionadaDatosAjax,
    DiarioDatosAjax,
    InicioDiarioDatosAjax,
)

from .api import api

router = routers.DefaultRouter()
router.register(r"inicio", InicioDiarioDatosAjax, basename="inicio")
router.register(r"diarios", DiarioDatosAjax, basename="diarios")
router.register(r"averias_p", AveriaPendienteDatosAjax, basename="averias_p")
router.register(r"averias_s", AveriaSolucionadaDatosAjax, basename="averias_s")
router.register(r"averias_c", AveriaCanceladaDatosAjax, basename="averias_c")

urlpatterns = [
    path("", include("pages.urls")),
    path("accounts/", include("accounts.urls")),
    path(
        "agenda/",
        include("agenda.urls"),
    ),
    path("api/v1/", api.urls),
    path("aoperativa/", include("aoperativa.urls")),
    path("apagon/", include("apagon.urls")),
    path("busqueda/", include("ajaxapp.urls")),
    path("informacion_dnc/", include("infodnc.urls")),
    path("ion/", include("ion.urls")),
    # path('perdidas/', include('perdidas.urls')),
    path("tecnicos/", include("tecnicos.urls")),
    path("admin/", admin.site.urls),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns += [
    path("api/", include(router.urls)),
]
