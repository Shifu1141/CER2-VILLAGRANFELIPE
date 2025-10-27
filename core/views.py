from django.shortcuts import render
from .models import Evento # Importamos el modelo Evento que creamos
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect
from django.contrib import messages
from django.contrib.auth import logout
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required

# Create your views here.

def home(request):

    eventos = Evento.objects.all() 

    context = {
        'eventos': eventos
    }

    return render(request, 'home.html', context)

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save() 
            username = form.cleaned_data.get('username')
            messages.success(request, f'¡Cuenta creada exitosamente para {username}!')
            return redirect('home') 
    else:
        form = UserCreationForm()

    context = {
        'form': form
    }
    return render(request, 'registro.html', context)

def logout_view(request):
    logout(request)
    messages.success(request, '¡Has cerrado sesión exitosamente!')
    return redirect('home')

@login_required 
def inscribir_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)

    user = request.user

    if evento.plazasDisponibles > 0 and user not in evento.asistentes.all():

        evento.asistentes.add(user)

        evento.plazasDisponibles -= 1

        evento.save()

        messages.success(request, f'¡Te has inscrito exitosamente en "{evento.titulo}"!')

    elif user in evento.asistentes.all():
        messages.warning(request, f'Ya estás inscrito en "{evento.titulo}".')
    else:
        messages.error(request, f'No quedan plazas disponibles para "{evento.titulo}".')

    return redirect('home')

@login_required 
def mis_eventos(request):
 
    eventos = request.user.eventos_inscritos.all()

    context = {
        'eventos': eventos
    }
    return render(request, 'mis_eventos.html', context)

@login_required
def anular_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)

    user = request.user

    if user in evento.asistentes.all():

        evento.asistentes.remove(user)

        evento.plazasDisponibles += 1 

        evento.save()

        messages.success(request, f'Has anulado tu inscripción de "{evento.titulo}".')
    else:
        messages.warning(request, 'No estás inscrito en este evento.')

    return redirect('mis_eventos')