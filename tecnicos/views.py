from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import render, redirect
from django.views.generic import ListView, TemplateView
from rest_framework.generics import RetrieveAPIView, ListAPIView, CreateAPIView, RetrieveUpdateAPIView

from .forms import DiarioForm, AveriasForm, AveriasSolucionarForm, AveriasCancelarForm
from .models import Diario, Averias, AveriasSolucionadas, AveriasCanceladas, GEE, OperacionesGEE
from .serializers import AveriaDetailSerializer, AveriaSolucionadaSerializer, AveriaSerializer, GEEListSerializer, \
    OperacionesGEEListSerializer, OperacionesGEECreateSerializer, OperacionesGEEDetailSerializer, GEEDetailSerializer


class DiarioListarView(ListView):
    queryset = Diario.objeto.ultimos_dias(31)
    context_object_name = 'diarios'
    template_name = 'tecnicos/diario_listar.html'
    # ordering = '-fechatg'
    paginate_by = 10


class DiarioBuscarView(TemplateView):
    template_name = 'tecnicos/diario_buscar.html'


@login_required
def diario_crear(request):
    try:
        grupos = request.user.groups.all()[0]
        if str(grupos) in ['Administradores', 'Tecnicos']:
            form = DiarioForm(request.POST or None)
            if form.is_valid():
                form.save()
                form = DiarioForm()
                return redirect('diario_listar')
            elif form.errors:
                messages.error(request, 'La fecha no puede ser mayor a la actual')
            context = {
                'form': form,
            }
            return render(request, 'tecnicos/diario_editar.html', context)
        else:
            messages.error(request, 'Debe tener permiso para añadir informacion aquí.')
            return redirect('diario_listar')
    except IndexError:
        messages.error(request, 'No está autorizado a añadir informacion en este sitio.')
        return redirect('diario_listar')


@login_required
def diario_editar(request, id):
    diario = Diario.objects.get(id=id)
    t_usuario = request.user.username
    bd_usuario = diario.usuario.username
    grupos = request.user.groups.all()[0]
    if t_usuario == bd_usuario and str(grupos) in ['Administradores', 'Tecnicos']:
        if request.method == 'GET':
            form = DiarioForm(instance=diario)
        else:
            form = DiarioForm(request.POST, instance=diario)
            if form.is_valid():
                form.save()
            return redirect('diario_listar')
        return render(request, 'tecnicos/diario_editar.html', {'form': form})
    else:
        messages.error(request, f'Solo el usuario {bd_usuario} puede modificar esta linea')
        return redirect('diario_listar')


@login_required
def averias_listar(request):
    averia = Averias.objects.filter(estado_id=1)
    paginator = Paginator(averia, 10)
    page = request.GET.get('page')
    paged_averia = paginator.get_page(page)
    contex = {
        'averia': paged_averia,
    }
    return render(request, 'tecnicos/averias_pendientes.html', contex)


class AveriasListarView(ListView):
    model = Averias.objects.all()
    context_object_name = 'averias'
    template_name = 'tecnicos/averias_pendientes.html'
    paginate_by = 10


class AveriasPendientesListarView(ListView):
    queryset = Averias.objects.filter(estado_id=1)
    context_object_name = 'averias'
    template_name = 'tecnicos/averias_pendientes.html'
    paginate_by = 10


class AveriasPendientesListAPI(TemplateView):
    template_name = 'tecnicos/averias_pendientes_listar_api.html'


@login_required
def averias_crear(request):
    form = AveriasForm(request.POST or None)
    if form.is_valid():
        form.save()
        form = AveriasForm()
        return redirect('averias_listar')
    elif form.errors:
        messages.error(request, 'La fecha no puede ser mayor a la actual')
    context = {
        'form': form
    }
    return render(request, 'tecnicos/averias_crear.html', context)


@login_required
def averias_solucionar(request, folio):
    folioa = Averias.objects.filter(estado_id=1)
    folioas = folioa.filter(folio=folio)
    form = AveriasSolucionarForm(request.POST or None)
    if form.is_valid():
        form.save()
        form = AveriasSolucionarForm()
        estado_av = folioas.update(estado_id=2)
        return redirect('averias_solucionadas_listar')
    elif form.errors:
        messages.error(request, 'Algo no esta bien')
    context = {
        'form': form,
        'folio': folioas[0],
    }
    return render(request, 'tecnicos/averias_solucionar.html', context)


class AveriasSolucionadasListView(ListView):
    queryset = AveriasSolucionadas.objects.all()
    template_name = 'tecnicos/averias_solucionadas_listar.html'
    context_object_name = 'averias_s'
    paginate_by = 10


class AveriasSolucionadasListAPI(TemplateView):
    template_name = 'tecnicos/averias_solucionadas_listar_api.html'


