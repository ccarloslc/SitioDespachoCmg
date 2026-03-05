from django.urls import path, include
from .views import (
    index,
    InicioView,
    acercade

)

urlpatterns = [
    path('index/', index, name='index'),
    path('', InicioView.as_view(), name='inicio'),
    path('acercade/', acercade, name='acercade'),
]
