import datetime as dt

import numpy as np
import pandas as pd
import pytz
from django.db import models
from django.db.models import Case, Count, When, Sum, Value, Window
from django.db.models import CharField, DateTimeField, IntegerField, F, Q
from django.db.models.functions import Trunc
from django.utils import timezone

from django.db import connection
from pprint import pprint
from apagon.utils import drop_duplicate_33


class ApApagonQuerySet(models.QuerySet):
    havana_tz = pytz.timezone("America/Havana")

    def tiempo_con_servicio(self, fechai: timezone.datetime, fechaf: timezone.datetime):
        wf_sumtiempo_a = Window(Sum('tiempo_a'), partition_by='idcircuitop__circuitop')
        ahora = timezone.datetime.now().replace(tzinfo=timezone.utc)

        if ahora < fechaf:
            fechaf = ahora

        case1 = Case(When(fechacierrec__isnull=False,
                          then=(F('fechacierrec') - F('fecharetiroc'))),
                     default=F('fechacierrec') - F('fecharetiroc'),
                     output_field=IntegerField()
                     )
        case2 = Case(When(fechacierrec__isnull=False, then=fechaf - fechai),
                     default=fechaf - fechai,
                     output_field=IntegerField()
                     )
        case3 = Case(When(idcircuitop__circuito33__isnull=True,
                          then=Value("")),
                     default=F('idcircuitop__circuito33'),
                     output_field=CharField()
                     )
                     
        if ahora != fechaf:
            case2 = (case2 + 60000000)
        qs = self.filter((Q(fecharetiro__lte=fechaf)
                          & Q(fecharetiro__gte=fechai))
                         | (Q(fecharetiro__lte=fechai)
                            & Q(fechacierre__gt=fechai))
                         | (Q(fechacierre__isnull=True)
                            & Q(fecharetiro__lt=fechaf))
                         ).annotate(fecharetiroc=Case(When(fecharetiro__lte=fechai,
                                                           then=fechai),
                                                      default=F("fecharetiro"),
                                                      output_field=DateTimeField())
                                    ).annotate(fechacierrec=Case(When(Q(fechacierre__gte=fechaf)
                                                                      | Q(fechacierre__isnull=True),
                                                                      then=fechaf),
                                                                 default=F("fechacierre"),
                                                                 output_field=DateTimeField())
                                               ).annotate(idcircuitop__circuito33=case3)

        return qs.annotate(tiempo_a=(case1 / 60000000)
                           ).annotate(tiempo_t=(case2 / 60000000), sumtiempo_a=wf_sumtiempo_a
                                      ).annotate(tiempo_c=(F('tiempo_t')) - (F('sumtiempo_a'))
                                                 )

    def ap_listado(self, fechai: timezone.datetime):
        fecha_i = timezone.datetime.combine(fechai, timezone.time.min).replace(tzinfo=timezone.utc)
        fecha_f = timezone.datetime.combine(fechai, timezone.time.max).replace(tzinfo=timezone.utc)
        qs = self.select_related('idcircuitop').filter(Q(fecharetiro__range=[fecha_i, fecha_f])
                                                       | Q(fechacierre__range=[fecha_i, fecha_f])
                                                       ).values("idcircuitop__circuito33", "idcircuitop__bloque",
                                                                "idcircuitop__circuitop", "fecharetiro", "fechacierre",
                                                                "mwafectados", "idapagon", "idcircuitop__clientes",
                                                                "idcircuitop__zonaafectada")
        return qs

    def ahora(self):
        fecha = timezone.localtime(timezone.now())
        habana_tz = pytz.timezone("America/Havana")
        fechacerrado = str(fecha.astimezone(habana_tz).date())
        hora = str(fecha.astimezone(habana_tz).hour)
        hora_s = str((dt.timedelta(hours=1) + fecha.astimezone(habana_tz)).hour)
        qs_d = self.select_related('idcircuitop'
                                                  ).filter(Q(fechacierre__isnull=True)
                                                           | Q(fechacierre__date=fechacerrado)
                                                           ).only("idapagon", "idcircuitop__circuito33",
                                                                  "idcircuitop__bloque", "idcircuitop__circuitop",
                                                                  "idcircuitop__clientes", "fecharetiro", "fechacierre",
                                                                  "mwafectados"
                                                                  ).annotate(
            mwafectados_xc=F(f"idcircuitop__vcurvaapagon__h{hora}")
        ).annotate(
            mwafectados_xc_hs=F(f"idcircuitop__vcurvaapagon__h{hora_s}")
        ).values("idcircuitop__circuito33", "idcircuitop__bloque", "idcircuitop__circuitop", "idcircuitop__clientes",
                 "fecharetiro", "fechacierre", "mwafectados", "mwafectados_xc",
                 "mwafectados_xc_hs", "idapagon")

        return qs_d


    def ap_actual_data(self):
        qs_ahora = self.ahora()
        ap_ahora = qs_ahora.filter(fechacierre__isnull=True)
        cli_tot_apag = ap_ahora.aggregate(cli_tot_apag=Sum("idcircuitop__clientes", default=0)
                                          )['cli_tot_apag']
        cli_ciu_apa = ap_ahora.filter(Q(idcircuitop__circuito33=Value('')) |
                                      Q(idcircuitop__circuito33__isnull=True)
                                      ).aggregate(cli_ciu_apa=Sum("idcircuitop__clientes", default=0)
                                                  )['cli_ciu_apa']
        cli_cam_apa = ap_ahora.exclude(Q(idcircuitop__circuito33=Value('')) |
                                       Q(idcircuitop__circuito33__isnull=True)
                                       ).aggregate(cli_cam_apa=Sum("idcircuitop__clientes", default=0)
                                                   )['cli_cam_apa']

        mw_tot_apa = ap_ahora.aggregate(mw_apag=Sum("mwafectados_xc", default=0))['mw_apag']
        mw_ciu_apa = ap_ahora.filter(Q(idcircuitop__circuito33=Value('')) |
                                     Q(idcircuitop__circuito33__isnull=True)).aggregate(
            mw_ciu_apa=Sum("mwafectados_xc", default=0))['mw_ciu_apa']
        mw_cam_apa = ap_ahora.exclude(Q(idcircuitop__circuito33=Value('')) |
                                      Q(idcircuitop__circuito33__isnull=True)).aggregate(
            mw_cam_apa=Sum("mwafectados_xc", default=0))['mw_cam_apa']

        cir_apag = qs_ahora.filter(fechacierre__isnull=True).aggregate(cir_apag=Count("idcircuitop"))['cir_apag']

        data = {
            "cli_apag": cli_tot_apag,
            "cli_ciu_apa": cli_ciu_apa,
            "cli_cam_apa": cli_cam_apa,
            "cir_apag": cir_apag,
            "mwt_xc": mw_tot_apa,
            "mw_ciu_apa": mw_ciu_apa,
            "mw_cam_apa": mw_cam_apa,
        }
        return data