@login_required
def averias_cancelar(request, folio):
    folioa = Averias.objects.filter(estado_id=1)
    folioac = folioa.filter(folio=folio)
    form = AveriasCancelarForm(request.POST or None)
    if form.is_valid():
        form.save()
        form = AveriasCancelarForm()
        estado_av = folioac.update(estado_id=3)
        return redirect('averias_canceladas_listar')
    elif form.error_class:
        messages.error(request, form.errors)
    context = {
        'form': form,
        'folio': folioac[0],
    }
    return render(request, 'tecnicos/averias_cancelar.html', context)


class AveriasCanceladasListView(ListView):
    queryset = AveriasCanceladas.objects.all()
    template_name = 'tecnicos/averias_canceladas_listar.html'

    def get_queryset(self):
        pass

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super(AveriasCanceladasListView, self).get_context_data(**kwargs)
        context['averias_c'] = self.queryset
        return context


class AveriasCanceladasListAPI(TemplateView):
    template_name = 'tecnicos/averias_canceladas_listar_api.html'


def buscar(request):
    if request.method == 'POST':
        buscar_texto = request.POST['buscar_texto']
    else:
        buscar_texto = 1
    resultado = Averias.objects.filter(folio=buscar_texto)
    return render_to_response('tecnicos/ajax_averias_busar.html', {'averias': resultado})


# Vistas de detalles
class AveriaRetrieveAPIView(RetrieveAPIView):
    """Vista API de Detalles de las averias pendientes"""
    lookup_field = "folio"
    queryset = Averias.objects.all()
    serializer_class = AveriaSerializer


class AveriaSolucionadaRetrieveAPIView(RetrieveAPIView):
    """Vista API de Detalles de las averias solucionadas"""
    lookup_field = "folio"
    queryset = AveriasSolucionadas.objects.all()
    serializer_class = AveriaSolucionadaSerializer


class AveriasDetalleView(TemplateView):
    template_name = "tecnicos/averia_detalle.html"


class AveriaSolucionadaDetalleView(TemplateView):
    template_name = "tecnicos/averia_solucionada_detalle.html"


class GEEListAPIView(ListAPIView):
    queryset = GEE.objects.all()
    serializer_class = GEEListSerializer

    def get_serializer_context(self):
        context = super(GEEListAPIView, self).get_serializer_context()
        q = GEE.objects.all()
        q1 = q.get(pk=1)
        q2 = q.get(pk=2)
        # q1 = q.annotate(Sum('energ_gen'))
        context['ECM89'] = GEE.objects.aggregate(sum_energ_gen=Sum('operacionesgee__energ_gen'))
        # context['e_cm540'] = q[1].gees__sum
        # context['e_cm540'] = q1.aggregate(Sum('energ_gen'))
        # print(q[0].energ_gen__sum)
        # print(q[1].energ_gen__sum)
        return context


class GEERetrieveAPIView(RetrieveAPIView):
    lookup_field = 'id'
    queryset = GEE.objects.all()
    serializer_class = GEEDetailSerializer

    def get_serializer_context(self):
        g_id = self.kwargs['id']
        context = super(GEERetrieveAPIView, self).get_serializer_context()
        context['ener'] = OperacionesGEE.objects.filter(gee=g_id).aggregate(Sum('energ_gen'))
        context['tiempo'] = OperacionesGEE.objects.filter(gee=g_id).aggregate(Sum('tiempo_trab'))
        # context['ECM540'] = OperacionesGEE.objects.filter(gee=2).aggregate(Sum('energ_gen'))
        return context


class OperacionesGEEListAPIView(ListAPIView):
    queryset = OperacionesGEE.objects.all()
    serializer_class = OperacionesGEEListSerializer

    def get(self, request, *args, **kwargs):
        # request.session['color_fav'] = 'red'
        # request.session.set_expiry(3600)
        return super(OperacionesGEEListAPIView, self).get(request, *args, **kwargs)


class OperacionesGEETemplateView(TemplateView):
    template_name = 'tecnicos/op_gee_listar.html'


class OperacionesGEERetrieveAPIView(RetrieveAPIView):
    """Vista API de Detalles de las Operaciones de GEE"""
    lookup_field = "id"
    queryset = OperacionesGEE.objects.all()
    serializer_class = OperacionesGEEDetailSerializer

    def get(self, request, *args, **kwargs):
        #     color_fav = request.session['color_fav']
        #     print(color_fav)
        return super(OperacionesGEERetrieveAPIView, self).get(request, *args, **kwargs)


class OpGEEDetail(TemplateView):
    template_name = 'parciales/modals/tecnicos/_opgee_detalle.html'


class OperacionesGEECreateAPIView(CreateAPIView):
    queryset = OperacionesGEE.objects.all()
    serializer_class = OperacionesGEECreateSerializer

    # def create(self, request, *args, **kwargs):
    #     print(args)
    #     print(kwargs)
    #     return super(OperacionesGEECreateAPIView, self).create(request, *args, **kwargs)


class OperacionesGEEUpdateAPIView(RetrieveUpdateAPIView):
    """Vista API de Detalles de las Operaciones de GEE"""
    lookup_field = "id"
    queryset = OperacionesGEE.objects.all()
    serializer_class = OperacionesGEECreateSerializer
