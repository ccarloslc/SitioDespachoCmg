from django.contrib.auth.decorators import login_required
from django.urls import path
from django.views.generic import TemplateView

from . import views as v

urlpatterns = [
    path('diario/buscar/', login_required(v.DiarioBuscarView.as_view()), name='diario_buscar'),
    path('diario/listar/', login_required(v.DiarioListarView.as_view()), name='diario_listar'),
    path('diario_crear/', v.diario_crear, name='diario_crear'),
    path('diario_editar/<int:id>/', v.diario_editar, name='diario_editar'),
    path('averias_crear/', v.averias_crear, name='averias_crear'),
    #path('averias/listado/', login_required(v.AveriasPendientesListarView.as_view()), name='averias_listar'),
    path('averias/listado/', login_required(v.AveriasPendientesListAPI.as_view()), name='averias_listar_api'),
    path('averia/detalle/', login_required(v.AveriasDetalleView.as_view()), name='averias_detalle'),
    path('averia/solucionada/detalle/', login_required(v.AveriaSolucionadaDetalleView.as_view()), name='averias_solucionada_detalle'),
    path('averias/buscar/', v.buscar, name='averias_buscar'),
    path('averias/pendientes/', login_required(v.AveriasPendientesListAPI.as_view()), name='averias_listar'),
    path('averias_solucionar/<int:folio>/', v.averias_solucionar, name='averias_solucionar'),
    path('averias/solucionadas/', v.AveriasSolucionadasListAPI.as_view(), name='averias_solucionadas_listar'),
    path('averias_cancelar/<int:folio>/', v.averias_cancelar, name='averias_cancelar'),
    path('averias/canceladas/', v.AveriasCanceladasListAPI.as_view(), name='averias_canceladas_listar'),
    path('opgee/listar/', login_required(v.OperacionesGEETemplateView.as_view()), name='opgee_listar'),
    path('opgee/detalle/', login_required(v.OpGEEDetail.as_view()), name='opgee_detalle'),
]
# URL de la API
urlpatterns += [
    path('averia/pendiente/detalle/<int:folio>/api/', v.AveriaRetrieveAPIView.as_view(), name="averias_detalle_api"),
    path('averia/solucionada/detalle/<int:folio>/api/', v.AveriaSolucionadaRetrieveAPIView.as_view(),name="averias_solucionada_detalle_api"),
    path('gee/listar/api/', v.GEEListAPIView.as_view(), name='gee_listar_api'),
    path('gee/detalle/<int:id>/api/', v.GEERetrieveAPIView.as_view(), name='gee_detalle_api'),
    path('opgee/listar/api/', v.OperacionesGEEListAPIView.as_view(), name='opgee_listar_api'),
    path('opgee/insertar/api/', v.OperacionesGEECreateAPIView.as_view(), name='opgee_crear_api'),
    path('opgee/actualizar/<int:id>/api/', v.OperacionesGEEUpdateAPIView.as_view(), name='opgee_actualizar_api'),
    path('opgee/detalle/<int:id>/api/', login_required(v.OperacionesGEERetrieveAPIView.as_view()), name='opgee_detalle_api'),
]
