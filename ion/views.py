import datetime
from datetime import datetime as dt, timedelta

import numpy as np
import pandas as pd
from dateutil.tz import tz
from django.contrib.auth.decorators import login_required
from django.db.models import Q, F
from django.utils import timezone
from django.utils.decorators import method_decorator
from django.views.generic import ListView, TemplateView
from django_filters import rest_framework as filters
from rest_framework.decorators import api_view
from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from ajaxapp.models import Subestaciones, DescQuantityId
from ajaxapp.serializers import DescQuantityIdListSerializer, SubestacionesListSerializer
from .decorator import por_usuarios
from .filters import DatalogstampFilter, DescQuantityIdFilter
from .models import Datalog, Datalogstamp, Source
# Create your views here.
from .serializers import DataLogstampListSerializer, DataLogListSerializer, DataLogstampDetailSerializer, \
    DataLogDetailSerializer
import dateutil


class DatosSlegalView(ListAPIView):
    queryset = Datalogstamp

    def get(self, request, *args, **kwargs):

        if timezone.localtime().dst() == timedelta(hours=1):
            horas = 4
        else:
            horas = 5
        fecha_s = datetime.strptime('2020-01-01 18:00', '%Y-%m-%d %H:%M')

        datosdls = Datalogstamp.objects.filter(sourceid__in=[139],
                                               timestampsourcelt__year=fecha_s.year,
                                               # timestampsourcelt__month=fecha_s.month,
                                               # timestampsourcelt__day=fecha_s.day,
                                               # timestampsourcelt__hour=fecha_s.hour
                                               ).select_related('sourceid').values(
            'id', 'timestampsourcelt', 'sourceid', 'sourceid__name')

        datosdl = Datalog.objects.filter(datalogstampid__in=datosdls.values('id'),
                                         quantityid__in=[10536, 10537, 10563, 10573, 10574, 10575]).select_related(
            'datosdls').values(
            'datalogstampid', 'value', 'quantityid', 'quantityid__name')

        df_dls = pd.DataFrame(datosdls).replace({0: np.nan}).dropna()
        df_dl = pd.DataFrame(datosdl).replace({0: np.nan}).dropna()

        merge12 = pd.merge(df_dls, df_dl,
                           left_on='id',
                           right_on='datalogstampid',
                           how='inner')

        ia = merge12[merge12['quantityid'] == 10573]
        ib = merge12[merge12['quantityid'] == 10574]
        ic = merge12[merge12['quantityid'] == 10575]
        vab = merge12[merge12['quantityid'] == 10536]
        vbc = merge12[merge12['quantityid'] == 10537]
        vca = merge12[merge12['quantityid'] == 10563]

        merge_ia_ib = pd.merge(ia[['id', 'sourceid', 'sourceid__name', 'timestampsourcelt', 'value']],
                               ib[['id', 'value']],
                               left_on='id',
                               right_on='id',
                               how='inner',
                               suffixes=('_Ia', '_Ib'))

        merge_ic = pd.merge(merge_ia_ib, ic[['id', 'value']],
                            left_on='id',
                            right_on='id',
                            how='inner')

        merge_vab = pd.merge(merge_ic, vab[['timestampsourcelt', 'value']],
                             left_on='timestampsourcelt',
                             right_on='timestampsourcelt',
                             how='inner',
                             suffixes=('_Ic', '_Vab'))

        merge_vbc = pd.merge(merge_vab, vbc[['timestampsourcelt', 'value']],
                             left_on='timestampsourcelt',
                             right_on='timestampsourcelt',
                             how='inner', )

        merge_vca = pd.merge(merge_vbc, vca[['timestampsourcelt', 'value']],
                             left_on='timestampsourcelt',
                             right_on='timestampsourcelt',
                             how='inner',
                             suffixes=('_Vbc', '_Vca'))

        merge_vca['S_leg'] = np.sqrt(
            (merge_vca['value_Ia'] ** 2 + merge_vca['value_Ib'] ** 2 + merge_vca['value_Ic'] ** 2) * (
                    merge_vca['value_Vab'] ** 2 + merge_vca['value_Vbc'] ** 2 + merge_vca['value_Vca'] ** 2)) / 1000000

        merge_index = merge_vca.set_index('timestampsourcelt').tz_convert('America/Havana')
        merge_rindex = merge_index.reset_index()
        merge_res_d = merge_index[['S_leg']].resample('D')
        s_leg_sum = merge_res_d.sum()
        s_leg_max = merge_res_d.max()
        cuenta_dias = merge_res_d.count().reset_index()
        merge_sum_max = pd.merge(s_leg_sum, s_leg_max,
                                 left_on='timestampsourcelt',
                                 right_on='timestampsourcelt',
                                 how='right',
                                 suffixes=['_S', '_M']
                                 )

        merge_final = pd.merge(merge_sum_max.reset_index(), cuenta_dias,
                               how='inner',
                               left_on='timestampsourcelt',
                               right_on='timestampsourcelt')

        merge_S_M_C = merge_final[merge_final['S_leg'] == 96]
        s_leg_prom = merge_S_M_C['S_leg_S'].mean()

        s_legal_SM = merge_S_M_C[
            (np.float(s_leg_prom) * 0.996 < merge_S_M_C['S_leg_S']) & (
                    merge_S_M_C['S_leg_S'] < np.float(s_leg_prom) * 1.004)]
        dia_atipico = s_legal_SM[s_legal_SM['S_leg_M'] == s_legal_SM['S_leg_M'].max()]
        # start_date = datetime(dia_atipico["timestampsourcelt"].dt.year, dia_atipico["timestampsourcelt"].dt.month,
        #                       dia_atipico["timestampsourcelt"].dt.day, tzinfo=tz.tzlocal())

        # print(pytz.common_timezones)

        # end_date = datetime(dia_atipico["timestampsourcelt"].dt.year, dia_atipico["timestampsourcelt"].dt.month,
        #                     dia_atipico["timestampsourcelt"].dt.day, tzinfo=tz.tzlocal()) + timedelta(
        #     hours=23) + timedelta(minutes=45)

        filt_merge = merge_rindex.loc[
            merge_rindex["timestampsourcelt"].between(
                datetime(dia_atipico["timestampsourcelt"].dt.year, dia_atipico["timestampsourcelt"].dt.month,
                         dia_atipico["timestampsourcelt"].dt.day).astimezone(tz.tzlocal()),
                datetime(dia_atipico["timestampsourcelt"].dt.year, dia_atipico["timestampsourcelt"].dt.month,
                         dia_atipico["timestampsourcelt"].dt.day, tzinfo=tz.tzlocal()) + timedelta(
                    hours=23) + timedelta(minutes=45), inclusive=True)]

        # Cantidad de columnas a mostrar
        # pd.options.display.max_columns = 10
        # serializer = DataLogSerializer(datosex, many=True)
        datos = filt_merge.reset_index().to_dict('records')

        return Response(datos)


