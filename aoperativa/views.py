from django.core.cache import cache
from django.core.exceptions import ObjectDoesNotExist
from django.core.paginator import Paginator
from django.db.models import Count, F, Q, Avg, Min, IntegerField
from django.db.models.expressions import RawSQL
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.generic import TemplateView

from aoperativa.models import Equiposdannados, Quejas, Transformadores, Quejaspendientesolucion


# Create your views here.


class ClientePriorizadoTemplateViews(TemplateView):
    template_name = "aoperativa/afectacion_c_priorizado.html"


class ClientePriorizadoResumenTemplateViews(TemplateView):
    template_name = "aoperativa/afectacion_c_priorizado_resumen.html"


class EquiposDannadosTemplateViews(TemplateView):
    template_name = "aoperativa/api/equiposdannados.html"


def equipos_dannados(request):
    instalacion = request.GET.get("instalacion", "")
    introcidopor = request.GET.get("introcidopor", "")
    numemp = request.GET.get("numemp", "")
    q = (
                Q(numaccion=F("numaccion__numaccion"))
                & Q(id_eadministrativa=F("numaccion__id_eadministrativa"))
        ) & (
                Q(id_equipo=F("id_equipo__id_transformador"))
                & Q(id_eaequipo=F("id_equipo__id_eadministrativa"))
                & Q(causapreeliminar__tipo=5)
        )

    if instalacion:
        q &= Q(instalacion__icontains=instalacion)
    if introcidopor:
        q &= Q(numaccion__introducidapor__nombre__icontains=introcidopor)
    if numemp:
        q &= Q(id_equipo__numemp__icontains=numemp)

    equipos = (
        Equiposdannados.objects.select_related(
            "numaccion",
            "numaccion__introducidapor",
            "id_equipo",
            "informadopor",
            "causapreeliminar",
        )
        .filter(q)
        .values(
            "instalacion",
            "fecha",
            "numaccion",
            "equipo",
            "id_eaequipo",
            "causapreeliminar",
            introducidapor=F("numaccion__introducidapor__nombre"),
            nombre_inf=F("informadopor__nombre"),
            numemp=F("id_equipo__numemp"),
            noserie=F("id_equipo__noserie"),
            id_transformador=F("id_equipo__id_transformador"),
            causapre=F("causapreeliminar__causa"),
        )
    ).order_by("-fecha")

    paginator = Paginator(equipos, 10)
    paginator.__count = 50
    page_num = request.GET.get("page", 1)
    page_obj = paginator.get_page(page_num)

    data = {
        "instalacion": instalacion,
        "introcidopor": introcidopor,
        "numemp": numemp,
        "equipos": page_obj,

    }
    if request.htmx:
        return render(request, "aoperativa/partials/_equipos_dannados.html", data)
    return render(request, "aoperativa/equipos_dannados.html", data)


def equipo_dannado(request):
    id_equipo = request.GET.get("id_equipo", "")
    id_eaequipo = int(request.GET.get("id_eaequipo", ""))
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

    return render(request, "aoperativa/partials/_transf_modal.html", {"transf": equipo})


def listado_quejas_tiempos(request, tiempo):
    qs = (
        Quejas.objects.select_related('sucursal__subordinada').filter(
            Q(tipo__in=(0, 5, 6, 7, 8)) & Q(caract_principal__in=(0, 1))
        )
        .annotate(
            tiempo=RawSQL(
                "DATEDIFF(MINUTE,CAST(CAST(Fecha AS DATE) AS VARCHAR(10)) + ' ' + CAST(CAST(Hora AS TIME) AS VARCHAR(8)) , GETDATE())",
                [],
            ),
            fechahora=RawSQL(
                "CONCAT(CAST(CAST(Fecha AS DATE) AS VARCHAR(10)),' ',CAST(CAST(Hora AS TIME) AS VARCHAR(8)))",
                [],
            ),

        )
        .values("fechahora", 
                "tiempo", 
                "informante", 
                "folio", 
                "descripcion", 
                "fecha",
                "dircalle",
                "dirnumero",
                "direntre1",
                "direntre2",
                "dirbarrio","sucursal__subordinada__nombre")
    )
    q = []
    if tiempo == 1:
        q = qs.filter(Q(tiempo__lte=1440))
    elif tiempo == 2:
        q = qs.filter(Q(tiempo__gt=1440) & Q(tiempo__lte=2880))
    elif tiempo == 3:
        q = qs.filter(Q(tiempo__gt=2880) & Q(tiempo__lte=4320))
    elif tiempo == 4:
        q = qs.filter(Q(tiempo__gt=4320))
    else:
        q = qs
    conteoq = q.count()

    context = {
        "object_list": q,
        "conteo": qs.aggregate(
            menos_24h=Count("folio", filter=Q(tiempo__lte=1440)),
            h24_48=Count("folio", filter=Q(tiempo__gt=1440) & Q(tiempo__lte=2880)),
            h48_72=Count("folio", filter=Q(tiempo__gt=2880) & Q(tiempo__lte=4320)),
            mas_72h=Count("folio", filter=Q(tiempo__gt=4320)),
            total=Count("folio"),
        ),
        "conteoq": conteoq,
    }
    if request.htmx:
        return render(request, "aoperativa/partials/_quejas_tiempos.html", context)
    return render(request, "aoperativa/quejas_tiempos.html", context)


