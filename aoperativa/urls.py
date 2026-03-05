from django.contrib.auth.decorators import login_required
from django.urls import path

from aoperativa.api import views as av

from . import views as v

app_name = "aoperativa"
urlpatterns = [

    path(
        "equiposdannados/",
        login_required(v.EquiposDannadosTemplateViews.as_view()),
        name="equiposdannados",
    ),
    path(
        "buscar/equipos_dannados/",
        login_required(v.equipos_dannados),
        name="equipos-dannados",
    ),
    path(
        "buscar/equipo_dannado/",
        login_required(v.equipo_dannado),
        name="equipo-dannado",
    ),
    path("quejas/quejas_tiempos/<int:tiempo>/", v.listado_quejas_tiempos, name='quejas-tiempos'),
    path("quejas/quejas_cantidad_tiempos/", v.quejas_cantidad_tiempos, name='quejas-cantidad-tiempos'),
    path("quejas/quejas_categorias/", v.quejas_categorias, name='quejas-categorias'),
    path("quejas/quejas_categorias/listado/<int:categoria>", v.listado_quejas_categorias, name='listado-quejas-categorias'),
    path("quejas/quejas_detalle/<int:folio>", v.queja_detalle, name='queja-detalle'),
    path("switching/lineasswitching/", login_required(v.LineasSwitchingTemplateView.as_view()), name='lineas-switching'),
]
# urls de la api
urlpatterns += [
    path("equipos/api/", login_required(av.equipos_dannados), name="equipos-api"),
    path(
        "equipo/api/<int:id_equipo>/<int:id_eaequipo>/",
        login_required(av.equipo_dannado),
        name="equipo-api",
    ),
    path("switching/listado/api/", login_required(av.lineas_switshing), name='lineas-switching-api'),
    path("switching/lineaswitchingdespachadores/api/", login_required(av.lineas_switshing_despachadores),
         name='lineas-switching-despachadores-api'),
    path("switching/lineaswitchingposiciones/api/", login_required(av.lineas_switshing_posiciones),
         name='lineas-switching-posiciones-api'),
]
