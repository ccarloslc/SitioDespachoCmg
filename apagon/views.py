import datetime as dt
import zoneinfo
import pandas as pd
import numpy as np
import sqlalchemy
from django.contrib.auth.decorators import login_required
from django.db import connection, connections
from django.db.models import Sum, Count, F
from django.utils import timezone
from django.shortcuts import render
from django.views.generic import TemplateView
from rest_framework.generics import ListAPIView
from .serializers import ApCurvasListSerializer, ApCircuitosAListSerializer, ApCargaListSerializer, ApActualListSerializer, ApActualmunListSerializer
from .models import ApCircuitos, VCurvaapagon, VCircuitosAapagon, VCargaapagon, VActualapagon, VActualmunapagon, ApOrdenesdnc, ApApagon, ApRotacionorden, VUltaperapagon
from .utils import conn, eliminar_duplicados_33, split_daterange
from .utils import conn

class CurvasListAPIView(ListAPIView):
    queryset = VCurvaapagon.objects.filter(apagable=True)
    serializer_class = ApCurvasListSerializer
    

class CurvasTemplateView(TemplateView):
    template_name = 'apagon/curvas.html'


class CircuitosAListAPIView(ListAPIView):
    queryset = VCircuitosAapagon.objects.exclude(circuitop=0)
    serializer_class = ApCircuitosAListSerializer


class CargaListAPIView(ListAPIView):
    queryset = VCargaapagon.objects.all()
    serializer_class = ApCargaListSerializer


class CircuitosATemplateView(TemplateView):
    template_name = 'apagon/circuitosA.html'


class CargaTemplateView(TemplateView):
    template_name = 'apagon/carga.html'
    
    
class ActualListAPIView(ListAPIView):
    queryset = VActualapagon.objects.all()
    serializer_class = ApActualListSerializer
    
class ActualTemplateView(TemplateView):
    template_name = 'apagon/actual.html'
    
    
class ActualmunTemplateView(TemplateView):
    template_name = 'apagon/actualmun.html'
    

class ApApagonListadoTemplateView(TemplateView):
    template_name = "apagon/listado.html"
    

def orden_dnc(request):
    fecha = request.GET.get('fecha', str(timezone.localtime(timezone.now()).date()))
    havana_tz = zoneinfo.ZoneInfo("America/Havana")
    dts = timezone.localtime(timezone.now()).utcoffset().total_seconds()
    fechai = dt.datetime.strptime(fecha, '%Y-%m-%d').date()
    fecha_i = dt.datetime.combine(fechai, dt.time.min).replace(tzinfo=havana_tz) + dt.timedelta(seconds=dts)
    fecha_f = dt.datetime.combine(fechai, dt.time.max).replace(tzinfo=havana_tz) + dt.timedelta(seconds=dts)
    qs = ApOrdenesdnc.objects.select_related('id_usuario').values('fecha',
                                                                  'id_usuario__nombre',
                                                                  'accion', 'mw',
                                                                  'total_mw').filter(fecha__range=[fecha_i, fecha_f])
    data = {"result": qs}
    if request.htmx:
        return render(request, 'apagon/partials/_orden_dnc.html', context=data)
    return render(request, 'apagon/orden_dnc.html', context=data)


class UltaperTemplateView(TemplateView):
    template_name = 'apagon/ultaper.html'