class DatosFactorPmpView(APIView):
    def get(self, request, format=None):
        # if timezone.localtime().dst() == timedelta(hours=1):
        #     horas = 4
        # else:
        #     horas = 5
        # zonah = pytz.timezone('UTC')
        # fecha = datetime.astimezone(datetime(2020, 3, 1, 0, 0, 0, 0, tzinfo=pytz.timezone('UTC')))
        fecha = datetime.strptime('2020-09-01 18:00', '%Y-%m-%d %H:%M')

        objetivo = 139
        metro_p = 10578
        metro_q = 10443

        datosdls = Datalogstamp.objects.filter(sourceid__in=[objetivo],
                                               timestampsourcelt__year=fecha.year,
                                               # timestampsourcelt__month__in=fecha.month,
                                               # timestampsourcelt__day=fecha.day,
                                               # timestampsourcelt__hour=fecha.hour,
                                               # timestampsourcelt__minute=fecha.minute,
                                               ).select_related('sourceid').values(
            'id', 'timestampsourcelt', 'sourceid__name')

        datosdl = Datalog.objects.filter(datalogstampid__in=datosdls.values('id'),
                                         quantityid__in=[metro_p, metro_q]).select_related(
            'datosdls').values(
            'datalogstampid', 'value', 'quantityid', 'quantityid__name')
        # Dataframes
        fecha_ini = '2020-09-01'
        fecha_fin = '2020-10-01'

        df_dls = pd.DataFrame(datosdls).dropna()
        df_dl = pd.DataFrame(datosdl).dropna()

        df_dls_dl = pd.merge(df_dls, df_dl, how='right', left_on='id', right_on='datalogstampid')

        energ_act = df_dls_dl[(df_dls_dl['quantityid'] == metro_p)]
        energ_act_ini = energ_act[energ_act['timestampsourcelt'] == fecha_ini]
        energ_act_fin = energ_act[energ_act['timestampsourcelt'] == fecha_fin]
        energ_react = df_dls_dl[(df_dls_dl['quantityid'] == metro_q)]
        energ_react_ini = energ_react[energ_react['timestampsourcelt'] == fecha_ini]
        energ_react_fin = energ_react[energ_react['timestampsourcelt'] == fecha_fin]
        # Cantidad de columnas a mostrar
        pd.options.display.max_columns = 10

        merge_eact = pd.merge(energ_act_ini[['id', 'timestampsourcelt', 'quantityid', 'value', 'sourceid__name']],
                              energ_act_fin[['value', 'quantityid']], how='outer', on='quantityid',
                              suffixes=['_a_ini', '_a_fin'])

        merge_ereact = pd.merge(energ_react_ini[['id', 'timestampsourcelt', 'quantityid', 'value']],
                                energ_react_fin[['value', 'quantityid']], how='outer', on='quantityid',
                                suffixes=['_r_ini', '_r_fin'])

        merge_act_reac = pd.merge(
            merge_eact[['id', 'timestampsourcelt', 'sourceid__name', 'value_a_ini', 'value_a_fin']],
            merge_ereact[['id', 'timestampsourcelt', 'value_r_ini', 'value_r_fin']],
            how='inner',
            on='timestampsourcelt')

        merge_act_reac['Pfmp'] = (merge_act_reac['value_a_fin'] - merge_act_reac['value_a_ini']) / (np.sqrt(
            (merge_act_reac['value_a_fin'] - merge_act_reac['value_a_ini']) ** 2 + (
                    merge_act_reac['value_r_fin'] - merge_act_reac['value_r_ini']) ** 2))
        # print(energ_react_ini)
        # print(energ_react_fin)
        # print(merge_act_reac)
        datos = merge_act_reac.to_dict('records')
        return Response(datos)


