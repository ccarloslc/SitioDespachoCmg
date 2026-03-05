from django.contrib.auth.models import User
from rest_framework import serializers

from .models import Datalog, Datalogstamp, Quantity, Source


class UserSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)

    class Meta:
        model = User
        fields = ['id', 'username']


class SourceSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()

    class Meta:
        model = Source
        fields = ['id', 'name']
        depth = 2

    def get_name(self, obj):
        return obj.get_name_display()


class QuantitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Quantity
        fields = ('id', 'name')
        depth = 2


class DataLogListSerializer(serializers.ModelSerializer):
    quantityid = QuantitySerializer()

    class Meta:
        model = Datalog
        fields = ['value', 'quantityid']
        # fields = '__all__'
        # depth = 3


class DataLogstampListSerializer(serializers.ModelSerializer):
    # datalogstamp_datalog = DataLogListSerializer(many=True)
    datalogstamp_datalog = DataLogListSerializer(many=True, read_only=True)
    sourceid = SourceSerializer()

    class Meta:
        model = Datalogstamp
        fields = ['id', 'sourceid', 'timestamputc', 'timestampsourcelt', 'datalogstamp_datalog']
        depth = 3


class DataLogstampDetailSerializer(serializers.ModelSerializer):
    datalogstamp_datalog = DataLogListSerializer(many=True)
    sourceid = SourceSerializer()

    class Meta:
        model = Datalogstamp
        fields = ['id', 'sourceid', 'timestampsourcelt', 'timestamputc', 'datalogstamp_datalog']
        # depth = 3


class DataLogDetailSerializer(serializers.ModelSerializer):
    # datalogstampid = DataLogstampSerializer()
    # id = serializers.CharField(read_only=True)
    # quantityid = QuantitySerializer()

    class Meta:
        model = Datalog
        fields = ['id', 'value', 'datalogstampid', 'quantityid']
        # fields = '__all__'
