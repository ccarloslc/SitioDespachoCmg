from django.contrib.auth.decorators import login_required
from django.urls import path
from django.views.generic import TemplateView

from . import views as v
from .api import views as va

app_name = "ion"

urlpatterns = [
    path('api/perdidas/demandas/', login_required(v.DatosSlegalView.as_view()), name='api-slegal'),
    path('perdidas/s-legal/', login_required(TemplateView.as_view(template_name='ion/S_legal.html')), name='s-legal'),
    path('perdidas/s_legal/', login_required(v.SLegalTemplateView.as_view()), name='s_legal'),
    path('perdidas/lecturas/', login_required(v.LecturasIONAPITemplateView.as_view()), name='ion_lecturas'),
    path('perdidas/mediciones/', login_required(v.MedicionesAPITemplateView.as_view()), name='ion_mediciones'),
    path('perdidas/tensiones/', login_required(v.PromTensionesAPITemplateView.as_view()), name='ion_tensiones'),
]
# urls de la api
urlpatterns += [
    path('datalogstamp/api/', login_required(v.DatalogStampListAPIView.as_view()), name='datalogstamp_listview_api'),
    path('datalog/api/', login_required(v.DatalogListAPIView.as_view()), name='datalog_listview_api'),
    path('datalogstamp/<int:id>/detalle/api/', login_required(v.DatalogstampRetrieveAPIView.as_view()),
         name='datalogstamp_detalle_api'),
    path('datalog/<int:id>/detalle/api/', login_required(v.DatalogRetrieveAPIView.as_view()),
         name='datalog_detalle_api'),
    path('s_legal/api/', login_required(v.SLegalAPIView.as_view()), name='s_legal-api'),
    path('perdidas/factorpmp/', login_required(v.DatosFactorPmpViewCmg1.as_view()), name='facto-pmp'),
    path('perdidas/factorp/', login_required(v.DatosFactorPmpView.as_view()), name='facto-p'),
    path('subestaciones/api/', login_required(v.listar_subestaciones), name='sub-api'),
    path('desc_q/api/', login_required(v.listar_desconectivos), name='desc-q-api'),
    path('totalizador/api/', login_required(v.TotalizadoresAPIView.as_view()), name='totalizaror-api'),
    path('lecturas/api/', login_required(v.LecturasIONAPIView.as_view()), name='lecturas'),
    path('mediciones/api/', login_required(va.mediciones), name='mediciones-api'),
    path('tensiones/api/', login_required(v.tensiones), name='tensiones-api'),
]
