from rest_framework import serializers

from aoperativa.models import Equiposdannados, Transformadores


class EquiposDannadosSerializer(serializers.ModelSerializer):
    introducidopor = serializers.CharField(source="numaccion.introducidapor.nombre")
    informadopor = serializers.CharField(source="informadopor.nombre")
    numemp = serializers.CharField(source="id_equipo.numemp")
    noserie = serializers.CharField(source="id_equipo.noserie")

    class Meta:
        model = Equiposdannados
        fields = [
            "numaccion",
            "equipo",
            "instalacion",
            "fecha",
            "introducidopor",
            "id_equipo",
            "numemp",
            "noserie",
            "informadopor",
            "id_eaequipo",
        ]


class EquipoDannadoSerializer(serializers.ModelSerializer):
    introducidopor = serializers.CharField(source="numaccion.introducidapor.nombre")

    class Meta:
        model = Equiposdannados
        fields = ["numaccion", "equipo", "instalacion", "fecha", "introducidopor"]


class TransformadorSerializer(serializers.ModelSerializer):
    capacidad = serializers.CharField(source="id_capacidad.capacidad")
    fabricante = serializers.CharField(source="id_fabricante.nombre")
    grupotp1 = serializers.CharField(source="id_grupovoltaje.tprimaria1")
    grupotp2 = serializers.CharField(source="id_grupovoltaje.tprimaria2")
    grupots1 = serializers.CharField(source="id_grupovoltaje.tsecundaria1")
    grupots2 = serializers.CharField(source="id_grupovoltaje.tsecundaria2")
    grupotm = serializers.CharField(source="id_grupovoltaje.monofasico")

    class Meta:
        model = Transformadores
        fields = [
            "capacidad",
            "numemp",
            "noserie",
            "fase",
            "fabricante",
            "posicionbanco",
            "grupotp1",
            "grupotp2",
            "grupots1",
            "grupots2",
            "grupotm",
            "codigo",
        ]
