import pytz
from django.contrib.auth.models import User
from rest_framework import serializers
from rest_framework.reverse import reverse

from .models import Datmicrosa


class UserSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)

    class Meta:
        model = User
        fields = ['id', 'username']


class DatmicrosaListSerializer(serializers.ModelSerializer):
    fecha = serializers.DateTimeField(default_timezone=pytz.timezone('UTC'))

    class Meta:
        model = Datmicrosa
        fields = ['idsa', 'fecha', 'cons_diesel']


class DatmicrosaDetailSerializer(serializers.ModelSerializer):
    fecha = serializers.DateTimeField(default_timezone=pytz.timezone('UTC'))

    class Meta:
        model = Datmicrosa
        fields = ['idsa', 'fecha', 'cons_diesel', 'hora_max', 'max_dem']