def est_turnos(request):
    fechai = request.GET.get('fecha', str(dt.datetime.now().date()))
    fecha = fechai.split('-')
    fecha_i = '-'.join(fecha[::-1])
    query: str = sqlalchemy.text("exec sp_Web_ListarApagonTurnos33kv @FechaI=:fecha_i")
    df = pd.read_sql_query(sql=query, con=conn(), params={"fecha_i": fecha_i})
    if len(df) > 0:
        mask_ciudad = df['Circuito33'] == ""
        df_ciudad = df.loc[mask_ciudad]
        df_campo = df.loc[~mask_ciudad]

        choises = [df_campo['CircuitoP'], df_campo['CircuitoP'],
                   df_campo['CircuitoP'], df_campo['CircuitoP'],
                   df_campo['CircuitoP'], df_campo['CircuitoP']]
        conditions = [df_campo['CircuitoP'] == 'Sola   D409', df_campo['CircuitoP'] == 'Minas 1   M562',
                      df_campo['CircuitoP'] == 'Senado  D404', df_campo['CircuitoP'] == 'Imias Y545',
                      df_campo['CircuitoP'] == 'La Jagua  D1069', df_campo['CircuitoP'] == "Ignacio Y-349"]

        df_campo.loc[:, ('Circuito33',)] = np.select(conditions, choises, df_campo['Circuito33'])

        df_campo = df_campo.sort_values('T01', ascending=False).drop_duplicates('Circuito33')
        results = {
            'campo': df_campo[['Bloque', 'Circuito33', 'T01', 'T02', 'T03', 'T04']].to_dict('records'),
            'ciudad': df_ciudad[['Bloque', 'CircuitoP', 'T01', 'T02', 'T03', 'T04']].to_dict('records'),
        }
    else:
        results = {}
    return render(request, 'apagon/est_turnos.html', context=results)

def est_horarios(request):
    fechai = request.GET.get('fecha', str(dt.datetime.now().date()))
    fecha = fechai.split('-')
    fecha_i = '-'.join(fecha[::-1])
    query: str = sqlalchemy.text("exec sp_Web_ListarApagonHorarios @FechaI=:fecha_i")
    df = pd.read_sql_query(sql=query, con=conn(), params={"fecha_i": fecha_i})
    if len(df) > 0:
        mask_ciudad = df['Circuito33'] == ""
        df_ciudad = df.loc[mask_ciudad]
        df_campo = df.loc[~mask_ciudad]

        choises = [df_campo['CircuitoP'], df_campo['CircuitoP'],
                   df_campo['CircuitoP'], df_campo['CircuitoP'],
                   df_campo['CircuitoP'], df_campo['CircuitoP']]
        conditions = [df_campo['CircuitoP'] == 'Sola   D409', df_campo['CircuitoP'] == 'Minas 1   M562',
                      df_campo['CircuitoP'] == 'Senado  D404', df_campo['CircuitoP'] == 'Imias Y545',
                      df_campo['CircuitoP'] == 'La Jagua  D1069', df_campo['CircuitoP'] == "Ignacio Y-349"]

        df_campo.loc[:, ('Circuito33',)] = np.select(conditions, choises, df_campo['Circuito33'])

        df_campo = df_campo.sort_values('T01', ascending=False).drop_duplicates('Circuito33')
        results = {
            'campo': df_campo[['Bloque', 'Circuito33', 'T01', 'T02', 'T03', 'T04', 'T05', 'T06', 'T07', 'T0T']].to_dict(
                'records'),
            'ciudad': df_ciudad[
                ['Bloque', 'CircuitoP', 'T01', 'T02', 'T03', 'T04', 'T05', 'T06', 'T07', 'T0T']].to_dict(
                'records'),
        }
    else:
        results = {}
    return render(request, 'apagon/est_horarios.html', context=results)