class DatosFactorPmpViewCmg1(APIView):
    def get(self, request, format=None):
        fecha = datetime(2020, 3, 1, 0, 0, 0)
        Circuito = 154
        Potencia_A = 11092
        Potencia_Q = 11093

        datosdls = Datalogstamp.objects.filter(sourceid__in=[Circuito], timestampsourcelt__year=fecha.year,
                                               timestampsourcelt__month=fecha.month,
                                               # timestampsourcelt__day=fecha.day,
                                               # timestampsourcelt__hour=fecha.hour,
                                               # timestampsourcelt__minute=fecha.minute,
                                               ).select_related('sourceid').values(
            'id', 'timestampsourcelt', 'sourceid__name')

        datosdl = Datalog.objects.filter(datalogstampid__in=datosdls.values('id'),
                                         quantityid__in=[Potencia_A, Potencia_Q]).select_related(
            'datosdls').values(
            'datalogstampid', 'value', 'quantityid', 'quantityid__name')

        # print(datosdls.values('sourceid__name')[:1])

        df_dls = pd.DataFrame(datosdls)
        df_dl = pd.DataFrame(datosdl)
        df_dls_dl = pd.merge(df_dls, df_dl, how='right', left_on='id', right_on='datalogstampid')

        pa = df_dls_dl[df_dls_dl['quantityid'] == Potencia_A].dropna()
        pq = df_dls_dl[df_dls_dl['quantityid'] == Potencia_Q].dropna()

        union_papq = pd.merge(pa[['sourceid__name', 'timestampsourcelt', 'value']], pq[['timestampsourcelt', 'value']],
                              how='inner',
                              left_on='timestampsourcelt',
                              right_on='timestampsourcelt',
                              suffixes=['_P', '_Q'])

        # Cantidad de columnas a mostrar
        pd.options.display.max_columns = 5
        suma_pot = union_papq.sum()
        suma_pot['fp_mp'] = np.float(suma_pot[['value_P']]) / (
            np.sqrt(np.float(suma_pot[['value_P']]) ** 2.0 + np.float(suma_pot[['value_Q']]) ** 2.0))
        # print(union_papq)
        # fp_mp = np.float(suma_pot[['value_P']]) / (
        #     np.sqrt(np.float(suma_pot[['value_P']]) ** 2.0 + np.float(suma_pot[['value_Q']]) ** 2.0))

        datos = [{'Objetivo': suma_pot['sourceid__name'][8:12],
                  'Ea': suma_pot['value_P'],
                  'Eq': suma_pot['value_Q'],
                  'fp_mp': suma_pot['fp_mp'],
                  }]

        # print(fp_mp)
        # print(suma_pot)

        return Response(datos)


