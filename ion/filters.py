import django_filters
from django_filters import rest_framework as filters

from ajaxapp.models import DescQuantityId
from .models import Datalogstamp


class DatalogstampFilter(filters.FilterSet):
    # dia = django_filters.DateFilter(field_name='timestampsourcelt', lookup_expr='day')
    # mes = django_filters.NumberFilter(field_name='timestampsourcelt', lookup_expr='month')
    # anio = django_filters.DateFilter(field_name='timestampsourcelt', lookup_expr='year')
    fecha = django_filters.DateTimeFilter(field_name='timestampsourcelt')
    objetivo = django_filters.ChoiceFilter(field_name='sourceid', )

    class Meta:
        model = Datalogstamp
        fields = ['fecha', 'objetivo']
        # exclude=['fields']


class DescQuantityIdFilter(filters.FilterSet):
    id_sub = django_filters.NumberFilter(field_name='subestacion')

    class Meta:
        model = DescQuantityId
        fields = ['id_sub']