def est_generales(request):
    rfecha = request.GET.get('rfecha', f'{str(dt.datetime.now().date())} -- {str(dt.datetime.now().date())}')
    fechai, fechaf = rfecha.split(' -- ')
    fechai = fechai.split('-')
    fechaf = fechaf.split('-')
    fecha_i = '-'.join(fechai[::-1])
    fecha_f = '-'.join(fechaf[::-1])

    query: str = sqlalchemy.text("exec sp_Web_ListarApagonEst @FechaI=:fecha_i,@FechaF=:fecha_f")
    df = pd.read_sql_query(sql=query, con=conn(), params={"fecha_i": fecha_i, "fecha_f": fecha_f})
    if len(df) > 0:
        mask_ciudad = df['Circuito33'] == ""
        df_ciudad = df.loc[mask_ciudad]
        df_campo = df.loc[~mask_ciudad]

        choises = [df_campo['CircuitoP'], df_campo['CircuitoP'],
                   df_campo['CircuitoP'], df_campo['CircuitoP'],
                   df_campo['CircuitoP'], df_campo['CircuitoP']]
        conditions = [df_campo['CircuitoP'] == 'Sola   D409', df_campo['CircuitoP'] == 'Minas 1   M562',
                      df_campo['CircuitoP'] == 'Senado  D404', df_campo['CircuitoP'] == 'Imias Y545',
                      df_campo['CircuitoP'] == 'La Jagua  D1069', df_campo['CircuitoP'] == "Ignacio Y-349"]

        df_campo.loc[:, ('Circuito33',)] = np.select(conditions, choises, df_campo['Circuito33'])

        df_campo = df_campo.sort_values('TpoTotalM', ascending=False).drop_duplicates('Circuito33')
        results = {
            'campo': df_campo[
                ['Bloque', 'Circuito33', 'CircuitoP', 'Clientes', 'TpoTotalM', 'TpoTotalDM', 'TpoMaxM',
                 'TpoMinM']].to_dict(
                'records'),
            'ciudad': df_ciudad[
                ['Bloque', 'Circuito33', 'CircuitoP', 'Clientes', 'TpoTotalM', 'TpoTotalDM', 'TpoMaxM',
                 'TpoMinM']].to_dict(
                'records'),
        }
    else:
        results = {}
    return render(request, 'apagon/est_generales.html', context=results)


def cargaretirada(request):
    fechai = request.GET.get('fecha', str(dt.datetime.now().date()))
    fecha = fechai.split('-')
    fecha_i = '-'.join(fecha[::-1])
    query1: str = sqlalchemy.text("exec sp_Web_ListarApagonCargaRet @FechaI=:fecha_i")
    query2: str = sqlalchemy.text("exec sp_Web_ListarApagonCargaRetDAF @FechaI=:fecha_i")
    df1 = pd.read_sql_query(sql=query1, con=conn(), params={"fecha_i": fecha_i})
    df1 = df1.rename(columns={'CodigoSUB': 'codigo'})
    df1_t = df1.sum()
    df1_t['codigo'] = "Total Deficit"
    df2 = pd.read_sql_query(sql=query2, con=conn(), params={"fecha_i": fecha_i})
    df2 = df2.rename(columns={'TotalD': 'codigo'})
    df2_t = df2.sum()
    df2_t['codigo'] = "Total DAF + DAV"
    df1['id'] = np.arange(df1.shape[0]) + 1
    df12_t = pd.concat([df1_t, df2_t], axis=1).T.sum()
    df12_t['codigo'] = "Total"

    data = {
        'cargaret': df1.to_dict(orient='records'),
        'tdef': df1_t,
        'tdaf': df2_t,
        'total': df12_t,
    }
    return render(request, 'apagon/cargaretirada.html', context=data)