class SLegalAPIView(ListAPIView):
    # model = Datalogstamp
    serializer_class = DataLogstampListSerializer
    filter_backends = (filters.DjangoFilterBackend,)
    filter_class = DatalogstampFilter

    # queryset = DescQuantityId.objects.all()

    def get_params(self):
        vparams = self.request.query_params
        fechai = dt.strptime(vparams['fechai'], '%Y-%m-%d').date()
        fechaf = dt.strptime(vparams['fechaf'], '%Y-%m-%d').date()
        params = {
            'rangoi': vparams['rangoi'],
            'rangof': vparams['rangof'],
            'fecha_i': dt.combine(fechai, datetime.time.min).replace(tzinfo=timezone.utc),
            'fecha_f': dt.combine(fechaf, datetime.time.max).replace(tzinfo=timezone.utc),
            'codigo': vparams['codigo'],
        }
        return params

    def get_queryset(self):
        sqlparams = self.get_params()
        prt = DescQuantityId.objects.get(codigo=sqlparams['codigo'])
        s_id = prt.source_id
        s_idv = prt.source_idv
        ls_id = [s_id]
        if s_idv is not None:
            ls_id.append(s_idv)

        quantity_name = {
            'ia': prt.ia,
            'ib': prt.ib,
            'ic': prt.ic,
        }
        datosdls = Datalogstamp.objects.select_related("sourceid"
                                                       ).filter(Q(timestampsourcelt__range=[sqlparams['fecha_i'],
                                                                                            sqlparams['fecha_f']])
                                                                & Q(sourceid_id__in=(prt.source_id, prt.source_idv))
                                                                & Q(datalogstamp_datalog__quantityid__in=(prt.vab,
                                                                                                          prt.vbc,
                                                                                                          prt.vca,
                                                                                                          prt.ia,
                                                                                                          prt.ib,
                                                                                                          prt.ic,
                                                                                                          prt.p,
                                                                                                          prt.q,
                                                                                                          prt.ine)
                                                                    )
                                                                ).only("sourceid",
                                                                       "sourceid__id",
                                                                       "sourceid__name",
                                                                       "timestampsourcelt",
                                                                       "datalogstamp_datalog__value",
                                                                       "datalogstamp_datalog__quantityid__id",
                                                                       "datalogstamp_datalog__quantityid__name")
        datosdlsip = datosdls.filter(sourceid=s_id)

        datosdlsv = None
        if s_idv is not None:
            datosdlsv = datosdls.filter(sourceid=s_idv)
        else:
            datosdlsv = datosdls.filter(sourceid=s_id)
        return datosdlsip, prt, quantity_name, datosdlsv

    def get(self, request, *args, **kwargs):
        prt = self.get_queryset()

        df_dls = pd.DataFrame(prt[0].values(objetivo=F('sourceid__name'),
                                            medicion=F('datalogstamp_datalog__quantityid__name'),
                                            fechahora=F('timestampsourcelt'),
                                            valor=F('datalogstamp_datalog__value'),
                                            idmedicion=F('datalogstamp_datalog__quantityid'))).replace(
            {0: np.nan}).dropna()

        df_ia = df_dls.loc[df_dls['idmedicion'] == prt[1].ia, ("objetivo", "fechahora", "valor")]
        df_ib = df_dls.loc[df_dls['idmedicion'] == prt[1].ib, ("fechahora", "valor")]
        df_ic = df_dls.loc[df_dls['idmedicion'] == prt[1].ic, ("fechahora", "valor")]
        df_vab = df_dls.loc[df_dls['idmedicion'] == prt[1].vab, ("fechahora", "valor")]
        df_vbc = df_dls.loc[df_dls['idmedicion'] == prt[1].vbc, ("fechahora", "valor")]
        df_vca = df_dls.loc[df_dls['idmedicion'] == prt[1].vca, ("fechahora", "valor")]
        df_p = df_dls.loc[df_dls['idmedicion'] == prt[1].p, ("fechahora", "valor")]
        df_q = df_dls.loc[df_dls['idmedicion'] == prt[1].q, ("fechahora", "valor")]

        df_join_med: pd.DataFrame = (pd.merge(df_p, df_q, how='inner', on='fechahora', suffixes=('_p', '_q')
                                              ).merge(df_ia, how='inner', on='fechahora'
                                                      ).merge(df_ib, how='inner', on='fechahora',
                                                              suffixes=('_ia', '_ib')
                                                              ).merge(df_ic, how='inner', on='fechahora'
                                                                      ).merge(df_vab, how='inner', on='fechahora',
                                                                              suffixes=('_ic', '_vab')
                                                                              ).merge(df_vbc, how='inner',
                                                                                      on='fechahora'
                                                                                      ).merge(df_vca, how='inner',
                                                                                              on='fechahora',
                                                                                              suffixes=(
                                                                                                  '_vbc', '_vca')))

        df_join_med['fechahora'] = pd.to_datetime(df_join_med['fechahora'])
        df_join_med['S_leg'] = np.sqrt(
            (df_join_med['valor_ia'] ** 2 + df_join_med['valor_ib'] ** 2 + df_join_med['valor_ic'] ** 2) * (
                    df_join_med['valor_vab'] ** 2 + df_join_med['valor_vbc'] ** 2 + df_join_med[
                'valor_vca'] ** 2) / 3) / 1000000

        merge_index = df_join_med.set_index('fechahora').tz_localize(tz=None)

        merge_rindex = merge_index.reset_index()
        merge_res_d = merge_index[['S_leg']].resample('D')
        sum_sl = merge_res_d.sum()
        max_sl = merge_res_d.max()

        count_med = merge_res_d.count().reset_index()

        merge_final = pd.merge(sum_sl, max_sl,
                               on='fechahora',
                               how='right',
                               suffixes=['_S', '_M']
                               ).reset_index().merge(count_med, how='inner', on='fechahora')

        # merge_final = pd.merge(merge_sum_max.reset_index(), count_med,
        #                        how='inner',
        #                        on='fechahora')

        merge_S_M_C = merge_final[(merge_final['S_leg'] == 96) | (merge_final['S_leg'] == 144)]

        s_leg_prom = merge_S_M_C['S_leg_S'].mean()

        s_legal_SM = merge_S_M_C[
            (float(s_leg_prom) * float(self.get_params()['rangoi']) < merge_S_M_C['S_leg_S']) & (
                    merge_S_M_C['S_leg_S'] < float(s_leg_prom) * float(self.get_params()['rangof']))]

        dia_tipico = s_legal_SM[s_legal_SM['S_leg_M'] == s_legal_SM['S_leg_M'].max()]

        fecha = pd.to_datetime(dia_tipico.iloc[0]['fechahora'])
        fecha_b = dt(fecha.year, fecha.month, fecha.day).date()
        filt_merge = merge_rindex.loc[merge_rindex['fechahora'].dt.date == fecha_b]

        diatipico = filt_merge.reset_index().sort_values(by=['fechahora']).to_dict('records')
        s_legal_SM.columns = ['fechahora', 'sum_sl', 'max_sl', 'cantidad']
        diasbase = s_legal_SM.to_dict('records')
        return Response({'datos1': diasbase, 'datos2': diatipico})


