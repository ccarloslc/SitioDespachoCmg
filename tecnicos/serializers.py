from datetime import timedelta
from django.contrib.auth.models import User
from rest_framework import serializers

#from ion.models import Datalog, Datalogstamp, Source
from tecnicos.models import Diario, Averias, Lugares, Equipo, EstadoAverias, AveriasSolucionadas, AveriasCanceladas, GEE, OperacionesGEE

from .utils import a_minutos


class UserSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)
    full_name = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ('id', 'username', 'full_name')
    
    def get_full_name(self, obj):
        return f'{obj.first_name} {obj.last_name}'        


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
        datatables_always_serialize = ('folio',)


class AveriaDetailSerializer(serializers.ModelSerializer):
    """Serializador para el detalle de las Averias"""

    class Meta:
        model = Averias
        fields = '__all__'
        datatables_always_serialize = ('folio',)


class AveriaSolucionadaSerializer(serializers.ModelSerializer):
    folio = AveriaSerializer()
    tecnicoguar = UserSerializer()

    class Meta:
        model = AveriasSolucionadas
        fields = '__all__'
        datatables_always_serialize = ('folio',)


class AveriaCanceladaSerializer(serializers.ModelSerializer):
    folio = AveriaSerializer()
    tecnicoguar = UserSerializer()
    fechatg = serializers.DateTimeField(format="%Y-%m-%d %H:%M")

    class Meta:
        model = AveriasCanceladas
        fields = '__all__'
        datatables_always_serialize = ('folio',)


class GEESerializer(serializers.ModelSerializer):
    class Meta:
        model = GEE
        fields = ('idgee',)


class GEEListSerializer(serializers.ModelSerializer):
    class Meta:
        model = GEE
        fields = '__all__'

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep['ECM89'] = self.context['ECM89']
        # rep['ECM540'] = self.context['ECM540']
        return rep


class GEEDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = GEE
        fields = ('idgee',)

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep['energia'] = self.context['ener']
        rep['tiempo'] = self.context['tiempo']
        return rep


class OperacionesGEEListSerializer(serializers.ModelSerializer):
    """Listado de Operaciones de GEE"""

    gee = GEESerializer()
    tipo = serializers.CharField(source='get_tipo_display')
    tecnico = UserSerializer()

    class Meta:
        model = OperacionesGEE
        fields = ('id', 'gee', 'fecha_ini', 'fecha_fin', 'tiempo_trab', 'tipo', 'horametro_ini',
                  'horametro_fin','energ_gen', 'combust_cons', 'combust_exist', 'observaciones', 'supervisor',
                  'tecnico'
                  )


