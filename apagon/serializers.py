from rest_framework import serializers

from .models import (
    VActualapagon,
    VActualmunapagon,
    VCargaapagon,
    VCircuitosAapagon,
    VCurvaapagon,
    VUltaperapagon,
)


class ApCurvasListSerializer(serializers.ModelSerializer):
    class Meta:
        model = VCurvaapagon
        fields = (
            "bloque",
            "idcircuitop",
            "circuito33",
            "circuitop",
            "apagable",
            "fecha",
            "h0",
            "h1",
            "h2",
            "h3",
            "h4",
            "h5",
            "h6",
            "h7",
            "h8",
            "h9",
            "h10",
            "h11",
            "h12",
            "h13",
            "h14",
            "h15",
            "h16",
            "h17",
            "h18",
            "h19",
            "h20",
            "h21",
            "h22",
            "h23",
        )


class ApCircuitosAListSerializer(serializers.ModelSerializer):
    class Meta:
        model = VCircuitosAapagon
        fields = "__all__"


class ApCargaListSerializer(serializers.ModelSerializer):
    class Meta:
        model = VCargaapagon
        fields = "__all__"


class ApActualListSerializer(serializers.ModelSerializer):
    tiempo = serializers.DurationField(source="tiempo_a")
    total_t = serializers.DurationField(source="t_total")
    mwafectados = serializers.FloatField()

    class Meta:
        model = VActualapagon
        fields = "__all__"


class ApActualmunListSerializer(serializers.ModelSerializer):
    class Meta:
        model = VActualmunapagon
        fields = "__all__"


class ApUltaperListSerializer(serializers.ModelSerializer):
    fechacierre = serializers.DateTimeField(format="%Y-%m-%d %H:%M")

    class Meta:
        model = VUltaperapagon
        fields = "__all__"