class SLegalTemplateView(TemplateView):
    """"Plantilla html para la vista de s_legal API"""
    template_name = 'ion/S_legal.html'


class DatalogStampListAPIView(ListAPIView):
    # lookup_field = "id"
    # queryset = Datalogstamp.objects.all()
    serializer_class = DataLogstampListSerializer
    filter_backends = (filters.DjangoFilterBackend,)
    filter_class = DatalogstampFilter

    def get_queryset(self):
        if self.request.query_params['fecha']:
            print(self.request.query_params['fecha'])
        else:
            print(self.request.query_params['subestacion'])
        return Datalogstamp.objects.all()

    # queryset = Datalogstamp.objects.all()
    # filter_backends = [filters, filters.OrderingFilter]
    # filter_fields = ('sourceid__name')

    # search_fields = ['timestampsourcelt','sourceid__id','sourceid__name']
    # def get_queryset(self):
    #     fecha_s = datetime.strptime('2020-12-07 18:00', '%Y-%m-%d %H:%M')
    #     return Datalogstamp.objects.filter(sourceid=15,
    #                                        timestampsourcelt__year=fecha_s.year,
    #                                        timestampsourcelt__month=fecha_s.month,
    #                                        timestampsourcelt__day=fecha_s.day
    #                                        )


class DatalogListAPIView(ListAPIView):
    # lookup_field = "id"
    queryset = Datalog.objects.all()
    serializer_class = DataLogListSerializer


# Vistas de detalles
class DatalogstampRetrieveAPIView(RetrieveAPIView):
    """Vista API de Detalles de las averias"""
    lookup_field = "id"
    queryset = Datalogstamp.objects.all()
    serializer_class = DataLogstampDetailSerializer


class DatalogRetrieveAPIView(RetrieveAPIView):
    """Vista API de Detalles de las averias"""
    lookup_field = "id"
    queryset = Datalog.objects.all()
    serializer_class = DataLogDetailSerializer


@api_view()
def listar_subestaciones(request):
    qs = Subestaciones.objects.all().only('pk', 'nombre').order_by('nombre').values('pk', 'nombre')
    data = {
        'results': qs
    }
    return Response(data)


@api_view()
def listar_desconectivos(request):
    id_sub = request.query_params.get('id_sub')
    qs = DescQuantityId.objects.filter(subestacion=id_sub).only('subestacion_id',
                                                                'codigo').order_by('codigo').values('subestacion_id',
                                                                                                    'codigo')
    data = {
        'results': qs
    }
    return Response(data)