class OperacionesGEECreateSerializer(serializers.ModelSerializer):
    """Serializer de Detalles de las Operaciones de GEE"""
    
    cons_cc_hora_cm89 = 8
    cons_sc_hora_cm89 = 4
    cons_cc_hora_cm540 = 12.99
    cons_energ_cm540 = 0.2196
    cons_sc_hora_cm540 = 10

    class Meta:
        model = OperacionesGEE
        fields = ['gee', 'fecha_ini', 'fecha_fin', 'tipo', 'horametro_fin',
                  'combust_cons', 'metro_cont', 'observaciones', 'supervisor']
                  
                  
    def validate_fecha_ini(self, value):
        rq = self.context.get('request')
        qs = OperacionesGEE.objects.filter(gee=rq.data['gee'])[:2]
        if rq.method == 'POST':
            if qs[0].fecha_ini >= value:
                raise serializers.ValidationError(
                    f'No puede introducir una fecha menor o igual a {qs[0].fecha_ini}, que es la fecha de la operacion anterior')
        if rq.method == 'PUT':
            if qs[1].fecha_ini > value:
                raise serializers.ValidationError(
                    f'No puede introducir una fecha menor que {qs[1].fecha_ini}, que es la fecha de la operacion anterior')
        return value 
        
    
    def validate_horametro_fin(self, value):
        rq = self.context.get('request')
        qs = OperacionesGEE.objects.filter(gee=rq.data['gee'])[:2]
        if rq.method == 'POST':
            if float(qs[0].horametro_fin) >= float(rq.data['horametro_fin']):
                raise serializers.ValidationError(f'Horametro {value} existe o es menor que el anterior')
        elif rq.method == 'PUT':
            if float(qs[1].horametro_fin) > float(rq.data['horametro_fin']):
                raise serializers.ValidationError(f'Horametro {value} es menor que el anterior')                
        return value
        
    
    def validate_metro_cont(self, value):
        rq = self.context.get('request')
        qs = OperacionesGEE.objects.filter(gee=rq.data['gee'])[:2]
        if rq.method == 'POST':
            if float(qs[0].metro_cont) > float(rq.data['metro_cont']):
                raise serializers.ValidationError(f'El metro {value} es menor que el valor anterior')
        elif rq.method == 'PUT':
            if float(qs[1].metro_cont) > float(rq.data['metro_cont']):
                raise serializers.ValidationError(f'El metro {value} es menor que el valor anterior')
        return value                           

    
    def create(self, validated_data):
        anteriorc = OperacionesGEE.objects.order_by('-pk').first()
        anteriorg = OperacionesGEE.objects.filter(gee=validated_data['gee']).first()

        tecnico = User.objects.get(id=self.context['request'].user.id)

        validated_data['horametro_ini'] = anteriorg.horametro_fin

        if str(validated_data['gee']) == 'Denyo 60 kVA':
            validated_data['tiempo_trab'] = validated_data['horametro_fin'] - validated_data['horametro_ini']
            minutos = int(float(validated_data['tiempo_trab']) * 60)

        else:
            minutos = a_minutos(validated_data['horametro_ini'], validated_data['horametro_fin'])
            validated_data['tiempo_trab'] = minutos / 60

        validated_data['fecha_fin'] = validated_data['fecha_ini'] + timedelta(minutes=minutos)

        if validated_data['tipo'] not in ['3', '5']:
            if str(validated_data['gee']) == 'Denyo 60 kVA':
                validated_data['energ_gen'] = ((220 * 47 * 1.73 * 0.9) / 1000) * float(validated_data['tiempo_trab'])
                validated_data['combust_cons'] = round(self.cons_cc_hora_cm89 * validated_data['tiempo_trab'])
            else:
                validated_data['energ_gen'] = validated_data['metro_cont'] - anteriorg.metro_cont
                validated_data['combust_cons'] = round((self.cons_cc_hora_cm540 * validated_data['tiempo_trab']) + (
                    (self.cons_energ_cm540 * float(validated_data['energ_gen']))))
        else:
            validated_data['energ_gen'] = 0
            if str(validated_data['gee']) == 'Denyo 60 kVA':
                validated_data['combust_cons'] = round(self.cons_sc_hora_cm89 * validated_data['tiempo_trab'])
            else:
                validated_data['combust_cons'] = round(self.cons_sc_hora_cm540 * validated_data['tiempo_trab'])
        validated_data['combust_exist'] = float(anteriorc.combust_exist) - float(validated_data['combust_cons'])
        validated_data['tecnico'] = tecnico

        opgee = OperacionesGEE.objects.create(**validated_data)
        return opgee

    def update(self, instance, validated_data):
        # anteriorc = OperacionesGEE.objects.order_by('-pk').first()
        anteriorg = OperacionesGEE.objects.filter(gee=validated_data['gee'])[1]

        if (validated_data['horametro_fin'] != instance.horametro_fin) or (
                validated_data['fecha_ini'] != instance.fecha_ini) or (
                validated_data['tipo'] != instance.tipo) or (
                validated_data['metro_cont'] != instance.metro_cont
        ):

            if str(validated_data['gee']) == 'Denyo 60 kVA':
                validated_data['tiempo_trab'] = validated_data['horametro_fin'] - instance.horametro_ini
                minutos = int(float(validated_data['tiempo_trab']) * 60)
            else:
                minutos = a_minutos(instance.horametro_ini, validated_data['horametro_fin'])
                validated_data['tiempo_trab'] = minutos / 60
            validated_data['fecha_fin'] = instance.fecha_ini + timedelta(minutes=minutos)

            if validated_data['tipo'] not in ['3', '5']:
                if str(validated_data['gee']) == 'Denyo 60 kVA':
                    validated_data['energ_gen'] = ((220 * 47 * 1.73 * 0.9) / 1000) * float(
                        validated_data['tiempo_trab'])
                else:
                    validated_data['energ_gen'] = float(
                        instance.energ_gen) + float(
                        (validated_data['metro_cont'] - instance.metro_cont))
                    validated_data['combust_cons'] = round(
                        (self.cons_cc_hora_cm540 * validated_data['tiempo_trab']) + (
                            (self.cons_energ_cm540 * float(validated_data['energ_gen']))))

            else:
                validated_data['energ_gen'] = instance.energ_gen
                if str(validated_data['gee']) == 'Denyo 60 kVA':
                    validated_data['combust_cons'] = self.cons_sc_hora_cm89 * validated_data['tiempo_trab']
                    validated_data['combust_exist'] = float(instance.combust_exist + instance.combust_cons) - float(
                        validated_data['combust_cons'])
                else:
                    validated_data['combust_cons'] = self.cons_sc_hora_cm540 * validated_data['tiempo_trab']
                    validated_data['combust_exist'] = float(instance.combust_exist + instance.combust_cons) - float(
                        validated_data['combust_cons'])                   
        if validated_data['combust_cons'] != instance.combust_cons:
            validated_data['combust_exist'] = float(instance.combust_exist + instance.combust_cons) - float(
                validated_data['combust_cons'])
                    
        validated_data['tecnico'] = instance.tecnico
        opgee = super(OperacionesGEECreateSerializer, self).update(instance, validated_data)
        return opgee


class OperacionesGEEDetailSerializer(serializers.ModelSerializer):
    """Serializer de Detalles de las Operaciones de GEE"""
    tipo = serializers.CharField(source='get_tipo_display')
    tecnico = UserSerializer()
    gee = GEESerializer()

    class Meta:
        model = OperacionesGEE
        fields = '__all__'