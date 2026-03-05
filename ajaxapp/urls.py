from django.urls import path, re_path, include
from django.views.generic import TemplateView

from . import views as v



urlpatterns = [
    # path('diarios/', v.DiarioDatosAjax.as_view(), name='diario_buscar'),
    path('averia/', v.AveriaAjaxBuscarView.as_view(), name='averia_buscar'),
    path('probado/', v.diario_buscar_ajax, name='averia_buscar'),
    path('probado_rf/', v.InicioDatos.as_view(), name='averiarf_buscar'),
    # path('diario/listar_api/', v.InicioListDiario.as_view(), name='diario_listar_api'),
    path('probando/', TemplateView.as_view(template_name='ajaxapp/probando.html'), name='prueba_buscar'),
]


