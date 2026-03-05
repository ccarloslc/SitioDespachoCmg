from django.views.generic import TemplateView
from rest_framework.generics import ListAPIView, RetrieveUpdateAPIView

from infodnc.models import Datmicrosa
from infodnc.serializers import DatmicrosaListSerializer, DatmicrosaDetailSerializer


class CombustibleSaListAPIView(ListAPIView):
    queryset = Datmicrosa.objects.all()
    serializer_class = DatmicrosaListSerializer


class CombustibleSaRetrieveUpdateAPIView(RetrieveUpdateAPIView):
    lookup_field = 'fecha'
    queryset = Datmicrosa.objects.all()
    serializer_class = DatmicrosaDetailSerializer


class CombustibleSaTemplateView(TemplateView):
    template_name = 'infodnc/combustible_sa.html'
