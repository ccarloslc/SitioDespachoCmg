import datetime as dt
import pandas as pd
from django.db.models import Q
from django.utils import timezone
from rest_framework.decorators import api_view
from rest_framework.response import Response

from ajaxapp.models import DescQuantityId
from ion.models import Datalogstamp


# Create your views here.


@api_view()
def mediciones(request):
    sqlparams = request.query_params

    try:
        fechai = dt.datetime.strptime(sqlparams.get("fechai", ""), "%Y-%m-%d").date()
        fecha_i = dt.datetime.combine(fechai, dt.time.min).replace(tzinfo=timezone.utc)
        fecha_f = dt.datetime.combine(fechai, dt.time.max).replace(tzinfo=timezone.utc)
    except (ValueError, KeyError):
        return Response({"error": "Fecha inválida o no proporcionada"}, status=400)

    try:
        prt = DescQuantityId.objects.get(codigo=sqlparams.get("codigo", ""))
    except (DescQuantityId.DoesNotExist, KeyError):
        return Response({"error": "Código inválido o no proporcionado"}, status=400)

    quantities = (prt.vab, prt.vbc, prt.vca, prt.ia, prt.ib, prt.ic, prt.p, prt.q, prt.ine)
    qs = (
        Datalogstamp.objects
        .select_related("sourceid")
        .filter(
            timestampsourcelt__range=[fecha_i, fecha_f],
            sourceid__in=[prt.source_id, prt.source_idv],
            datalogstamp_datalog__quantityid__in=quantities
        )
        .values(
            "sourceid",
            "sourceid__name",
            "timestampsourcelt",
            "datalogstamp_datalog__value",
            "datalogstamp_datalog__quantityid__id",
            "datalogstamp_datalog__quantityid__name",
        )
    )
    dfqs = pd.DataFrame(qs)

    dfqs.rename(
        columns={
            "sourceid__name": "objetivo",
            "timestampsourcelt": "fecha",
            "datalogstamp_datalog__value": "valor",
            "datalogstamp_datalog__quantityid__id": "idmedicion",
            "datalogstamp_datalog__quantityid__name": "medicion",
        },
        inplace=True,
    )

    # Mapeo de tipos de medición
    type_mapping = {
        prt.ia: 'Ia',
        prt.ib: 'Ib',
        prt.ic: 'Ic',
        prt.p: 'Pa',
        prt.q: 'Pq',
        prt.vab: 'Vab',
        prt.vbc: 'Vbc',
        prt.vca: 'Vca'
    }

    # Filtrar solo las mediciones que nos interesan
    dfqs = dfqs[dfqs['idmedicion'].isin(type_mapping.keys())]
    dfqs['tipo'] = dfqs['idmedicion'].map(type_mapping)

    # Pivotear la tabla
    df_final = dfqs.pivot_table(
        index='fecha',
        columns='tipo',
        values='valor',
        aggfunc='first'
    ).reset_index()

    # Limpieza de datos
    df_final['fecha'] = pd.to_datetime(df_final['fecha'], utc=True)
    df_final = df_final.set_index('fecha').tz_convert("UTC").tz_localize(tz=None)
    df_final.ffill( inplace=True)
    df_final.bfill(inplace=True)

    # Clasificación por periodos
    def get_time_period(hour):
        if 0 <= hour < 6:
            return 'madrugada'
        elif 6 <= hour < 18:
            return 'dia'
        else:
            return 'pico'

    df_final['periodo'] = df_final.index.hour.map(get_time_period)

    # Preparar respuesta
    data = {
        period: df_final[df_final['periodo'] == period]
        .drop(columns=['periodo'])
        .reset_index()
        .to_dict('records')
        for period in ['madrugada', 'dia', 'pico']
    }

    return Response(data)
