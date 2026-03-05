from rest_framework import serializers

from apagon.models import VActualapagon


class ApActualSerializer(serializers.Serializer):
    mw = serializers.CharField()
    idapagon = serializers.IntegerField()
    idcircuitop__circuito33 = serializers.CharField()
    idcircuitop__circuitop = serializers.CharField()
    idcircuitop__bloque = serializers.IntegerField()
    fecharetiro = serializers.DateTimeField(format="%Y-%m-%d %H:%M")
    fechacierre = serializers.DateTimeField(format="%Y-%m-%d %H:%M")
