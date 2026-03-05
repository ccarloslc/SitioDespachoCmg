from django.contrib.auth.models import User
from rest_framework import serializers

from ajaxapp.models import Subestaciones, DescQuantityId
#from perdidas.models import Datobjhor
from ion.models import Datalog, Datalogstamp, Source
from tecnicos.models import Diario, Averias, Lugares,Equipo, EstadoAverias, AveriasSolucionadas, AveriasCanceladas


class UserSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)

    class Meta:
        model = User
        fields = ('id', 'username')


class DiarioSerializer(serializers.ModelSerializer):
    fechatg = serializers.DateTimeField(format='%Y-%m-%d %H:%M')
    usuario = UserSerializer()

    class Meta:
        model = Diario
        fields = ('id', 'usuario', 'observacion', 'fechatg')
        # depth = 1
        # datatables_always_serialize = ('id',)


class LugarSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)

    class Meta:
        model = Lugares
        fields = ('id', 'nombre')


class EquipoSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)

    class Meta:
        model = Equipo
        fields = ('id', 'nombre')



class EstadoSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)

    class Meta:
        model = EstadoAverias
        fields = ('id', 'tipo')


class AveriaSerializer(serializers.ModelSerializer):
    folio = serializers.IntegerField(read_only=True)
    fechatg = serializers.DateTimeField(format="%Y-%m-%d %H:%M")
    lugar = LugarSerializer()
    equipo = EquipoSerializer()
    recepcionadopor = UserSerializer()

    class Meta:
        model = Averias
        fields = '__all__'


class AveriaSolucionadaSerializer(serializers.ModelSerializer):
    folio = AveriaSerializer()
    tecnicoguar = UserSerializer()
    fechasolucion = serializers.DateTimeField(format="%Y-%m-%d %H:%M")

    class Meta:
        model = AveriasSolucionadas
        fields = '__all__'


class AveriaCanceladaSerializer(serializers.ModelSerializer):
    folio = AveriaSerializer()
    tecnicoguar = UserSerializer()
    fechatg = serializers.DateTimeField(format="%Y-%m-%d %H:%M")

    class Meta:
        model = AveriasCanceladas
        fields = '__all__'
        
              
class DescQuantityIdListSerializer(serializers.ModelSerializer):
    class Meta:
        model = DescQuantityId
        fields = (
        'subestacion', 'codigo', 'source_id', 'ia', 'ib', 'ic', 'vab', 'vbc', 'vca', 'p', 'q', 's', 'ine', 'source_idv')


class SubestacionesListSerializer(serializers.ModelSerializer):
    sub_desc = DescQuantityIdListSerializer(read_only=True, many=True)

    class Meta:
        model = Subestaciones
        fields = ('pk', 'nombre', 'id_ion', 'sub_desc')
