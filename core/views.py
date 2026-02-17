from django.shortcuts import render,redirect
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required
from .forms import LoginForm,RegisterForm
from .models import User

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')  # Evita que usuarios logueados vuelvan a login

    form = LoginForm(data=request.POST or None)  # Bind del formulario con POST si existe

    if request.method == 'POST':
        if form.is_valid():
            login(request, form.get_user())  # Loguea al usuario
            return redirect('dashboard')    # Redirige al dashboard
        else:
            print(form.errors)              # Solo imprime errores, sería mejor mostrarlos en el template

    return render(request,'core/login.html',{'form':form})  # Muestra el formulario


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form = RegisterForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
        else:
            print(form.errors)
    return render(request,'core/register.html',{'form':form})

@login_required
def logout_view(request):
    logout(request) # Cierra la sesión del usuario actual
    return redirect('dashboard') # Redirige al dashboard; normalmente se redirige a login tras logout

@login_required
def view_user(request):
    user = User.objects.all().order_by('username')
    return render(request,'core/list_user.html',{'user':user})

@login_required
def dashboard_view(request):
    users = User.objects.all()
    return render(request, 'core/dashboard.html', {'users': users}) # Renderiza el template del dashboard, protegido con login_required