class LecturasIONAPIView(ListAPIView):
    serializer_class = DataLogstampListSerializer
    filter_backends = (filters.DjangoFilterBackend,)
    filter_class = DatalogstampFilter

    def get_params(self):
        vparams = self.request.query_params
        fechai = dt.strptime(vparams['fechai'], '%Y-%m-%d').date()
        fechaf = dt.strptime(vparams['fechai'], '%Y-%m-%d').date()
        # dt = dateutil.parser.parse("Tue Jun 22 07:46:22 EST 2010", tzinfos=tzdict)
        params = {
            'fecha_i': dt.combine(fechai, datetime.time.min).replace(tzinfo=timezone.utc),
            'fecha_f': dt.combine(fechaf, datetime.time.max).replace(tzinfo=timezone.utc),
            'codigo': vparams['codigo'],
        }
        return params

    def get_queryset(self):
        sqlparams = self.get_params()
        prt = DescQuantityId.objects.get(codigo=sqlparams['codigo'])

        datosdls = Datalogstamp.objects.select_related().filter(sourceid=prt.source_id,
                                               timestampsourcelt__range=[sqlparams['fecha_i'],
                                                                         sqlparams['fecha_f']],
                                               datalogstamp_datalog__quantityid__in=[prt.vab, prt.vbc, prt.vca, prt.ia,
                                                                                     prt.ib, prt.ic, prt.p, prt.q,
                                                                                     prt.ine]
                                               )
        return datosdls, prt

    def get(self, request, *args, **kwargs):
        paramssq = self.get_queryset()[1]
        df_dls = pd.DataFrame(self.get_queryset()[0].values('id', 'timestampsourcelt', 'datalogstamp_datalog__value',
                                                            'datalogstamp_datalog__quantityid',
                                                            'datalogstamp_datalog__quantityid__name', 'sourceid__id',
                                                            'sourceid__name')).replace({0: np.nan}).dropna()

        df_ia = df_dls[df_dls['datalogstamp_datalog__quantityid'] == paramssq.ia][
            ['timestampsourcelt', 'datalogstamp_datalog__value']]
        df_ib = df_dls[df_dls['datalogstamp_datalog__quantityid'] == paramssq.ib][
            ['timestampsourcelt', 'datalogstamp_datalog__value']]
        df_ic = df_dls[df_dls['datalogstamp_datalog__quantityid'] == paramssq.ic][
            ['timestampsourcelt', 'datalogstamp_datalog__value']]
        df_vab = df_dls[df_dls['datalogstamp_datalog__quantityid'] == paramssq.vab][
            ['timestampsourcelt', 'datalogstamp_datalog__value']]
        df_vbc = df_dls[df_dls['datalogstamp_datalog__quantityid'] == paramssq.vbc][
            ['timestampsourcelt', 'datalogstamp_datalog__value']]
        df_vca = df_dls[df_dls['datalogstamp_datalog__quantityid'] == paramssq.vca][
            ['timestampsourcelt', 'datalogstamp_datalog__value']]
        df_p = df_dls[df_dls['datalogstamp_datalog__quantityid'] == paramssq.p][
            ['timestampsourcelt', 'datalogstamp_datalog__value']]
        df_q = df_dls[df_dls['datalogstamp_datalog__quantityid'] == paramssq.q][
            ['timestampsourcelt', 'datalogstamp_datalog__value']]

        df_iaib = pd.merge(df_ia, df_ib,
                           how='inner',
                           on='timestampsourcelt',
                           suffixes=['_Ia', '_Ia'])
        df_ibib_ic = pd.merge(df_iaib, df_ic,
                              how='inner',
                              on='timestampsourcelt', )
        df_ibib_ic.columns = ['fecha', 'Ia', 'Ib', 'Ic']

        df_pq = pd.merge(df_p, df_q,
                         how='inner',
                         on='timestampsourcelt')
        df_pq.columns = ['fecha', 'P', 'Q']

        df_ibib_ic.dropna(inplace=True)
        df_ibib_ic['fecha'] = pd.to_datetime(df_ibib_ic['fecha'])
        df_I = df_ibib_ic
        df_I['desbal_I'] = (df_I.max(axis=1) - df_I.min(axis=1)) / df_I.max(axis=1)

        df_I['Ia_Ip'] = (abs(df_I['Ia'] - df_I[['Ia', 'Ib', 'Ic']].mean(axis=1)))
        df_I['Ib_Ip'] = (abs(df_I['Ib'] - df_I[['Ia', 'Ib', 'Ic']].mean(axis=1)))
        df_I['Ic_Ip'] = (abs(df_I['Ic'] - df_I[['Ia', 'Ib', 'Ic']].mean(axis=1)))
        df_I['Iabc_Ip_max'] = df_I[['Ia_Ip', 'Ib_Ip', 'Ic_Ip']].max(axis=1)
        df_I['desbal_I_m2'] = df_I['Iabc_Ip_max'] / df_I[['Ia', 'Ib', 'Ic']].mean(axis=1)

        df_I = df_I.set_index('fecha').tz_convert('UTC').tz_localize(tz=None).reset_index()
        df_pq['fecha'] = pd.to_datetime(df_pq['fecha'])
        df_ibib_ic['fecha'] = pd.to_datetime(df_ibib_ic['fecha'])
        df_ii = df_ibib_ic.set_index('fecha').tz_convert('UTC').tz_localize(tz=None)

        df_ii_diar = df_ii.resample('60T').mean()[['Ia', 'Ib', 'Ic']]
        df_ii_diar['desbal_I'] = (df_ii_diar.max(axis=1) - df_ii_diar.min(axis=1)) / df_ii_diar.max(axis=1)
        df_ii_diar['Ia_Ip'] = (abs(df_ii_diar['Ia'] - df_ii_diar[['Ia', 'Ib', 'Ic']].mean(axis=1)))
        df_ii_diar['Ib_Ip'] = (abs(df_ii_diar['Ib'] - df_ii_diar[['Ia', 'Ib', 'Ic']].mean(axis=1)))
        df_ii_diar['Ic_Ip'] = (abs(df_ii_diar['Ic'] - df_ii_diar[['Ia', 'Ib', 'Ic']].mean(axis=1)))
        df_ii_diar['Iabc_Ip_max'] = df_ii_diar[['Ia_Ip', 'Ib_Ip', 'Ic_Ip']].max(axis=1)
        df_ii_diar['desbal_I_m2'] = df_ii_diar['Iabc_Ip_max'] / df_ii_diar[['Ia', 'Ib', 'Ic']].mean(axis=1)

        corrientes = df_I[['fecha', 'Ia', 'Ib', 'Ic', 'desbal_I', 'desbal_I_m2']].to_dict('records')
        corrientesxh = df_ii_diar.reset_index()[['fecha', 'Ia', 'Ib', 'Ic', 'desbal_I', 'desbal_I_m2']].to_dict(
            'records')
        return Response({'datos1': corrientes, 'datos2': corrientesxh})


