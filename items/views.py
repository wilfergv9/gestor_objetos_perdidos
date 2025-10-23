from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import ObjetoPerdido
from .forms import ComentarioForm, ObjetoForm
from django.contrib import messages
from .models import Comentario
from django.contrib.auth.models import User

def index(request):
    return HttpResponse("<h1>¡Hola mundo! Primer Programa.</h1>")

def lista_objetos(request):
    objetos = ObjetoPerdido.objects.all().order_by('-fecha_publicacion')
    return render(request, 'items/lista.html', {'objetos': objetos})

@login_required
def crear_objeto(request):
    if request.method == 'POST':
        form = ObjetoForm(request.POST)
        if form.is_valid():
            objeto = form.save(commit=False)
            objeto.usuario = request.user
            objeto.save()
            return redirect('lista_objetos')
    else:
        form = ObjetoForm()
    return render(request, 'items/crear_objeto.html', {'form': form})


@login_required
def editar_objeto(request, id):
    objeto = get_object_or_404(ObjetoPerdido, id=id)

    if request.user != objeto.usuario and not request.user.is_superuser:
        return redirect('detalle_objeto', id=objeto.id)

    if request.method == 'POST':
        form = ObjetoForm(request.POST, instance=objeto)
        if form.is_valid():
            form.save()
            return redirect('detalle_objeto', id=objeto.id)
    else:
        form = ObjetoForm(instance=objeto)

    return render(request, 'items/editar_objeto.html', {'form': form, 'objeto': objeto})

@login_required
def eliminar_objeto(request, id):
    objeto = get_object_or_404(ObjetoPerdido, id=id)
    if request.user != objeto.usuario and not request.user.is_superuser:
        return redirect('detalle_objeto', id=objeto.id)

    if request.method == 'POST':
        objeto.delete()
        return redirect('lista_objetos')

    return render(request, 'items/eliminar_objeto.html', {'objeto': objeto})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('lista_objetos')
    else:
        form = UserCreationForm()
    return render(request, 'items/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('lista_objetos')
    else:
        form = AuthenticationForm()
    return render(request, 'items/login.html', {'form': form})

@login_required
def user_logout(request):
    logout(request)
    return redirect('lista_objetos')

def detalle_objeto(request, id):
    objeto = get_object_or_404(ObjetoPerdido, id=id)
    comentarios = objeto.comentarios.all().order_by('-fecha')

    if request.method == 'POST':
        if request.user.is_authenticated:
            form = ComentarioForm(request.POST)
            if form.is_valid():
                comentario = form.save(commit=False)
                comentario.objeto = objeto
                comentario.usuario = request.user
                comentario.save()
                return redirect('detalle_objeto', id=id)
        else:
            return redirect('login')
    else:
        form = ComentarioForm()

    return render(request, 'items/detalle.html', {
        'objeto': objeto,
        'comentarios': comentarios,
        'form_comentario': form
    })

@login_required
def eliminar_comentario(request, id):
    comentario = get_object_or_404(Comentario, id=id)

    if request.user != comentario.usuario and not request.user.is_superuser:
        return redirect('detalle_objeto', id=comentario.objeto.id)

    if request.method == 'POST':
        comentario.delete()
        return redirect('detalle_objeto', id=comentario.objeto.id)
    return render(request, 'items/eliminar_comentario.html', {'comentario': comentario})
  

@login_required
def perfil_usuario(request, username):
    usuario = get_object_or_404(User, username=username)
    objetos = ObjetoPerdido.objects.filter(usuario=usuario).order_by('-fecha_publicacion')

    return render(request, 'items/perfil.html', {
        'usuario': usuario,
        'objetos': objetos
    })