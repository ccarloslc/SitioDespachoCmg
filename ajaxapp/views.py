from django.contrib.auth import get_user_model
from django.http import JsonResponse
from django.shortcuts import render
from django.views.generic import ListView
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from ajaxapp.serializers import DiarioSerializer, AveriaSerializer, AveriaSolucionadaSerializer, \
    AveriaCanceladaSerializer
from tecnicos.models import Diario, Averias, AveriasSolucionadas, AveriasCanceladas

User = get_user_model()


# class DiarioAjaxBuscarView(APIView):
#
#     def get(self, request, format=None):
#         if request.is_ajax():
#             busqueda = request.GET.get('texto-buscado')
#         else:
#             busqueda = ''
#         diarios = Diario.objeto.busquedas(busqueda)
#         serializer = DiarioSerializer(diarios, many=True)
#         return JsonResponse(serializer.data, safe=False)

class DiarioAjaxBuscarView(ListView):

    def get(self, request, *args, **kwargs):
        if request.is_ajax():
            busqueda = request.GET.get('texto-buscado')
        else:
            busqueda = ''
        diarios = Diario.objeto.busquedas(busqueda)[:25]
        context = {
            'diarios': diarios,
        }
        return render('ajaxapp/diario_busqueda.html', context)


class AveriaAjaxBuscarView(APIView):

    def get(self, request, format=None):
        if request.is_ajax():
            busqueda = request.GET.get('texto-buscado')
        else:
            busqueda = ''
        averias = Averias.objetos.busquedas(busqueda)
        # data = serializers.serialize('json', averias)

        context = {
            'averias': averias,
            # 'data': data
        }
        # return render_to_response('ajaxapp/averias_busqueda.html', context)
        return Response(context)


def diario_buscar_ajax(request):
    if request.is_ajax():
        busqueda = request.GET.get('texto-buscado', '')
        diarios = Diario.objects.filter(observacion__icontains=busqueda)
        result = [{'nombre': diario.usuario.username,
                   'descripcion': diario.observacion,
                   'fecha': str(diario.fechatg)} for diario in diarios]
    else:
        busqueda = ''
        data_json = 'fail'
    mimetype = "application/json"
    return JsonResponse(result, safe=False)


class InicioDatos(APIView):
    queryset = Averias.objects.all()

    def get(self, request, format=None):
        diarios = Diario.objeto.ultimos_dias(4)
        serializer = DiarioSerializer(diarios, many=True)
        datos = {
            'c_av': self.queryset.count(),
            'c_avp': self.queryset.filter(estado=1).count(),
            'c_avs': self.queryset.filter(estado=2).count(),
            'c_avc': self.queryset.filter(estado=3).count(),
            # 'diarios': serializer.data
        }
        return Response(datos)


# class DiarioDatosAjax(APIView):
#     queryset = Diario.objects.all()
#
#     def get(self, request, format=None):
#         diarios = Diario.objeto.ultimos_dias(365)[:1000]
#         serializer = DiarioSerializer(diarios, many=True)
#         data = {'data': serializer.data}
#         return Response(data)

class InicioDiarioDatosAjax(viewsets.ReadOnlyModelViewSet):
    queryset = Diario.objeto.ultimos_dias(4)
    serializer_class = DiarioSerializer
    permission_classes = (IsAuthenticated,)


class DiarioDatosAjax(viewsets.ReadOnlyModelViewSet):
    queryset = Diario.objects.all()
    serializer_class = DiarioSerializer
    permission_classes = (IsAuthenticated,)


class AveriaPendienteDatosAjax(viewsets.ReadOnlyModelViewSet):
    queryset = Averias.objects.filter(estado=1)
    serializer_class = AveriaSerializer
    permission_classes = (IsAuthenticated,)


class AveriaSolucionadaDatosAjax(viewsets.ReadOnlyModelViewSet):
    queryset = AveriasSolucionadas.objects.all()
    serializer_class = AveriaSolucionadaSerializer
    permission_classes = (IsAuthenticated,)


class AveriaCanceladaDatosAjax(viewsets.ReadOnlyModelViewSet):
    queryset = AveriasCanceladas.objects.all()
    serializer_class = AveriaCanceladaSerializer
    permission_classes = (IsAuthenticated,)

# class InicioListDiario(ListAPIView):
#     lookup_field = 'id'
#     queryset = Diario.objeto.ultimos_dias(4)
#     serializer_class = DiarioSerializer
#     permission_classes = (IsAuthenticated,)

# class InicioListDiario(ListAPIView):
#
#     def get(self, request, *args, **kwargs):
#         diarios = Diario.objeto.ultimos_dias(4)
#         serializer = DiarioSerializer(diarios, many=True)
#         return JsonResponse(serializer.data, safe=False)

# permission_classes = (IsAuthenticated,)