class LecturasIONAPITemplateView(TemplateView):
    """"Plantilla html para la vista de lecturas API"""
    template_name = 'ion/lecturas.html'

@api_view()
def mediciones(request):
    sqlparams = request.query_params
    fechai = dt.strptime(sqlparams['fechai'], '%Y-%m-%d').date()
    fecha_i = dt.combine(fechai, datetime.time.min).replace(tzinfo=timezone.utc)
    fecha_f = dt.combine(fechai, datetime.time.max).replace(tzinfo=timezone.utc)
    prt = DescQuantityId.objects.get(codigo=sqlparams['codigo'])

    qs = Datalogstamp.objects.select_related("sourceid").filter(
        timestampsourcelt__range=[fecha_i,fecha_f],
        sourceid=prt.source_id,
        datalogstamp_datalog__quantityid__in=(
            prt.vab, prt.vbc, prt.vca, prt.ia, prt.ib, prt.ic, prt.p, prt.q, prt.ine)
    ).only("sourceid__name",
           "timestampsourcelt",
           "datalogstamp_datalog__value",
           "datalogstamp_datalog__quantityid__id",
           "datalogstamp_datalog__quantityid__name").values("sourceid__name",
                                                            "timestampsourcelt",
                                                            "datalogstamp_datalog__value",
                                                            "datalogstamp_datalog__quantityid__id",
                                                            "datalogstamp_datalog__quantityid__name")

    dfqs = pd.DataFrame(qs)

    dfqs.rename(columns={"sourceid__name": "objetivo",
                         "timestampsourcelt": "fecha",
                         "datalogstamp_datalog__value": "valor",
                         "datalogstamp_datalog__quantityid__id": "idmedicion",
                         "datalogstamp_datalog__quantityid__name": "medicion"}, inplace=True)
    df_ia = dfqs[dfqs['idmedicion'] == prt.ia][["fecha", "valor"]]
    df_ib = dfqs[dfqs['idmedicion'] == prt.ib][["fecha", "valor"]]
    df_ic = dfqs[dfqs['idmedicion'] == prt.ic][["fecha", "valor"]]
    df_p = dfqs[dfqs['idmedicion'] == prt.p][["fecha", "valor"]]
    df_q = dfqs[dfqs['idmedicion'] == prt.q][["fecha", "valor"]]
    df_vab = dfqs[dfqs['idmedicion'] == prt.vab][["fecha", "valor"]]
    df_vbc = dfqs[dfqs['idmedicion'] == prt.vbc][["fecha", "valor"]]
    df_vca = dfqs[dfqs['idmedicion'] == prt.vca][["fecha", "valor"]]

    df_iaib = pd.merge(df_ia, df_ib,how='inner',on='fecha',suffixes=('_Ia', '_Ib'))
    df_iabic = pd.merge(df_iaib, df_ic,how='inner',on='fecha',)
    df_ip = pd.merge(df_iabic, df_p,how='inner',on='fecha',suffixes=('_Ic', '_P'))
    df_ipq = pd.merge(df_ip, df_q,how='inner',on='fecha',)
    df_ipqvab = pd.merge(df_ipq, df_vab,how='inner',on='fecha',suffixes=('_Q', '_Vab'))
    df_ipqvbc = pd.merge(df_ipqvab, df_vbc,how='inner',on='fecha',)
    df_final = pd.merge(df_ipqvbc, df_vca,how='inner',on='fecha',)
    df_final.rename(columns={"valor_Ia": "Ia", "valor_Ib": "Ib", "valor_Ic": "Ic", "valor_P": "Pa", "valor_Q": "Pq",
                             "valor_Vab": "Vab", "valor_x": "Vbc", "valor_y": "Vca"}, inplace=True)
    df_final['fecha'] = pd.to_datetime(df_final['fecha'])
    df_final.sort_values("fecha", inplace=True)
    df_final = df_final.set_index('fecha').tz_convert('UTC').tz_localize(tz=None)
    # print(df_ipq.between_time("18:00", "23:59").mean())

    return Response({"datos": df_final.reset_index().to_dict("records")})


