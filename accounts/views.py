from django.contrib import messages, auth
from django.contrib.auth.models import User
from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_protect
from django.views.generic.edit import FormView
from .forms import FormularioLogin
from .signals import user_logged_in_signal


class LoginView(FormView):
    template_name = 'accounts/login_v2.html'
    form_class = FormularioLogin
    success_url = reverse_lazy('inicio')

    @method_decorator(csrf_protect)
    @method_decorator(never_cache)
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return HttpResponseRedirect(self.get_success_url())
        else:
            return super(LoginView, self).dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        auth.login(self.request, form.get_user())
        return super(LoginView, self).form_valid(form)


def register(request):
    plantilla = 'accounts/register_v3.html'
    if request.method == 'POST':
        # messages.error(request, 'Probando los Mensajes')
        # Cargar valores del formulario
        nombre = request.POST['first_name']
        apellidos = request.POST['last_name']
        usuario = request.POST['username']
        correoe = request.POST['email']
        contrasenia = request.POST['password']
        contrasenia2 = request.POST['password2']

        # 	Chequear contraseña
        if contrasenia == contrasenia2:
            # Chequear nombre de usuario
            if User.objects.filter(username=usuario).exists():
                messages.error(request, 'El nombre de usuario que eligio ya esta registrado')
                return redirect('register')
            else:
                if User.objects.filter(email=correoe).exists():
                    messages.error(request, 'El correo electronico que intenta usar ya está registrado')
                    return redirect('register')
                else:
                    # Buena suerte
                    user = User.objects.create_user(first_name=nombre, last_name=apellidos, username=usuario,
                                                    password=contrasenia, email=correoe, is_active=False)
                    user.save()
                    messages.success(request, 'Usted se ha registrado satisfactoriamente')
                    return redirect('login')
        else:
            messages.error(request, 'Las contraseñas no coinciden')
            return redirect('register')
    else:
        return render(request, plantilla)


def login(request):
    template = 'accounts/login_v2.html'
    # Manejo seguro del parámetro 'next'
    next_page = request.POST.get('next') or request.GET.get('next') or 'inicio'

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = auth.authenticate(request, username=username, password=password)
        
        if user is not None:
            auth.login(request, user)
            user_logged_in_signal.send(user.__class__, instance=user, request=request)
            messages.success(request, f'Bienvenido(a) {username}')
            return redirect(next_page)  # Redirección dinámica
        else:
            # Mensaje genérico para todos los errores
            messages.error(
                request,
                'Credenciales inválidas o cuenta inactiva. '
                'Contacte al administrador si necesita ayuda.'
            )
            return redirect('login')
    
    return render(request, template, {'next': next_page})


def logout(request):
    auth.logout(request)
    return redirect('login')
    # if request.method == 'POST':
    #     success_url = reverse_lazy('inicio')
    #     auth.logout(request)
    #     messages.success(request, 'Usted se ha desconectado del sitio')
    #     return success_url


def dashboard(request):
    plantilla = 'accounts/dashboard.html'
    return render(request, plantilla)