def quejas_cantidad_tiempos(request):
    qs = (
        Quejas.objects.filter(
            Q(tipo__in=(0, 5, 6, 7, 8)) & Q(caract_principal__in=(0, 1))
        )
        .annotate(
            tiempo=RawSQL(
                """DATEDIFF(MINUTE,CAST(CAST(Fecha AS DATE) AS VARCHAR(10)) 
                        + ' ' + CAST(CAST(Hora AS TIME) AS VARCHAR(8)) , GETDATE())""",
                [],
            ),
            fechahora=RawSQL(
                "CONCAT(CAST(CAST(Fecha AS DATE) AS VARCHAR(10)),' ',CAST(CAST(Hora AS TIME) AS VARCHAR(8)))",
                [],
            )
        )
        .aggregate(
            menos_24h=Count("folio", filter=Q(tiempo__lte=1440)),
            h24_48=Count("folio", filter=Q(tiempo__gt=1440) & Q(tiempo__lte=2880)),
            h48_72=Count("folio", filter=Q(tiempo__gt=2880) & Q(tiempo__lte=4320)),
            mas_72h=Count("folio", filter=Q(tiempo__gt=4320)),
            total=Count("folio"),
            min_folio=Min("folio"),
            min_fechahora=Min("fechahora"),
        )
    )
    return JsonResponse(qs)


def quejas_categorias(request):

    qs = (
            Quejas.objects.filter(
                Q(tipo__in=(0, 5, 6, 7, 8)) & Q(caract_principal__in=(0, 1))
            )
            .annotate(
                tiempo=RawSQL(
                    "DATEDIFF(MINUTE,CAST(CAST(Fecha AS DATE) AS VARCHAR(10)) + ' ' + CAST(CAST(Hora AS TIME) AS VARCHAR(8)) , GETDATE())",
                    [],
                ),
                fechahora=RawSQL(
                    "CONCAT(CAST(CAST(Fecha AS DATE) AS VARCHAR(10)),' ',CAST(CAST(Hora AS TIME) AS VARCHAR(8)))",
                    [],
                ),
            )
            .aggregate(
                total=Count("folio", filter=Q(tipo__in=(0, 5, 6, 7, 8), caract_principal__in=(0, 1)),
                            output_field=IntegerField()),
                total_avg=Avg("tiempo", output_field=IntegerField()),
                min_folio_t=Min("folio", output_field=IntegerField()),
                cable_suelo=Count("folio", filter=Q(tipo__in=(0, 7, 8))
                                                  & Q(causaprobable=1)
                                                  & Q(caract_principal=0), output_field=IntegerField()
                                  ),
                tiempo_cs=Avg("tiempo", filter=Q(tipo__in=(0, 7, 8))
                                               & Q(causaprobable=1)
                                               & Q(caract_principal=0), output_field=IntegerField()),

                min_folio_cs=Min("folio", filter=Q(tipo__in=(0, 7, 8))
                                                 & Q(causaprobable=1)
                                                 & Q(caract_principal=0)
                                 ),
                min_fecha_cs=Min("fechahora", filter=Q(tipo__in=(0, 7, 8))
                                                     & Q(causaprobable=1)
                                                     & Q(caract_principal=0)
                                 ),
                pc_cable_suelo=(F("cable_suelo") * 1.0 / F("total") * 1.0) * 100,
                # transf disp

                transf_disp=Count("folio", filter=Q(tipo__in=(0, 7, 8))
                                                  & Q(causaprobable=2)
                                                  & Q(caract_principal=(0))
                                  ),
                tiempo_td=Avg("tiempo", filter=Q(tipo__in=(0, 7, 8))
                                               & Q(causaprobable=2)
                                               & Q(caract_principal=(0)), output_field=IntegerField()),

                min_folio_td=Min("folio", filter=Q(tipo__in=(0, 7, 8))
                                                 & Q(causaprobable=2)
                                                 & Q(caract_principal=(0))
                                 ),
                min_fecha_td=Min("fechahora", filter=Q(tipo__in=(0, 7, 8))
                                                     & Q(causaprobable=2)
                                                     & Q(caract_principal=(0))
                                 ),
                pc_transf_disp=(F("transf_disp") * 1.0 / F("total") * 1.0) * 100,
                # sin servicio
                sin_servicio=Count("folio", filter=Q(tipo__in=(0, 7, 8))
                                                   & Q(causaprobable=3)
                                                   & Q(caract_principal=0)
                                   ),
                tiempo_ss=Avg("tiempo", filter=Q(tipo__in=(0, 7, 8))
                                               & Q(causaprobable=3)
                                               & Q(caract_principal=0), output_field=IntegerField()),

                min_folio_ss=Min("folio", filter=Q(tipo__in=(0, 7, 8))
                                                 & Q(causaprobable=3)
                                                 & Q(caract_principal=0)
                                 ),
                min_fecha_ss=Min("fechahora", filter=Q(tipo__in=(0, 7, 8))
                                                     & Q(causaprobable=3)
                                                     & Q(caract_principal=0)
                                 ),
                pc_sin_servicio=(F("sin_servicio") * 1.0 / F("total") * 1.0) * 100,
                # bajo voltaje
                bajo_voltaje=Count("folio", filter=Q(tipo__in=(0, 7, 8)) & Q(caract_principal=1)),
                tiempo_bv=Avg("tiempo", filter=Q(tipo__in=(0, 7, 8)) & Q(caract_principal=1),
                              output_field=IntegerField()),
                min_folio_bv=Min("folio", filter=Q(tipo__in=(0, 7, 8)) & Q(caract_principal=1)),
                min_fecha_bv=Min("fechahora", filter=Q(tipo__in=(0, 7, 8)) & Q(caract_principal=1)
                                 ),
                pc_bajo_voltaje=(F("bajo_voltaje") * 1.0 / F("total") * 1.0) * 100,
                # otras causas
                otras_causas=Count("folio", filter=Q(tipo__in=(0, 7, 8)) & Q(caract_principal=0) & Q(causaprobable=4)),
                tiempo_oc=Avg("tiempo", filter=Q(tipo__in=(0, 7, 8)) & Q(caract_principal=0) & Q(causaprobable=4),
                              output_field=IntegerField()),
                min_folio_oc=Min("folio", filter=Q(tipo__in=(0, 7, 8)) & Q(caract_principal=0) & Q(causaprobable=4)),
                min_fecha_oc=Min("fechahora",
                                 filter=Q(tipo__in=(0, 7, 8)) & Q(caract_principal=0) & Q(causaprobable=4)),
                pc_otras_causas=(F("otras_causas") * 1.0 / F("total") * 1.0) * 100,
                # visitadas
                visitadas=Count("folio", filter=Q(tipo__in=(5, 6))),
                tiempo_v=Avg("tiempo", filter=Q(tipo__in=(5, 6)), output_field=IntegerField()),
                min_folio_v=Min("folio", filter=Q(tipo__in=(5, 6))),
                min_fecha_v=Min("fechahora", filter=Q(tipo__in=(5, 6))),
                pc_visitadas=(F("visitadas") * 1.0 / F("total") * 1.0) * 100
            ))

    return JsonResponse(qs)


