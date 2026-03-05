from django.db.models import (
    F,
    Q,
)
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response

from aoperativa.models import (
    Equiposdannados,
    Transformadores,
    Lineasswitching,
    Personal,
    Posicionesswitching
)
from .serializers import (
    EquiposDannadosSerializer,
    TransformadorSerializer,
)




@api_view()
def equipos_dannados(request):
    params = request.query_params
    if params:
        equipos = (
            Equiposdannados.objects.select_related(
                "numaccion", "numaccion__introducidapor", "id_equipo", "informadopor"
            )
            .filter(
                (
                    Q(numaccion=F("numaccion__numaccion"))
                    & Q(id_eadministrativa=F("numaccion__id_eadministrativa"))
                )
                & (
                    Q(id_equipo=F("id_equipo__id_transformador"))
                    & Q(id_eaequipo=F("id_equipo__id_eadministrativa"))
                )
                & Q(instalacion=params["instalacion"])
            )
            .only(
                "numaccion__introducidapor__nombre",
                "informadopor__nombre",
                "id_equipo__numemp",
                "id_equipo__noserie",
                "instalacion",
                "fecha",
                "numaccion",
                "equipo",
                "id_eaequipo",
            )
        )
    else:
        equipos = (
            Equiposdannados.objects.select_related(
                "numaccion", "numaccion__introducidapor", "id_equipo", "informadopor"
            )
            .filter(
                (
                    Q(numaccion=F("numaccion__numaccion"))
                    & Q(id_eadministrativa=F("numaccion__id_eadministrativa"))
                )
                & (
                    Q(id_equipo=F("id_equipo__id_transformador"))
                    & Q(id_eaequipo=F("id_equipo__id_eadministrativa"))
                )
            )
            .only(
                "numaccion__introducidapor__nombre",
                "informadopor__nombre",
                "id_equipo__numemp",
                "id_equipo__noserie",
                "instalacion",
                "fecha",
                "numaccion",
                "equipo",
                "id_eaequipo",
            )
            .order_by("-fecha")[:15]
        )
    serialiser = EquiposDannadosSerializer(equipos, many=True)
    return Response(serialiser.data)


@api_view()
def equipo_dannado(request, id_equipo, id_eaequipo):
    transformador = Transformadores.objects.select_related(
        "id_capacidad", "id_fabricante", "id_grupovoltaje"
    ).only(
        "id_capacidad__capacidad",
        "id_fabricante__nombre",
        "id_grupovoltaje__tprimaria1",
        "id_grupovoltaje__tprimaria2",
        "id_grupovoltaje__tsecundaria1",
        "id_grupovoltaje__tsecundaria2",
        "id_grupovoltaje__monofasico",
        "numemp",
        "noserie",
        "posicionbanco",
        "fase",
        "codigo",
    )
    equipo = get_object_or_404(
        transformador, id_transformador=id_equipo, id_eadministrativa=id_eaequipo
    )
    serialiser = TransformadorSerializer(equipo)
    return Response(serialiser.data)


def lineas_switshing(request):
    fechai = request.GET.get("fechai", '2025-06-06')
    fechaf = request.GET.get("fechaf", '2025-06-06')
    ltachada = request.GET.get("ltachada", None)
    bestado = request.GET.get("bestado", None)
    btipo = request.GET.get("btipo", None)
    despachador = request.GET.get("despachador", None)
    posicion = request.GET.get("posicion", None)
    if ltachada in ['', None]:
        ltachada = 0
    if bestado in ['', None]:
        bestado = [0, 1]
    if btipo in ['', None]:
        btipo = [0, 13]
    if despachador in ['', '0', None]:
        qs_persona = Personal.objects.filter(id_grupo__in=(4, 18)).values_list('id_persona')
        despachador=[x[0] for x in qs_persona if x is not None]
    if posicion in ['', '0', None]:
        qs_posicion = Posicionesswitching.objects.all().values_list('id_posicion')
        posicion=[x[0] for x in qs_posicion if x is not None]

    data = Lineasswitching.ls_manager.lineas_switching(fechai=fechai,
                                                       fechaf=fechaf,
                                                       ltachada=ltachada,
                                                       bestado=bestado,
                                                       btipo=btipo,
                                                       despachador=despachador,
                                                       posicion=posicion,
                                                       )
    
    return JsonResponse({'data': data})


def lineas_switshing_despachadores(request):
    fechai = request.GET.get("fechai")
    fechaf = request.GET.get("fechaf")
    lsd=Lineasswitching.ls_manager.lineas_switching_despachadores(fechai=fechai,fechaf=fechaf)
    return JsonResponse({'data':lsd})


def lineas_switshing_posiciones(request):
    fechai = request.GET.get("fechai")
    fechaf = request.GET.get("fechaf")
    lsp=Lineasswitching.ls_manager.lineas_switching_posiciones(fechai=fechai,fechaf=fechaf)
    return JsonResponse({'data':lsp})