from django.contrib import admin
from .models import Evento

class EventoAdmin(admin.ModelAdmin):

    list_display = (
        'titulo',
        'fechaHora',  
        'lugar',
        'plazasDisponibles' 
    )

    filter_horizontal = ('asistentes',)

    search_fields = ('titulo', 'lugar')

    list_filter = ('fechaHora',)

admin.site.register(Evento, EventoAdmin)