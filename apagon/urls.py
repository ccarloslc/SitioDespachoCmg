from django.contrib.auth.decorators import login_required
from django.urls import path
from . import views as v
from apagon.api import views as av


app_name = "apagon"


urlpatterns = [
    path('curvas/', login_required(v.CurvasTemplateView.as_view()), name='curvas'),
    path('circuitosA/', login_required(v.CircuitosATemplateView.as_view()), name='circuitosA'),
    path('carga/', login_required(v.CargaTemplateView.as_view()), name='carga'),
    path('cargaretirada/', login_required(v.cargaretirada), name='cargaretirada'),
    path('actual/', login_required(v.ActualTemplateView.as_view()), name='actual'),
    path('actualmun/', login_required(v.ActualmunTemplateView.as_view()), name='actualmun'),
    path("listado/", login_required(v.ApApagonListadoTemplateView.as_view()), name="listado"),
    path('ultaper/', login_required(v.UltaperTemplateView.as_view()), name='ultaper'),
    path('ordendnc/', login_required(v.orden_dnc), name='orden_dnc'),
    path('estadisticas/turnos/', login_required(v.est_turnos), name='turnos'),
    path('estadisticas/horarios/', login_required(v.est_horarios), name='horarios'),
    path('estadisticas/generales/', login_required(v.est_generales), name='generales'),
    path('estadisticas/resumen_tiempos/', v.tiempo_con_servicio, name='resumen_tiempos'),
    path("planificacion/ap_actual_bloques/", v.ap_actual_bloque, name="ap-actual-bloque"),
    path("planificacion/rotacion_bloques/", v.rotacion_bloques, name="rotacion-bloques"),
    path('planificacion/mes_hb/', v.mes_hb, name='mes-hb'),
    path("actual/switching/", v.AhoraSwitchingTemplateView.as_view(), name="ahora-switchin"),
    path("tiempos/switching/", login_required(v.TiempoAbtoCerradoTemplateView.as_view()), name="tiempoabtocerrado-switching"),
    path("estadisticas/estadisticastiempossw/switching/", v.EstadisticasTiemposSwTemplateView.as_view(), name="estadisticastiempossw"),
]
# urls de la api
urlpatterns += [
    path('curvas/api/', login_required(av.ap_curvas), name='curvas_api'),
    path('circuitosA/api/', login_required(v.CircuitosAListAPIView.as_view()), name='circuitosA_api'),
    path('carga/api/', login_required(v.CargaListAPIView.as_view()), name='carga_api'),
    path('cargaretirada/api/', login_required(av.cargaretirada), name='cargaretirada_api'),
    path('actual/api/', login_required(av.ApActualListAPIView.as_view()), name='actual_api'),
    path('actualmun/api/', login_required(av.ActualmunListAPIView.as_view()), name='actualmun_api'),
    path("listado/api/", login_required(av.ApApagadosListAPIView.as_view()), name="listado_api"),
    path('ultaper/api/', login_required(av.ult_apert), name='ultaper_api'),
    path('estadisticas/turnos/api/', login_required(av.est_turnos), name='turnos_api'),
    path('estadisticas/horarios/api/', login_required(av.est_horarios), name='horarios_api'),
    path("actual/switching/api/", av.ahora_switching, name="ahora-switchin-api"),
    path("actual/switchingcerrados/api/", av.ahora_switching_cerrados, name="ahora-switchincerrados-api"),
    path("tiempos/switching/api/", av.tiempo_abto_cerrado, name="tiempos-switching-api"),
    path("estadisticas/estadisticastiempossw/switching/api/", login_required(av.estadisticas_tiempos_sw), name="estadisticastiempossw-api"),
    
]
