import datetime as dt
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, F
from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import ListView
from django.views.generic.base import View

from tecnicos.models import Averias, Diario
from apagon.models import ApApagon, ApCircuitos, VCurvaapagon


@login_required
def index(request):
    return render(request, 'pages/index.html')


class InicioView(View):
    template_name = 'pages/inicio.html'

    def get_queryset(self, modelo, n_consulta=1):
        if modelo == Averias and n_consulta == 1:
            return modelo.objects.all()
        elif modelo == Averias and n_consulta == 2:
            return modelo.objetos
        else:
            return modelo.objeto

    def get_context_data(self, *args, object_list=None, **kwargs):
        hora = dt.datetime.now().hour
        apagados = ApApagon.objects.ap_actual_data()
        ctos_tot = ApCircuitos.circuitos.ctos_tot()
        clie_tot = ApCircuitos.circuitos.clie_tot()
        ctos_con_serv = (ctos_tot - apagados['cir_apag']) or 0
        clie_con_serv = (clie_tot - apagados['cli_apag']) or 0
        porc_ctos_con_serv = round(ctos_con_serv / ctos_tot * 100, 2)
        porc_clie_con_serv = round(clie_con_serv / clie_tot * 100, 2)
        
        total_mw_apab = VCurvaapagon.objects.filter(apagable=True).exclude(idcircuitop=136).aggregate(mw_apab=Sum(F(f'h{hora}')))
        ctos = ApCircuitos.objects.all()
        cliapagtot = ctos.aggregate(cliapagtot=Sum('clientes'))
        porcclicapagtot = str(round(apagados['cli_apag'] * 100 / cliapagtot['cliapagtot'], 2))
        porcmwapag = str(round(apagados['mwt_xc'] * 100 / total_mw_apab['mw_apab'], 2))

        contexto = {'averias': self.get_queryset(Averias, 2).dias_a_mostrar(31),
                    't_averias': self.get_queryset(Averias).count(),
                    'p_averias': self.get_queryset(Averias).filter(estado_id=1).count(),
                    's_averias': self.get_queryset(Averias).filter(estado_id=2).count(),
                    'c_averias': self.get_queryset(Averias).filter(estado_id=3).count(),
                    'diarios': self.get_queryset(Diario).ultimos_dias(4),
                    'apagon': apagados,
                    'porcclicapagtot': porcclicapagtot,
                    'porcmwapag': porcmwapag,
                    'total_mw_apab': total_mw_apab['mw_apab'],
                    'ctos_con_serv': ctos_con_serv,
                    'clie_con_serv': clie_con_serv,
                    'ctos_tot': ctos_tot,
                    'clie_tot': clie_tot,
                    'porc_ctos_con_serv': porc_ctos_con_serv,
                    'porc_clie_con_serv': porc_clie_con_serv,
                    'mw_ciu_apa': apagados['mw_ciu_apa'],
                    'mw_cam_apa': apagados['mw_cam_apa'],
                    'cli_ciu_apa': apagados['cli_ciu_apa'],
                    'cli_cam_apa': apagados['cli_cam_apa'],
                    }
        return contexto

    def get(self, request, *args, **kwargs):
        return render(request, self.template_name, self.get_context_data())


def acercade(request):
    return render(request, 'pages/acercade.html')