def listado_quejas_categorias(request, categoria):
    q = Q(tipo__in=(0, 7, 8), caract_principal__in=(0, 1))
    if categoria == 1:
        q &= Q(causaprobable=1, caract_principal=0)
    elif categoria == 2:
        q &= Q(causaprobable=2, caract_principal=0)
    elif categoria == 3:
        q &= Q(causaprobable=3, caract_principal=0)
    elif categoria == 4:
        q &= Q(caract_principal=1)
    elif categoria == 5:
        q &= Q(caract_principal=0) & Q(causaprobable=4)
    elif categoria == 6:
        q = Q(tipo__in=(5, 6))
    elif categoria == 0:
        q = Q(tipo__in=(0, 5, 6, 7, 8), caract_principal__in=(0, 1))

    qs = Quejas.objects.select_related('sucursal__subordinada').filter(q).annotate(
        tiempo=RawSQL(
            """DATEDIFF(MINUTE,CAST(CAST(Fecha AS DATE) AS VARCHAR(10)) 
                    + ' ' + CAST(CAST(Hora AS TIME) AS VARCHAR(8)) , GETDATE())""",
            [],
        ),
        fechahora=RawSQL(
            "CONCAT(CAST(CAST(Fecha AS DATE) AS VARCHAR(10)),' ',CAST(CAST(Hora AS TIME) AS VARCHAR(8)))",
            [],
        ),

    )
    context = {
        'object_list': qs.values('folio', 
                'fechahora', 
                'informante',
                'descripcion',
                "dircalle",
                "dirnumero",
                "direntre1",
                "direntre2", 
                'tiempo',
                'sucursal__subordinada__nombre'),
        "conteoq": qs.filter(q).count(),
    }
    if request.htmx:
        return render(request, "aoperativa/partials/_quejas_tiempos.html", context)
    return render(request, "aoperativa/quejas_tiempos.html", {})


def queja_detalle(request, folio):
    qs = (
        Quejas.objects.select_related('sucursal__subordinada').annotate(
            n_subordinada=F('sucursal__subordinada__nombre')
        ).filter(folio=folio, caract_principal__in=(0, 1))
        .order_by("fecha")
        .last()
    )
    try:
        qs_pend = Quejaspendientesolucion.objects.get(folio=qs.folio)
    except ObjectDoesNotExist:
        qs_pend = None

    context = {
        "queja": qs,
        "qs_pend": qs_pend,
    }
    if request.htmx:
        return render(
            request, "aoperativa/partials/_queja_detalle.html", context=context
        )
    return render(request, "aoperativa/quejas_tiempos.html")


class LineasSwitchingTemplateView(TemplateView):
    template_name = 'aoperativa/api/lineas_switching.html'