@login_required()
def tiempo_con_servicio(request):
    rfecha = request.GET.get('rfecha', f'{str(dt.datetime.now().date())} -- {str(dt.datetime.now().date())}')
    p_fechai, p_fechaf = rfecha.split(' -- ')

    fechai = timezone.datetime.strptime(p_fechai, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    fechaf = timezone.datetime.combine(timezone.datetime.strptime(
        p_fechaf, "%Y-%m-%d"), dt.time.max, tzinfo=timezone.utc)

    qs = ApApagon.objects.tiempo_con_servicio(fechai=fechai,
                                              fechaf=fechaf).values('tiempo_a', 'tiempo_t', 'tiempo_c', 
                                                                    'sumtiempo_a', 'fechacierre',
                                                                    circuito33=F('idcircuitop__circuito33'),
                                                                    circuitop=F('idcircuitop__circuitop'),
                                                                    bloque=F('idcircuitop__bloque'),
                                                                    ).order_by('idcircuitop__circuitop')
                                                                    
    
    qs_nabtos = ApCircuitos.circuitos.apagables().exclude(idcircuitop__in=qs.values_list('idcircuitop',
                                                                                         flat=True)
                                                          ).values('circuitop', 'circuito33'
                                                                   )
    
    df_nabtos = pd.DataFrame(qs_nabtos)
    df_horarios = VCurvaapagon.curvas.cargas_horarios()
    if len(df_nabtos):
        df_nabtos["circuito33"] = df_nabtos["circuito33"].apply(lambda x: "Ciudad" if (x == "") else x)
        mask_ciudad = df_nabtos["circuito33"] == "Ciudad"
        df_ciudad: pd.DataFrame = df_nabtos.loc[mask_ciudad].loc[:, ('circuitop',)]
        df_campo = df_nabtos.loc[~mask_ciudad]
        df_campo = eliminar_duplicados_33(df_campo).loc[:, ('circuito33',)]
        df_ciudad.rename(columns={"circuitop": "circuito"}, inplace=True)
        df_campo.rename(columns={"circuito33": "circuito"}, inplace=True)
        df_nabtos = pd.concat([df_ciudad, df_campo])
        df_nabtos = pd.merge(df_horarios, df_nabtos, how='inner', on='circuito')
        df_nabtos['row_id'] = np.arange(df_nabtos.shape[0]) + 1
    
    df = pd.DataFrame(qs).drop_duplicates('circuitop')

    if len(df) > 0:
        df["circuito33"] = df["circuito33"].apply(lambda x: "Ciudad" if x == "" else x)
        df_sum = df.groupby('circuitop')['tiempo_a'].sum()
        df["ta"] = df['circuitop'].map(df_sum)
        df.drop_duplicates('circuitop', inplace=True)
        mask_ciudad = df["circuito33"] == "Ciudad"
        df_ciudad: pd.DataFrame = df.loc[mask_ciudad]
        df_campo = df.loc[~mask_ciudad]

        max_ta_campo = df_campo.groupby('circuito33')['ta'].max()
        df_campo.loc[:, ("ta",)] = df_campo['circuito33'].copy().map(max_ta_campo)
        df_campo = eliminar_duplicados_33(df_campo)
        df_ciudad.rename(columns={"circuitop": "circuito"}, inplace=True)
        df_campo.rename(columns={"circuito33": "circuito"}, inplace=True)
        df_final = pd.concat([df_ciudad, df_campo])
        df_final = pd.merge(df_horarios, df_final, how='inner', on='circuito')
        df_final['circuito33'] = df_final['circuito33'].fillna('Campo')
        df_final['estado'] = df_final['fechacierre'].apply(lambda x: "A" if str(x) == "NaT" else "C")
        df_final['ta'] = pd.to_numeric(df_final['ta'])
        df_final.sort_values(by='ta', ascending=False, inplace=True)
        df_final['row_id'] = np.arange(df_final.shape[0]) + 1

        data = {"results": df_final.to_dict('records'),
                "no_abiertos": df_nabtos.to_dict('records')}
    else:
        data = {}
    if request.htmx:
        return render(request, 'apagon/partials/_resumen_tiempos.html', context=data)
    return render(request, 'apagon/resumen_tiempos.html', context=data)

# INICIO APAGON BLOQUES
def get_bloque(mes, anio):
    with connections['apagon_db'].cursor() as cursor:
        cursor.execute(f'EXEC [dbo].[Web_ListarApagonPlan2] @Mes = {mes}, @Anio = {anio}')
        rows = cursor.fetchall()
        return [{'fecha': row[0], 'H1': row[1], 'H2': row[2], 'H3': row[3], 'H4': row[4], 'H5': row[5]} for row
                in rows]


def get_plan_circuito():
    with connections['apagon_db'].cursor() as cursor:
        cursor.execute(f'EXEC [dbo].[Web_ListarApagonPlanCircuitos]')
        rows = cursor.fetchall()
        return [{'bloque': row[0], 'circuitop': row[1], 'estado': row[2]} for row in rows]


def mes_hb(request):
    anio = request.GET.get('anio', int(dt.datetime.now().year))
    n_meses = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre',
             'noviembre', 'diciembre']

    q_meses = ApRotacionorden.rot_orden.get_meses(anio)
    meses = []
    for i in q_meses:
        meses.append({'id': i, 'mes': n_meses[i - 1]})
    data = {
        "meses": meses
    }
    return render(request, 'apagon/partials/_meses.html', data)