class MedicionesAPITemplateView(TemplateView):
    """"Plantilla html para la vista de Mediciones API"""
    template_name = 'ion/mediciones.html'
    
   
class TotalizadoresAPIView(ListAPIView):
    serializer_class = DescQuantityIdListSerializer

    def get_queryset(self):
        id_sub = self.request.query_params.get('id_sub')
        return DescQuantityId.objects.filter(Q(subestacion=id_sub) & Q(es_totalizador=1))
   
@api_view()
@por_usuarios(usuarios=["basulto", "claudio", "rogel"])
def tensiones(request):
    sqlparams = request.query_params
    fechai = dt.strptime(sqlparams['fechai'], '%Y-%m-%d').date()
    fechaf = dt.strptime(sqlparams['fechaf'], '%Y-%m-%d').date()
    fecha_i = dt.combine(fechai, datetime.time.min).replace(tzinfo=timezone.utc)
    fecha_f = dt.combine(fechaf, datetime.time.max).replace(tzinfo=timezone.utc)
    prt = DescQuantityId.objects.get(codigo=sqlparams['codigo'])
    qs = Datalogstamp.objects.select_related("sourceid").filter(
        timestampsourcelt__range=[fecha_i, fecha_f],
        sourceid=prt.source_id,
        datalogstamp_datalog__quantityid__in=(
            prt.vab, prt.vbc, prt.vca)
    ).only("sourceid__name", "timestampsourcelt", "datalogstamp_datalog__value", "datalogstamp_datalog__quantityid__id",
           "datalogstamp_datalog__quantityid__name").values("sourceid__name", "timestampsourcelt",
                                                            "datalogstamp_datalog__value",
                                                            "datalogstamp_datalog__quantityid__id",
                                                            "datalogstamp_datalog__quantityid__name")
    # Convertimos queryset en un dataframe
    dfqs = pd.DataFrame(qs)
    # Renombramos columnas del dataframe
    dfqs.rename(columns={"sourceid__name": "objetivo", "timestampsourcelt": "fecha",
                         "datalogstamp_datalog__value": "valor", "datalogstamp_datalog__quantityid__id": "idmedicion",
                         "datalogstamp_datalog__quantityid__name": "medicion"}, inplace=True)

    df_vab = dfqs[dfqs['idmedicion'] == prt.vab][["fecha", "valor"]]
    df_vbc = dfqs[dfqs['idmedicion'] == prt.vbc][["fecha", "valor"]]
    df_vca = dfqs[dfqs['idmedicion'] == prt.vca][["fecha", "valor"]]

    df_vabbc = pd.merge(df_vab, df_vbc, how='inner', on='fecha', suffixes=('_Vab', '_Vbc'))
    df_final = pd.merge(df_vabbc, df_vca, how='inner', on='fecha')
    df_final.rename(columns={"valor_Vab": "Vab", "valor_Vbc": "Vbc", "valor": "Vca"}, inplace=True)
    df_final.sort_values("fecha", inplace=True)
    df_final['fecha'] = pd.to_datetime(df_final['fecha'])
    df_final = df_final.set_index('fecha').tz_convert('UTC').tz_localize(tz=None)
    min_5 = df_final.nsmallest(10, "Vbc").reset_index().to_dict("records")
    max_5 = df_final.nlargest(10, "Vbc").reset_index().to_dict("records")
    prom_dia = df_final.between_time("06:00", "17:59").mean()
    prom_noche = df_final.between_time("18:00", "05:59").mean()
    datos = {
        "datos": df_final.head(12).reset_index().to_dict("records"),
        "min_5": min_5,
        "max_5": max_5,
        "prom_dia": prom_dia,
        "prom_noche": prom_noche
    }
    return Response(datos)


@method_decorator([login_required, por_usuarios(usuarios=["basulto", "claudio", "rogel"])], name='dispatch')
class PromTensionesAPITemplateView(TemplateView):
    """"Plantilla html para la vista de Mediciones API"""
    template_name = 'ion/tensiones.html'
