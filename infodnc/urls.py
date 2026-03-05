from django.contrib.auth.decorators import login_required
from django.urls import path
from django.views.generic import TemplateView

from . import views as v

urlpatterns = [
    path('despachadores/combustible_sa/', login_required(v.CombustibleSaTemplateView.as_view()), name='combustible_sa'),

]
urlpatterns += [
    path('combustible_sa/api/', login_required(v.CombustibleSaListAPIView.as_view()), name='api-combustible_sa'),
    path('combustible_sa/update/<str:fecha>/api/', login_required(v.CombustibleSaRetrieveUpdateAPIView.as_view()), name='api-combustible_sa-update'),
]