def ap_actual_bloque(request):
    mws = ApApagon.deficit.mw_apagados()
    mws_b1 = ApApagon.deficit.mw_apagados(1)
    mws_b2 = ApApagon.deficit.mw_apagados(2)
    mws_b3 = ApApagon.deficit.mw_apagados(3)
    mws_b4 = ApApagon.deficit.mw_apagados(4)
    mws_b5 = ApApagon.deficit.mw_apagados(5)

    mwsc = VUltaperapagon.con_servicio.mw_cerrados()
    mwsc_b1 = VUltaperapagon.con_servicio.mw_cerrados(1)
    mwsc_b2 = VUltaperapagon.con_servicio.mw_cerrados(2)
    mwsc_b3 = VUltaperapagon.con_servicio.mw_cerrados(3)
    mwsc_b4 = VUltaperapagon.con_servicio.mw_cerrados(4)
    mwsc_b5 = VUltaperapagon.con_servicio.mw_cerrados(5)

    data = {
        'bloques': ApRotacionorden.rot_orden.get_plan_circuito(),
        "mws": mws,
        "mws_b1": mws_b1,
        "mws_b2": mws_b2,
        "mws_b3": mws_b3,
        "mws_b4": mws_b4,
        "mws_b5": mws_b5,
        "mwsc": mwsc,
        "mwsc_b1": mwsc_b1,
        "mwsc_b2": mwsc_b2,
        "mwsc_b3": mwsc_b3,
        "mwsc_b4": mwsc_b4,
        "mwsc_b5": mwsc_b5,
        'mw_b1t': mws_b1 + mwsc_b1,
        'mw_b2t': mws_b2 + mwsc_b2,
        'mw_b3t': mws_b3 + mwsc_b3,
        'mw_b4t': mws_b4 + mwsc_b4,
        'mw_b5t': mws_b5 + mwsc_b5,
        'mws_t': mws + mwsc
    }

    if request.htmx:
        return render(request, 'apagon/partials/_ap_actual_bloque.html', data)
    return render(request, 'apagon/horario_bloque.html', data)

def rotacion_bloques(request):
    anio = request.GET.get('anio', int(dt.datetime.now().year))
    mes = request.GET.get('mes', int(dt.datetime.now().month))

    q_meses = ApRotacionorden.rot_orden.get_meses(anio)
    s_meses = []
    meses = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre',
             'noviembre', 'diciembre']
    for i in q_meses:
        s_meses.append({'id': i, 'mes': meses[i - 1]})

    q_mes = meses[int(mes) - 1]
    anios = ApRotacionorden.rot_orden.get_anios()
    hoy = []
    fecha = '/'.join(str(dt.datetime.now().date()).split('-')[::-1])
    for b in ApRotacionorden.rot_orden.get_bloque(mes, anio):
        if b['fecha'] == fecha:
            hoy.append(b)
    data = {
        'data': ApRotacionorden.rot_orden.get_bloque(mes, anio),
        'fecha': fecha,
        'mes': mes,
        'hoy': hoy,
        'q_mes_anio': f'{q_mes.title()} del {anio}',
        "anios": anios,
        "anio": anio,
        "meses": s_meses,
    }
    if request.htmx:
        return render(request, 'apagon/partials/_horario_bloques.html', data)
    return render(request, 'apagon/horario_bloque.html', data)
# FIN APAGON BLOQUES


class AhoraSwitchingTemplateView(TemplateView):
    template_name = "apagon/ahora_switching.html"


class TiempoAbtoCerradoTemplateView(TemplateView):
    template_name = "apagon/tiempo_abto_cerrado.html"

    
class EstadisticasTiemposSwTemplateView(TemplateView):
    template_name = "apagon/estadisticas_tiempos_sw.html"
    