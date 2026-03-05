"""DespachoCmg URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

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

router = routers.DefaultRouter()
router.register(r"inicio", InicioDiarioDatosAjax, basename="inicio")
router.register(r"diarios", DiarioDatosAjax, basename="diarios")
router.register(r"averias_p", AveriaPendienteDatosAjax, basename="averias_p")
router.register(r"averias_s", AveriaSolucionadaDatosAjax, basename="averias_s")
router.register(r"averias_c", AveriaCanceladaDatosAjax, basename="averias_c")

urlpatterns = [
    path("", include("pages.urls")),
    path("accounts/", include("accounts.urls")),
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
