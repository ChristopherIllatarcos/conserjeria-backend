from django.db import models
from residentes.models import Residente

# Create your models here.

class Visita(models.Model):
    residente = models.ForeignKey(Residente, on_delete=models.CASCADE)
    nombre_visitante = models.CharField(max_length=100)
    rut_visitante = models.CharField(max_length=12, blank=True, null=True)
    documento_identidad = models.CharField(max_length=20, blank=True, null=True)
    patente_vehiculo = models.CharField(max_length=10, blank=True, null=True)  # ← importante: blank=True, null=True
    fecha_entrada = models.DateTimeField(auto_now_add=True)
    fecha_salida = models.DateTimeField(null=True, blank=True)
    motivo = models.CharField(max_length=200)
    observaciones = models.TextField(blank=True, null=True)
    estado = models.CharField(max_length=20, default='dentro', choices=[
        ('dentro', 'Dentro del edificio'),
        ('fuera', 'Fuera del edificio'),
    ])
    
    def __str__(self):
        return f"{self.nombre_visitante} - {self.residente}"