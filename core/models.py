from django.db import models
from django.contrib.auth.models import User 


class Evento(models.Model):
    titulo = models.CharField(max_length=200)
    fechaHora = models.DateTimeField()
    lugar = models.CharField(max_length=150)
    
    imagen = models.ImageField(upload_to='eventos/', null=True, blank=True) 
    valor = models.IntegerField(default=0)
    plazasDisponibles = models.PositiveIntegerField()

    asistentes = models.ManyToManyField(User, related_name='eventos_inscritos', blank=True)

    def __str__(self):
        return self.titulo
